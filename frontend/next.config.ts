import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Disable Turbopack completely - use webpack only
  turbopack: undefined,
  serverExternalPackages: ['pg', 'better-auth'],
  webpack: (config, { isServer }) => {
    if (isServer) {
      config.externals = config.externals || [];
      config.externals.push('pg', 'pg-native', 'better-auth');
    }
    return config;
  },
};

export default nextConfig;