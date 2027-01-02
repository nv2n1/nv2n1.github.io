---
title: "gnunet-testbed-profiler(1)"
name: "gnunet-testbed-profiler"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-testbed-profiler/"
description: "gnunet-testbed-profiler – profiling driver for the testbed"
---

<p><code>gnunet-testbed-profiler</code> – profiling driver for the testbed</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-testbed-profiler</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-e</code> <var>COUNT</var> | <code>--num-errors=</code><var>COUNT</var>] [<code>-H</code> <var>FILENAME</var> | <code>--hosts=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var>] [<code>-n</code> | <code>--non-interactive</code>] [<code>-p</code> <var>COUNT</var> | <code>--num-peers=</code><var>COUNT</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-testbed-profiler</code> is a command line profiling driver for the testbed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-e</code> <var>COUNT</var> | <code>--num-errors=</code><var>COUNT</var></dt> 
<dd>Tolerate COUNT number of continuous timeout failures.</dd> 
<dt><code>-H</code> <var>FILENAME</var> | <code>--hosts=</code><var>FILENAME</var></dt> 
<dd>Name of the file with the login information for the testbed.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var></dt> 
<dd>Configure logging to write logs to LOGFILE.</dd> 
<dt><code>-n</code> | <code>--non-interactive</code></dt> 
<dd>Run profiler in non-interactive mode where upon testbed setup the profiler does not wait for a keystroke but continues to run until a termination signal is received.</dd> 
<dt><code>-p</code> <var>COUNT</var> | <code>--num-peers=</code><var>COUNT</var></dt> 
<dd>Create COUNT number of peers.</dd> 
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
