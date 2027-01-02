---
title: "ostree-admin-prepare-soft-reboot(1)"
name: "ostree-admin-prepare-soft-reboot"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-prepare-soft-reboot/"
description: "ostree-admin-prepare-soft-reboot – Prepare the target deployment (via index) for soft reboot"
---

<p>ostree-admin-prepare-soft-reboot – Prepare the target deployment (via index) for soft reboot</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin prepare-soft-reboot {INDEX}</code></pre><h2>DESCRIPTION</h2>
<p>Prepare (or unset) the deployment at INDEX for a systemd soft reboot by mounting /run/nextroot. INDEX must be in range and not reference the currently booted deployment.</p>
<p>It is not supported to soft reboot into a deployment with a different kernel state (including initramfs) than the booted one.</p>
<p>If a soft reboot is initiated for a deployment that is not staged, while a staged deployment is active, the staged deployment will be automatically cleared.</p> <h2>OPTIONS</h2>
<p><b>--reboot</b></p>
<p>Initiate a soft reboot.</p>
<p><b>--reset</b></p>
<p>Clear a pending soft reboot state instead of initializing one. When this is provided, a deployment index is not required.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-systemd-soft-reboot-service/">systemd-soft-reboot.service</a></b>(8)</p>
