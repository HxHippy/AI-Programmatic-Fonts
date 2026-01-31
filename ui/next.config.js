/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // Allow connecting to the Python API
  async rewrites() {
    return [
      {
        source: '/api/:path*',
        destination: 'http://localhost:8420/:path*',
      },
    ];
  },
};

module.exports = nextConfig;
