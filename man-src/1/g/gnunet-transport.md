---
title: "gnunet-transport(1)"
name: "gnunet-transport"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-transport/"
description: "gnunet-transport – measure and control the transport subsystem"
---

<p><code>gnunet-transport</code> – measure and control the transport subsystem</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-transport</code></td> <td>[<code>-b</code> | <code>--benchmark</code>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-D</code> | <code>--disconnect</code>] [<code>-e</code> | <code>--events</code>] [<code>-h</code> | <code>--help</code>] [<code>-i</code> | <code>--information</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var>] [<code>-m</code> | <code>--monitor</code>] [<code>-p</code> <var>PEER</var> | <code>--peer=</code><var>PEER</var>] [<code>-P</code> | <code>--plugins</code>] [<code>-s</code> | <code>--send</code>] [<code>-v</code> | <code>--version</code>] [<code>-V</code> | <code>--verbose</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-transport</code> is a tool to access various functions of GNUnet's transport subsystem from the command-line. Most of these are not expected to be useful for end-users. gnunet-transport can be used to evaluate the performance of the transports, force a peer to connect to another peer (if possible). Other functions should be added in the near future.</p>
<dl> 
<dt><code>-b</code> | <code>--benchmark</code></dt> 
<dd>Measure how fast we are receiving data (from all connections). On exit, the data rate will be reported. Runs until aborted with CTRL-C.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>configuration file to use</dd> 
<dt><code>-D</code> | <code>--disconnect</code></dt> 
<dd>Force disconnection from a peer (used in conjunction with <code>-p</code>). Note that you can use the gnunet-ats command-line tool to suggest connects.</dd> 
<dt><code>-e</code> | <code>--events</code></dt> 
<dd>Provide information about all connect and disconnect events (continuously).</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print the help page.</dd> 
<dt><code>-i</code> | <code>--information</code></dt> 
<dd>Print information about our current connections (once).</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Change the loglevel. Possible values for LOGLEVEL are ERROR, WARNING, INFO and DEBUG.</dd> 
<dt><code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var></dt> 
<dd>Configure logging to write logs to LOGFILE.</dd> 
<dt><code>-m</code> | <code>--monitor</code></dt> 
<dd>Print information about our current connections (continuously).</dd> 
<dt><code>-p</code> <var>PEER</var> | <code>--peer=</code><var>PEER</var></dt> 
<dd>The peer identity to connect to or monitor.</dd> 
<dt><code>-P</code> | <code>--plugins</code></dt> 
<dd>Monitor session state of transport plugins.</dd> 
<dt><code>-s</code> | <code>--send</code></dt> 
<dd>Transmit (dummy) traffic as quickly as possible to the peer specified with the <code>-p</code> option. The rate will still be limited by the quota(s) determined by the peers (ATS subsystem). Will run until CTRL-C is pressed or until the connection to the other peer is disrupted.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print out the version number.</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>be verbose</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gnunet-arm/">gnunet-arm</a>(1), gnunet-ats(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
