---
title: "Net::Server::Proto::UNIXDGRAM(3)"
name: "net-server-proto-unixdgram"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-proto-unixdgram/"
description: "Net::Server::Proto::UNIXDGRAM – Net::Server UNIXDGRAM protocol."
---

<p>Net::Server::Proto::UNIXDGRAM – Net::Server UNIXDGRAM protocol.</p> <h2>SYNOPSIS</h2>
<pre><code>See Net::Server::Proto.</code></pre><h2>DESCRIPTION</h2>
<p>Protocol module for Net::Server. This module implements the UNIX SOCK_DGRAM socket type. See Net::Server::Proto.</p>
<p>Any sockets created during startup will be chown'ed to the user and group specified in the startup arguments.</p> <h2>PARAMETERS</h2>
<p>The following parameters may be specified in addition to normal command line parameters for a Net::Server. See Net::Server for more information on reading arguments.</p>
<dl> 
<dt>udp_recv_len</dt> 
<dd>Specifies the number of bytes to read from the SOCK_DGRAM connection handle. Data will be read into $self-&gt;{'server'}-&gt;{'udp_data'}. Default is 4096. See IO::Socket::INET and recv.</dd> 
<dt>udp_recv_flags</dt> 
<dd>See recv. Default is 0.</dd>
</dl> <h2>QUICK PARAMETER LIST</h2>
<pre>  Key               Value                    Default
  ## UNIXDGRAM socket parameters
  udp_recv_len      \d+                      4096
  udp_recv_flags    \d+                      0
</pre> <h2>LICENCE</h2>
<p>Distributed under the same terms as Net::Server</p>
