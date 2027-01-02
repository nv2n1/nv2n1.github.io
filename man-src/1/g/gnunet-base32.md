---
title: "gnunet-base32(1)"
name: "gnunet-base32"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-base32/"
description: "gnunet-base32 – encode/decode to Crockford base32 encoding"
---

<p><code>gnunet-base32</code> – encode/decode to Crockford base32 encoding</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-base32</code></td> <td>[<code>-d</code> | <code>--decode</code>]  </td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-base32</code> By default, encodes data read from standard input into Crockford base32 and writes the result to standard output. The inverse operation is performed if the option <code>---decode</code> is given. Note that the tool keeps all of the data in memory and is largely intended for quick debugging and not for high performance.</p>
<dl> 
<dt><code>-d</code> | <code>--decode</code></dt> 
<dd>Run in decode mode instead of in encode mode.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
