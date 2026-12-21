import Image from "next/image";

type BrandLogoProps = {
  size?: number;
};

export default function BrandLogo({
  size = 48,
}: BrandLogoProps) {
  return (
    <Image
      src="/syncboard-logo.svg"
      alt="SyncBoard logo"
      width={size}
      height={size}
      className="shrink-0"
      unoptimized
    />
  );
}
