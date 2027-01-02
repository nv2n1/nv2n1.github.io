---
title: "gnunet-core(1)"
name: "gnunet-core"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-core/"
description: "gnunet-core – monitor CORE subsystem"
---

<p><code>gnunet-core</code> – monitor CORE subsystem</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-core</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-m</code> | <code>--monitor</code>] [<code>-v</code> | <code>--version</code>] [<code>-V</code> | <code>--verbose</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-core</code> is a tool to access various functions of GNUnet's core subsystem from the command-line. The only function right now is to monitor the status of peers known to the CORE service.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Configuration file to use.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print the help page.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Change the loglevel. Possible values for LOGLEVEL are ERROR, WARNING, INFO and DEBUG.</dd> 
<dt><code>-m</code> | <code>--monitor</code></dt> 
<dd>In monitor mode, gnunet-core will continuously print the connection status, instead of giving just a snapshot.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print the version number.</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>Be verbose.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-transport(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
