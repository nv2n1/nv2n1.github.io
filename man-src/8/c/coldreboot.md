---
title: "coldreboot(8)"
name: "coldreboot"
section: "8"
letter: "c"
url: "/docs/linux/man/8-coldreboot/"
description: "coldreboot – Force a cold reboot bypassing kexec-tools default"
---

<p>coldreboot – Force a cold reboot bypassing kexec-tools default</p> <h2>SYNOPSIS</h2>
<pre><code>/sbin/coldreboot [reboot options]</code></pre><h2>DESCRIPTION</h2>
<p><b>coldreboot</b> is a script that forces a cold reboot regardless of whether kexec is enabled or not in /etc/default/kexec. <b>coldreboot</b> takes the same arguments as /sbin/reboot and passes them on to /sbin/reboot later.</p>
 <h2>NOTES</h2>
<p><b>coldreboot</b> prevents a kexec kernel from being loaded automatically and thus forces a cold reboot. If the user loads a kexec kernel by hand, <b>coldreboot</b> will still result in a kexec reboot.</p>
