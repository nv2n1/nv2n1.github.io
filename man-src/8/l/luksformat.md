---
title: "luksformat(8)"
name: "luksformat"
section: "8"
letter: "l"
url: "/docs/linux/man/8-luksformat/"
description: "luksformat – Create and format an encrypted LUKS device"
---

<p>luksformat – Create and format an encrypted LUKS device</p> <h2>SYNOPSIS</h2>
<pre><code>luksformat [-t fstype] device [ mkfs
    options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>luksformat</b> is a wrapper around <b>cryptsetup</b> and <b>mkfs</b> which provides an easy interface for creating an encrypted device that follows the LUKS standard and for putting a file system onto the encrypted device.</p>
<p>The default file system is <b>vfat</b> since that is most commonly used on removable devices. However, you can specify any available file system with the <b>-t</b> option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8)</p> <h2>AUTHOR</h2>
<p>This program was written by Martin Pitt &lt;martin.pitt@ubuntu.com&gt;.</p>
