# Use an official Node runtime as a parent image
FROM node:16-alpine

# Set the working directory
WORKDIR /app

# Copy package.json and package-lock.json
COPY package*.json ./

# Install dependencies
RUN npm install

# Copy the rest of the application code
COPY . .

# Build the app (for production, but here we might just run the dev server as in the video)
# If the video shows development mode:
EXPOSE 3000

# Start the application
CMD ["npm", "start"]
