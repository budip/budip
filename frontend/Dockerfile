FROM node:18

WORKDIR /app

# Print what's being copied
COPY package*.json ./
COPY .env .env

RUN npm ci

COPY . .

EXPOSE 5173

CMD ["npm", "run", "dev"]
