FROM node:22-slim

WORKDIR /bababui_nails

COPY . /bababui_nails

RUN npm ci

RUN --mount=type=secret,id=env,target=/bababui_nails/.env.local npm run build

EXPOSE 3000

CMD ["npm", "run", "start"]
