---
title: "ostree-checksum(1)"
name: "ostree-checksum"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-checksum/"
description: "ostree-checksum – Checksum a file or directory"
---

<p>ostree-checksum – Checksum a file or directory</p> <h2>SYNOPSIS</h2>
<pre><code>ostree checksum {PATH}</code></pre><h2>DESCRIPTION</h2>
<p>Generates a checksum for a given file or directory.</p> <h2>OPTIONS</h2>
<p><b>--ignore-xattrs</b></p>
<p>Ignore extended attributes when checksumming.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree checksum file1</b></p>
 <pre>        67e382b11d213a402a5313e61cbc69dfd5ab93cb07fbb8b71c2e84f79fa5d7dc</pre>
