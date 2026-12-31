---

title: "vanessa_socket_pipe(1)"
name: "vanessa_socket_pipe"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vanessa_socket_pipe/"
description: "vanessa_socket_pipe – Trivial TCP/IP pipe based on libvanessa_socket"
---

<p>vanessa_socket_pipe – Trivial TCP/IP pipe based on libvanessa_socket</p> <h2>SYNOPSIS</h2>
<pre><code>vanessa_socket_pipe [options]</code></pre><h2>DESCRIPTION</h2>
<p>A TCP/IP pipe is a user space programme that listens for TCP/IP connections on port on the local host and when a client connects makes a connection to a TCP port, possibly on another host. Once both connections are established data sent on one connection is relayed to the other, hence forming a bi-directional pipe.</p>
<p>Uses include enabling connections to specific ports on hosts behind a packet filter.</p>
<p>This code is intended primarily as an example of how many of the features of libvanessa_socket work.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c|--connection_limit:</b></dt> 
<dd>Maximum number of connections to accept simultaneously. A value of zero sets no limit on the number of simultaneous connections. (default 0)</dd> 
<dt><b>-d|--debug:</b></dt> 
<dd>Turn on verbose debuging to stderr.</dd> 
<dt><b>-h|--help:</b></dt> 
<dd>Display this message.</dd> 
<dt><b>-L|--listen_port:</b></dt> 
<dd>Port to listen on. (mandatory)</dd> 
<dt><b>-l|--listen_host:</b></dt> 
<dd>Address to listen on. May be a hostname or an IP address. If not defined then listen on all local addresses.</dd> 
<dt><b>-n|--no_lookup:</b></dt> 
<dd>Turn off lookup of hostnames and portnames. That is, hosts must be given as IP addresses and ports must be given as numbers.</dd> 
<dt><b>-O|--outgoing_port:</b></dt> 
<dd>Define a port to connect to. If not specified -l|--listen_port will be used.</dd> 
<dt><b>-o|--outgoing_host:</b></dt> 
<dd>Define host to connect to. May be a hostname or an IP address. (mandatory)</dd> 
<dt><b>-q|--quiet:</b></dt> 
<dd>Only log errors. Overriden by -d|--debug.</dd> 
<dt><b>-t|--timeout:</b></dt> 
<dd>Idle timeout in seconds. Value of zero sets infinite timeout. (default 1800)</dd> 
<dt><b>Notes:</b></dt> 
<dd>Default value for binary flags is off. <br/> -L|--listen_port and -o|--outgoing_host must be defined.</dd>
</dl> <h2>AUTHOR</h2>
<p>Simon Horman &lt;horms@verge.net.au&gt;</p>
