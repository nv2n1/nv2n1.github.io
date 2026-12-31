---
title: "xrdp-keygen(8)"
name: "xrdp-keygen"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xrdp-keygen/"
description: "xrdp-keygen – xrdp RSA key generation utility"
---

<p>xrdp-keygen – xrdp RSA key generation utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>xrdp-keygen xrdp &lt; outfile | auto &gt;
xrdp-keygen test</code></pre><h2>DESCRIPTION</h2>
<p><b>xrdp-keygen</b> generates the file <i>/etc/xrdp/rsakeys.ini</i> which contains the RSA key pair used to perform authentication to remote clients. The public key is self-signed.</p>
 <h2>OPTIONS</h2>
<p>This program takes one of the following options:</p>
<dl> 
<dt><b>xrdp</b> <i>outfile</i></dt> 
<dd>Generate a new key pair. The key data is stored in the file named <i>outfile</i>. <br/> If <b>auto</b> is used as <i>outfile</i>, the default file <i>/etc/xrdp/rsakeys.ini</i> gets created if it does not yet exists.</dd> 
<dt><b>test</b></dt> 
<dd>Generate a test key pair and print information to standard output.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/xrdp/rsakeys.ini</i></dt> 
<dd>RSA public and private key pair used to identify this XRDP server.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-xrdp/">xrdp</a></b>(8), <b><a href="/docs/linux/man/8-xrdp-sesman/">xrdp-sesman</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>This manual page was originally written by Vincent Bernat &lt;bernat@luffy.cx&gt;.</p>
