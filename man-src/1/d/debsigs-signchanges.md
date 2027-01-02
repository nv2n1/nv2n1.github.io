---
title: "debsigs-signchanges(1)"
name: "debsigs-signchanges"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsigs-signchanges/"
description: "debsigs-signchanges – cryptographically sign Debian packages based on package changes file"
---

<p>debsigs-signchanges – cryptographically sign Debian packages based on package changes file</p> <h2>SYNOPSIS</h2>
<pre><code>debsigs-signchanges file</code></pre><h2>DESCRIPTION</h2>
<p><i>debsigs-signchanges</i> reads the Debian package changes file specified as an operand and runs <i>debsigs</i>(1) on each package listed within. It then updates the changes file to reflect the new cryptographic hash and size of the signed Debian packages.</p> <h2>OPERANDS</h2>
<p><i>debsigs-signchanges</i> takes one operand: the name of a Debian package changes file to scan and update.</p> <h2>AUTHORS</h2>
<dl> 
<dt>John Goerzen &lt;jgoerzen@complete.org&gt;</dt> 
 
<dt>Branden Robinson &lt;branden@debian.org&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>debsigs</b>(1), <b>debsig-verify</b>(1), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
