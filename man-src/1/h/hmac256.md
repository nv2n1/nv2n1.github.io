---
title: "hmac256(1)"
name: "hmac256"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmac256/"
description: "hmac256 – Compute an HMAC-SHA-256 MAC"
---

<p><b>hmac256</b> - Compute an HMAC-SHA-256 MAC</p> <h2>SYNOPSIS</h2>
<pre><code>hmac256 [--binary] key [FILENAME]</code></pre><h2>DESCRIPTION</h2>
<p>This is a standalone HMAC-SHA-256 implementation used to compute an HMAC-SHA-256 message authentication code. The tool has originally been developed as a second implementation for Libgcrypt to allow comparing against the primary implementation and to be used for internal consistency checks. It should not be used for sensitive data because no mechanisms to clear the stack etc are used.</p>
<p>The code has been written in a highly portable manner and requires only a few standard definitions to be provided in a config.h file.</p>

<p><b>hmac256</b> is commonly invoked as</p>
 <pre>hmac256 &quot;This is my key&quot; foo.txt</pre> 
<p>This compute the MAC on the file ‘<i>foo.txt</i>’ using the key given on the command line.</p>
 <h2>OPTIONS</h2>
<p><b>hmac256</b> understands these options:</p>

<dl> 
<dt><b>--binary</b></dt> 
<dd>Print the MAC as a binary string. The default is to print the MAC encoded as lower case hex digits.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print version of the program and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sha256sum/">sha256sum</a></b>(1)</p>
