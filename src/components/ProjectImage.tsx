'use client';

import React, { useCallback, useState } from 'react';

// The optimised copy written by scripts/build-project-thumbs.mjs.
function thumbUrl(src: string, size: 'card' | 'large') {
  if (!src.startsWith('/')) return src;
  const name = src.slice(src.lastIndexOf('/') + 1);
  return encodeURI(`/project-thumbs/${size}/${name}.webp`);
}

interface ProjectImageProps {
  src: string;
  alt: string;
  size: 'card' | 'large';
  eager?: boolean;
  placeholderSize?: string;
  style?: React.CSSProperties;
}

// Plain <img> on purpose: it bypasses the /_next/image optimiser (avoids Vercel quota).
// Falls back to the original file, then to a placeholder.
export default function ProjectImage({ src, alt, size, eager, placeholderSize = '12px', style }: ProjectImageProps) {
  const [step, setStep] = useState<{ src: string; tried: number }>({ src, tried: 0 });
  const tried = step.src === src ? step.tried : 0;
  const url = tried === 0 ? thumbUrl(src, size) : src;
  const fail = useCallback(() => setStep({ src, tried: tried + 1 }), [src, tried]);

  // An image can fail before React hydrates, in which case onError never fires.
  const checkAlreadyFailed = useCallback((img: HTMLImageElement | null) => {
    if (img && img.complete && img.naturalWidth === 0 && img.loading !== 'lazy') fail();
  }, [fail]);

  if (!src || tried > 1) {
    return (
      <div style={{
        width: '100%', height: '100%',
        background: 'linear-gradient(135deg, #111 0%, #1a1a1a 100%)',
        display: 'flex', alignItems: 'center', justifyContent: 'center',
      }}>
        <span style={{ color: '#333', fontSize: placeholderSize, fontFamily: 'monospace', letterSpacing: '0.05em' }}>
          [ preview soon ]
        </span>
      </div>
    );
  }

  return (
    <img
      key={url}
      ref={checkAlreadyFailed}
      src={url}
      alt={alt}
      loading={eager ? 'eager' : 'lazy'}
      decoding="async"
      onError={fail}
      style={{ width: '100%', height: '100%', objectFit: 'cover', display: 'block', ...style }}
    />
  );
}
