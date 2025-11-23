#!/bin/bash
# Build the .NET SDK Docker image

set -e

IMAGE_NAME="dotnet-sdk"
TAG="${1:-8.0}"

# Get current user's UID and GID for proper file permissions
USER_ID=$(id -u)
GROUP_ID=$(id -g)

echo "Building ${IMAGE_NAME}:${TAG}..."
echo "Using USER_ID=${USER_ID}, GROUP_ID=${GROUP_ID}"

docker build \
    --build-arg USER_ID="${USER_ID}" \
    --build-arg GROUP_ID="${GROUP_ID}" \
    -t "${IMAGE_NAME}:${TAG}" \
    -t "${IMAGE_NAME}:latest" \
    .

echo "Done! Image built as ${IMAGE_NAME}:${TAG}"
echo "Run with: docker run -it --rm -v \$(pwd):/workspace ${IMAGE_NAME}:${TAG}"
