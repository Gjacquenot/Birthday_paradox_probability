FROM debian
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    texlive-latex-base texlive-latex-recommended \
    texlive-latex-extra texlive-fonts-recommended \
    tex-gyre \
    texlive-xetex latexmk \
    fonts-dejavu-core fonts-lmodern fonts-freefont-ttf fontconfig \
    make python3 python3-pip python3-sphinx \
 && apt-get clean \
 && rm -rf /var/lib/apt/lists/*

RUN fc-cache -f -v || true

RUN python3 -m pip install --break-system-packages sphinxcontrib-mermaid

RUN apt-get update && apt-get install -y --no-install-recommends \
    nodejs npm chromium-headless-shell \
 && apt-get clean \
 && rm -rf /var/lib/apt/lists/*

RUN npm install -g @mermaid-js/mermaid-cli

RUN cat > /etc/mermaid-puppeteer-config.json <<'JSON'
{
    "executablePath": "/usr/bin/chromium-headless-shell",
    "args": [
        "--database=/home/docs/.cache/chrome_crashpad",
        "--no-sandbox",
        "--disable-setuid-sandbox",
        "--disable-dev-shm-usage",
        "--disable-gpu",
        "--no-zygote",
        "--disable-crash-reporter",
        "--disable-breakpad"
    ]
}
JSON


RUN if [ -x /usr/local/bin/mmdc ]; then mv /usr/local/bin/mmdc /usr/local/bin/mmdc.real || true; fi

RUN cat > /usr/local/bin/mmdc <<'SH'
#!/bin/sh
if [ -x /usr/local/bin/mmdc.real ]; then
    exec /usr/local/bin/mmdc.real --puppeteerConfigFile /etc/mermaid-puppeteer-config.json "$@"
else
    exec npx --yes @mermaid-js/mermaid-cli mmdc "$@"
fi
SH

RUN chmod +x /usr/local/bin/mmdc
