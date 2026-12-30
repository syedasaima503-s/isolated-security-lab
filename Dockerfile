# syntax=docker/dockerfile:1.7

# Stage 1: Builder
FROM node:20-alpine AS builder
WORKDIR /app

COPY . .
RUN if [ -f package.json ]; then npm ci --omit=dev && (npm run build || true); fi

# Stage 2: Slim runtime (no build tools, non-root user)
FROM node:20-alpine AS runtime
WORKDIR /app
ENV NODE_ENV=production

RUN apk add --no-cache wget=1.21.4-r3 || apk add --no-cache wget && \
    addgroup -S appgroup && adduser -S appuser -G appgroup

COPY --from=builder /app /app
RUN chown -R appuser:appgroup /app

USER appuser
EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD wget -qO- http://127.0.0.1:3000/health || exit 1

CMD ["sh", "-c", "if [ -f server.js ]; then exec node server.js; else exec sleep infinity; fi"]
