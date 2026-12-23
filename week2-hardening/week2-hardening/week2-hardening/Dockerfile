
# Stage 1: Builder
FROM node:20-bookworm-slim AS builder

WORKDIR /app

COPY week2-hardening/package.json ./

RUN npm install --omit=dev

COPY week2-hardening/server.js ./

# Stage 2: Runtime
FROM node:20-bookworm-slim AS runtime

ENV NODE_ENV=production

WORKDIR /app

RUN groupadd --system appgroup && \
    useradd --system --gid appgroup appuser

COPY --from=builder --chown=appuser:appgroup /app /app

USER appuser

EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD node -e "fetch('http://127.0.0.1:3000/health').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))"

CMD ["npm", "start"]
