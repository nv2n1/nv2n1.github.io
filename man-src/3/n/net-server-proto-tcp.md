---
title: "Net::Server::Proto::TCP(3)"
name: "net-server-proto-tcp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-proto-tcp/"
description: "Net::Server::Proto::TCP – Protocol module for Net::Server."
---

<pre>  Net::Server::Proto::TCP - Net::Server TCP protocol.
</pre> <h2>SYNOPSIS</h2>
<pre><code>See Net::Server::Proto.</code></pre><h2>DESCRIPTION</h2>
<p>Protocol module for Net::Server. This module implements the SOCK_STREAM socket type under INET (also known as TCP). See Net::Server::Proto.</p> <h2>PARAMETERS</h2>
<p>There are no additional parameters that can be specified. See Net::Server for more information on reading arguments.</p> <h2>INTERNAL METHODS</h2>
<dl> 
<dt>&quot;object&quot;</dt> 
<dd>Returns an object with parameters suitable for eventual creation of a IO::Socket::INET object listening on UDP.</dd> 
<dt>&quot;log_connect&quot;</dt> 
<dd>Called before binding the socket to provide useful information to the logs.</dd> 
<dt>&quot;connect&quot;</dt> 
<dd>Called when actually binding the port. Handles default parameters before calling parent method.</dd> 
<dt>&quot;reconnect&quot;</dt> 
<dd>Called instead of connect method during a server hup.</dd> 
<dt>&quot;accept&quot;</dt> 
<dd>Override of the parent class to make sure necessary parameters are passed down to client sockets.</dd> 
<dt>&quot;poll_cb&quot;</dt> 
<dd>Allow for psgi compatible interface during HTTP server.</dd> 
<dt>&quot;read_until&quot;</dt> 
<dd>Takes a regular expression, reads from the socket until the regular expression is matched.</dd> 
<dt>&quot;hup_string&quot;</dt> 
<dd>Returns a unique identifier that can be passed to the re-exec'ed process during HUP.</dd> 
<dt>&quot;show&quot;</dt> 
<dd>Basic dumper of properties stored in the glob.</dd> 
<dt>&quot;AUTOLOAD&quot;</dt> 
<dd>Handle accessor methods.</dd>
</dl> <h2>LICENCE</h2>
<p>Distributed under the same terms as Net::Server</p>
