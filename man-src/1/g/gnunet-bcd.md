---
title: "gnunet-bcd(1)"
name: "gnunet-bcd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-bcd/"
description: "gnunet-bcd – run HTTP server to create GNS business cards"
---

<p><code>gnunet-bcd</code> – run HTTP server to create GNS business cards</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-bcd</code></td> <td>[<code>-p</code> <var>PORT</var> | <code>--port=</code><var>PORT</var>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-bcd</code> can be used to create an business card with a QR code containing the public key of a zone from the GNU Name System. gnunet-bcd requires LaTeX ( <a href="/docs/linux/man/1-pdflatex/">pdflatex</a>(1) ) with various packages to be installed. If it does not work for you, try installing the full TeXLive distribution first, for example if you are using the package-manager apt(1) execute &quot;apt-get install texlive-full&quot;.</p>
<dl> 
<dt><code>-p</code> <var>PORT</var> | <code>--port=</code><var>PORT</var></dt> 
<dd>Run the HTTP server on port PORT.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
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
