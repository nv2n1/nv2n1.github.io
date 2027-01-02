---
title: "gnunet-dht-put(1)"
name: "gnunet-dht-put"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-dht-put/"
description: "gnunet-dht-put – Issue a PUT request to the DHT to insert DATA under KEY."
---

<p><code>gnunet-dht-put</code> – Issue a PUT request to the DHT to insert <var>DATA</var> under <var>KEY</var>.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-dht-put</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-d</code> <var>DATA</var> | <code>--data=</code><var>DATA</var>] [<code>-e</code> <var>EXPIRATION</var> | <code>--expiration=</code><var>EXPIRATION</var>] [<code>-h</code> | <code>--help</code>] [<code>-k</code> <var>KEY</var> | <code>--key=</code><var>KEY</var>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var>] [<code>-R</code> | <code>--record</code>] [<code>-r</code> <var>LEVEL</var> | <code>--replication=</code><var>LEVEL</var>] [<code>-t</code> <var>TYPE</var> | <code>--type=</code><var>TYPE</var>] [<code>-V</code> | <code>--verbose</code>] [<code>-v</code> | <code>--version</code>] [<code>-x</code> | <code>--demultiplex</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-dht-put</code> is a command line tool to issue PUT requests to the DHT.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file <var>FILENAME</var>.</dd> 
<dt><code>-d</code> <var>DATA</var> | <code>--data=</code><var>DATA</var></dt> 
<dd>the data to insert under <var>KEY</var>.</dd> 
<dt><code>-e</code> <var>EXPIRATION</var> | <code>--expiration=</code><var>EXPIRATION</var></dt> 
<dd>how long to store this entry in the DHT (in seconds)</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-k</code> <var>KEY</var> | <code>--key=</code><var>KEY</var></dt> 
<dd>use the query key <var>KEY</var>.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var></dt> 
<dd>Configure logging to write logs to <var>LOGFILE</var>.</dd> 
<dt><code>-R</code> | <code>--record</code></dt> 
<dd>Set DHT's record route option for the request.</dd> 
<dt><code>-r</code> <var>LEVEL</var> | <var>-replication-level=</var><var>LEVEL</var></dt> 
<dd>Use the DHT replication level <var>LEVEL</var>.</dd> 
<dt><code>-t</code> <var>TYPE</var> | <var>-type=</var><var>TYPE</var></dt> 
<dd>the block type of <var>DATA</var>.</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>be verbose.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd> 
<dt><code>-x</code> | <code>--demultiplex</code></dt> 
<dd>Set DHT's demultiplex everywhere option.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
