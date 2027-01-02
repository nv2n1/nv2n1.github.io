---
title: "gnunet-bugreport(1)"
name: "gnunet-bugreport"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-bugreport/"
description: "gnunet-bugreport – print system details to help with bug reports in gnunet"
---

<p><code>gnunet-bugreport</code> – print system details to help with bug reports in gnunet</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-bugreport</code></td> <td>[<code>-h</code> | <code>--help</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-bugreport</code> can be used to print details about your system which can help debugging issues you may report about gnunet itself. It is invoked without arguments, but takes the Environment Variables <code>CPPFLAGS</code> and <code>LDFLAGS</code> if they exist.</p>
<dl> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on usage.</dd>
</dl> <h2>EXAMPLES</h2>
<p>For a system with pkgsrc installed execute this oneliner:</p>

<p><code>CPPFLAGS='-I/usr/pkg/include' LDFLAGS='-L/usr/pkg/lib' gnunet-bugreport</code></p> <h2>SEE ALSO</h2>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
