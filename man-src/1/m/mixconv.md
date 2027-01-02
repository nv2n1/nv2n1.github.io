---
title: "mixconv(1)"
name: "mixconv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mixconv/"
description: "mixconv – transcode mixed-encoding files"
---

<p><code>mixconv</code> – transcode mixed-encoding files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mixconv</code></td> <td>[<code>-dv</code>] [<code>-f</code> <var>charset</var>] [<code>-o</code> <var>outfile</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>mixconv</code> utility reads text encoded in a mixture of UTF-8 and a non-UTF 8-bit encoding and converts it to UTF-8.</p>
<p>The non-UTF 8-bit encoding is assumed to be Latin-1, unless a different encoding is specified with the <code>-f</code> option.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Show debugging information. This option can be specified multiple times to increase the level of detail.</dd> 
<dt><code>-f</code> <var>charset</var></dt> 
<dd>Specify the assumed character set for non-ASCII, non-UTF-8 text. The default is “iso8859-1”.</dd> 
<dt><code>-h</code></dt> 
<dd>Print a usage message and exit.</dd> 
<dt><code>-v</code></dt> 
<dd>Print the source reversion number and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dirconf(1), <a href="/docs/linux/man/1-iconv/">iconv</a>(1), <a href="/docs/linux/man/3-regex/">regex</a>(3).</p> <h2>AUTHORS</h2>
<p>The <code>mixconv</code> utility and this manual page were written by Dag-Erling Smørgrav ⟨des@des.no⟩ for the University of Oslo.</p>
