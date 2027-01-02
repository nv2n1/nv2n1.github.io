---
title: "gnunet-statistics(1)"
name: "gnunet-statistics"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-statistics/"
description: "gnunet-statistics – display statistics about your GNUnet system"
---

<p><code>gnunet-statistics</code> – display statistics about your GNUnet system</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-statistics</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var>] [<code>-n</code> <var>NAME</var> | <code>--name=</code><var>NAME</var>] [<code>-o</code> <var>PORT</var> | <code>--port=</code><var>PORT</var>] [<code>-p</code> | <code>--persistent</code>] [<code>-q</code> | <code>--quiet</code>] [<code>-r</code> <var>REMOTE</var> | <code>--remote=</code><var>REMOTE</var>] [<code>-S</code> <var>SEPARATOR</var> | <code>--csv-separator=</code><var>SEPARATOR</var>] [<code>-s</code> <var>SUBSYSTEM</var> | <code>--subsystem=</code><var>SUBSYSTEM</var>] [<code>-t</code> <var>PATH</var> | <code>--testbed=</code><var>PATH</var>] [<code>-v</code> | <code>--version</code>] [<code>-w</code> | <code>--watch</code>] ⟨<var>VALUE</var>⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-statistics</code> is used to display detailed information about various aspect of GNUnet's operation. This tool only works if the &quot;statistics&quot; service is available. gnunet-statistics can be used to set a value by giving the options -n, -s and also a VALUE.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var></dt> 
<dd>Configure logging to write logs to FILENAME</dd> 
<dt><code>-n</code> <var>NAME</var> | <code>--name=</code><var>NAME</var></dt> 
<dd>Each statistic has a NAME that is unique with in its subsystem. With this option, the output can be restricted to statistics that have a particular NAME.</dd> 
<dt><code>-o</code> <var>PORT</var> | <code>--port=</code><var>PORT</var></dt> 
<dd>PORT for remote host</dd> 
<dt><code>-p</code> | <code>--persistent</code></dt> 
<dd>When setting a value, make the value persistent. If the value used to be persistent and this flag is not given, it will be marked as non-persistent.</dd> 
<dt><code>-q</code> | <code>--quiet</code></dt> 
<dd>Just print the statistics value</dd> 
<dt><code>-r</code> <var>REMOTE</var> | <code>--remote=</code><var>REMOTE</var></dt> 
<dd>Connect to a remote host given as REMOTE.</dd> 
<dt><code>-S</code> <var>SEPARATOR</var> | <code>--csv-separator=</code><var>SEPARATOR</var></dt> 
<dd>Specify a separator for generating csv-output.</dd> 
<dt><code>-s</code> <var>SUBSYSTEM</var> | <code>--subsystem=</code><var>SUBSYSTEM</var></dt> 
<dd>Statistics are kept for various subsystems. With this option, the output can be restricted to a particular subsystem only.</dd> 
<dt><code>-t</code> <var>PATH</var> | <code>--testbed=</code><var>PATH</var></dt> 
<dd>When running testbed, you can get statistics of all peers with specefying the folder containing the data of all testbed nodes like  <p><code>$ gnunet-statistics -t /tmp/testbedARtmQv</code></p> </dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd> 
<dt><code>-w</code> | <code>--watch</code></dt> 
<dd>Watch value continuously.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-service-statistics(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
