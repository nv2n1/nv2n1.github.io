---
title: "gnunet-qr(1)"
name: "gnunet-qr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-qr/"
description: "gnunet-qr – scan a QR code using a video device and import"
---

<p><code>gnunet-qr</code> – scan a QR code using a video device and import</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-qr</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-d</code> <var>DEVICE</var> | <code>--device=</code><var>DEVICE</var>] [<code>-f</code> <var>FILENAME</var> | <code>--file=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-s</code> | <code>--silent</code>] [<code>-v</code> | <code>--verbose</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-qr</code> is a command line tool to scan a QR code using a video device and import.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file <var>FILENAME</var>.</dd> 
<dt><code>-d</code> <var>DEVICE</var> | <code>--device=</code><var>DEVICE</var></dt> 
<dd>Use device <var>DEVICE</var>.</dd> 
<dt><code>-f</code> <var>FILENAME</var> | <code>--file=</code><var>FILENAME</var></dt> 
<dd>Read a QR code from the PNG-encoded file <var>FILENAME</var>. Available only if GNUnet is built with libpng support.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-s</code> | <code>--silent</code></dt> 
<dd>Do not show preview windows.</dd> 
<dt><code>-v</code> | <code>--verbose</code></dt> 
<dd>Be verbose.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
