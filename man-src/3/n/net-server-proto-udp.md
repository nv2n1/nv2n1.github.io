---
title: "Net::Server::Proto::UDP(3)"
name: "net-server-proto-udp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-proto-udp/"
description: "Net::Server::Proto::UDP – Net::Server UDP protocol."
---

<p>Net::Server::Proto::UDP – Net::Server UDP protocol.</p> <h2>SYNOPSIS</h2>
<pre><code>See Net::Server::Proto.</code></pre><h2>DESCRIPTION</h2>
<p>Protocol module for Net::Server. This module implements the SOCK_DGRAM socket type under INET (also known as UDP). See Net::Server::Proto.</p> <h2>PARAMETERS</h2>
<p>The following parameters may be specified in addition to normal command line parameters for a Net::Server. See Net::Server for more information on reading arguments.</p>
<dl> 
<dt>udp_recv_len</dt> 
<dd>Specifies the number of bytes to read from the UDP connection handle. Data will be read into $self-&gt;{'server'}-&gt;{'udp_data'}. Default is 4096. See IO::Socket::INET and recv.</dd> 
<dt>udp_recv_flags</dt> 
<dd>See recv. Default is 0.</dd> 
<dt>udp_broadcast</dt> 
<dd>Default is undef.</dd>
</dl> <h2>QUICK PARAMETER LIST</h2>
<pre>  Key               Value                    Default
  ## UDP protocol parameters
  udp_recv_len      \d+                      4096
  udp_recv_flags    \d+                      0
  udp_broadcast     bool                     undef
</pre> <h2>INTERNAL METHODS</h2>
<dl> 
<dt>&quot;object&quot;</dt> 
<dd>Returns an object with parameters suitable for eventual creation of a IO::Socket::INET object listening on UDP.</dd> 
<dt>&quot;connect&quot;</dt> 
<dd>Called when actually binding the port. Handles default parameters before calling parent method.</dd>
</dl> <h2>LICENCE</h2>
<p>Distributed under the same terms as Net::Server</p>
