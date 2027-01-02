---
title: "gnunet-dht-monitor(1)"
name: "gnunet-dht-monitor"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-dht-monitor/"
description: "gnunet-dht-monitor – Print packets that go through the DHT on this peer."
---

<p><code>gnunet-dht-monitor</code> – Print packets that go through the DHT on this peer.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-dht-monitor</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-k</code> <var>KEY</var> | <code>--key=</code><var>KEY</var>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var>] [<code>-T</code> <var>TIMEOUT</var> | <code>--timeout=</code><var>TIMEOUT</var>] [<code>-t</code> <var>TYPE</var> | <code>--type=</code><var>TYPE</var>] [<code>-V</code> | <code>--verbose</code>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-dht-monitor</code> is a command line tool to monitor DHT packets that go through this peer.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file <var>FILENAME</var>.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-k</code> <var>KEY</var> | <code>--key=</code><var>KEY</var></dt> 
<dd>use the query key <var>KEY</var>.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var></dt> 
<dd>Configure logging to write logs to <var>LOGFILE</var>.</dd> 
<dt><code>-T</code> <var>TIMEOUT</var> | <var>-timeout=</var><var>TIMEOUT</var></dt> 
<dd>how long should the monitor command run.</dd> 
<dt><code>-t</code> <var>TYPE</var> | <code>--type=</code><var>TYPE</var></dt> 
<dd>the block type to filter for.</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>be verbose.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
