
# Step 1: Use official Jenkins LTS image
FROM jenkins/jenkins:lts

# Step 2: Switch to root to install dependencies
USER root

# Step 3: Install prerequisites
RUN apt-get update && \
    apt-get install -y ca-certificates curl gnupg && \
    install -m 0755 -d /etc/apt/keyrings

# Step 4: Add official Docker repository key
RUN curl -fsSL https://download.docker.com/linux/debian/gpg \
    -o /etc/apt/keyrings/docker.asc && \
    chmod a+r /etc/apt/keyrings/docker.asc

# Step 5: Configure Docker repository
RUN . /etc/os-release && \
    echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/debian ${VERSION_CODENAME} stable" \
    > /etc/apt/sources.list.d/docker.list

# Step 6: Install Docker CLI only
RUN apt-get update && \
    apt-get install -y docker-ce-cli docker-buildx-plugin docker-compose-plugin && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Step 7: Switch back to Jenkins user
USER jenkins
