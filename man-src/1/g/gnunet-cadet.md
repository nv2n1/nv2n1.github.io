---
title: "gnunet-cadet(1)"
name: "gnunet-cadet"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-cadet/"
description: "gnunet-cadet – create or obtain information about CADET tunnels and peers"
---

<p><code>gnunet-cadet</code> – create or obtain information about CADET tunnels and peers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-cadet</code></td> <td>[<code>-C</code> <var>CONNECTION_ID</var> | <code>--connection=</code><var>CONNECTION_ID</var>] [<code>-d</code> | <code>--dump</code>] [<code>-e</code> | <code>--echo</code>] [<code>-o</code> <var>SHARED_SECRET</var> | <code>--open-port=</code><var>SHARED_SECRET</var>] [<code>-p</code> <var>PEER_ID</var> | <code>--peer=</code><var>PEER_ID</var>] [<code>-P</code> | <code>--peers</code>] [<code>-T</code> | <code>--tunnels</code>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-v</code> | <code>--version</code>] ⟨<var>PEER_ID</var>⟩ ⟨<var>SHARED_SECRET</var>⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-cadet</code> prints information about CADET tunnels and peers. It can also be used for command-line based CADET tunnels using the <code>-o</code> <var>SHARED_SECRET</var> option to open a port on a receiving <var>PEER_ID</var> and using <code>gnunet-cadet</code> ⟨<var>PEER_ID</var>⟩ ⟨<var>SHARED_SECRET</var>⟩ to establish one circuit to that peer from any other peer. The receiving process will only accept one incoming circuit, but several commands using the same <code>-o</code> can be issued to satisfy multiple requests. For one-to-many communication gnunet-social(1) may be better suited, however.</p>
<dl> 
<dt><code>-C</code> <var>CONNECTION_ID</var> | <code>--connection=</code><var>CONNECTION_ID</var></dt> 
<dd>Provide information about the connection <var>CONNECTION_ID</var>.</dd> 
<dt><code>-d</code> | <code>--dump</code></dt> 
<dd>Dump debug information to stderr.</dd> 
<dt><code>-e</code> | <code>--echo</code></dt> 
<dd>Activate echo mode.</dd> 
<dt><code>-o</code> <var>SHARED_SECRET</var> | <code>--open-port=</code><var>SHARED_SECRET</var></dt> 
<dd>Listen for connections using a shared secret, provided as <var>SHARED_SECRET</var>, among sender and recipient.</dd> 
<dt><code>-p</code> <var>PEER_ID</var> | <code>--peer=</code><var>PEER_ID</var></dt> 
<dd>Provide information about the peer <var>PEER_ID</var>.</dd> 
<dt><code>-P</code> | <code>--peers</code></dt> 
<dd>Provide information about all (known) peers.</dd> 
<dt><code>-T</code> | <code>--tunnels</code></dt> 
<dd>Provide information about all tunnels.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file <var>FILENAME</var>.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print the help page.</dd> 
<dt><code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var></dt> 
<dd>Configure logging to write logs to <var>FILENAME</var>.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print the GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
