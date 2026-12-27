---
title: "kexec-load-kernel(8)"
name: "kexec-load-kernel"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kexec-load-kernel/"
description: "kexec-load-kernel – Load the default grub kernel into kexec buffer"
---

<p>kexec-load-kernel – Load the default grub kernel into kexec buffer</p> <h2>SYNOPSIS</h2>
<pre><code>kexec-load-kernel</code></pre><h2>DESCRIPTION</h2>
<p><b>kexec-load-kernel</b> parses grub configuration file to determine the default grub kernel and loads it in kexec buffer if kexec reboot is enabled.</p>
 <h2>NOTES</h2>
<p><b>kexec-load-kernel</b> is run just before a kexec reboot to load the new kernel in memory. The subsequent call to kexec will result in this kernel to be kexec'd.</p>
