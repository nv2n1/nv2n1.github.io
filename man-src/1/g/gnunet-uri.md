---
title: "gnunet-uri(1)"
name: "gnunet-uri"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-uri/"
description: "gnunet-uri – invoke default handler for GNUnet URIs"
---

<p><code>gnunet-uri</code> – invoke default handler for GNUnet URIs</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-uri</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> | <code>--logfile=</code><var>FILENAME</var>] [<code>-v</code> | <code>--version</code>] URI</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-uri</code> can be used to invoke the correct tool to handle a GNUnet URI. GNUnet URIs have the format &quot;gnunet://SUBSYSTEM/DETAILS&quot; and thus the specific tool to handle the URI depends on the subsystem. gnunet-uri will determine the correct tool (by looking for SUBSYSTEM in the configuration section &quot;uri&quot;) and invoke it.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-l</code> | <code>--logfile=</code><var>FILENAME</var></dt> 
<dd>Configure logging to write logs to <var>FILENAME</var>.</dd> 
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
