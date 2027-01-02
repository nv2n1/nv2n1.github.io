---
title: "gnunet-nse(1)"
name: "gnunet-nse"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-nse/"
description: "gnunet-nse – show network size estimates from NSE service"
---

<p><code>gnunet-nse</code> – show network size estimates from NSE service</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-nse</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-nse</code> is a command line tool to show network size estimates from the NSE service of GNUnet.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var></dt> 
<dd>Configure logging to write logs to LOGFILE.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>FILES</h2>
<p>gnunet.conf Configuration file for gnunet.</p> <h2>SEE ALSO</h2>
<p>gnunet.conf(5)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) gnunet programs are properly installed at your site, the command</p> <pre>        info gnunet</pre><p>should give you access to the complete handbook,</p><pre>        info gnunet-c-tutorial</pre><p>will give you access to a tutorial for developers.</p><p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>HISTORY</h2>
<p>This man page first appeared in GNUnet 0.11.1.</p> <h2>AUTHORS</h2>
<p>This page was originally written by Bertrand Marc &lt;<a href="mailto:bmarc@debian.org">bmarc@debian.org</a>&gt; for Debian's gnunet package (man page date: 2014). Further edits and conversion to mdoc were done by <br/> ng0 &lt;<a href="mailto:ng0@gnunet.org">ng0@gnunet.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:bug-gnunet@gnu.org">bug-gnunet@gnu.org</a>&gt;.</p>
