---
title: "Net::Server::Proto::UNIX(3)"
name: "net-server-proto-unix"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-proto-unix/"
description: "Net::Server::Proto::UNIX – Net::Server UNIX protocol."
---

<p>Net::Server::Proto::UNIX – Net::Server UNIX protocol.</p> <h2>SYNOPSIS</h2>
<pre><code>See Net::Server::Proto.</code></pre><h2>DESCRIPTION</h2>
<p>Protocol module for Net::Server. This module implements the UNIX SOCK_STREAM socket type. See Net::Server::Proto.</p>
<p>Any sockets created during startup will be chown'ed to the user and group specified in the startup arguments.</p> <h2>PARAMETERS</h2>
<p>The following parameters may be specified in addition to normal command line parameters for a Net::Server. See Net::Server for more information on reading arguments.</p>
<dl> 
<dt>unix_type</dt> 
<dd>Can be either SOCK_STREAM or SOCK_DGRAM (default is SOCK_STREAM). This can also be passed on the port line (see Net::Server::Proto). <p>However, this method is deprecated. If you want SOCK_STREAM - just use proto UNIX without any other arguments. If you'd like SOCK_DGRAM, use the new proto UNIXDGRAM.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>NS_unix_path/NS_unix_type</dt> 
<dd>In addition to the standard NS_ methods of Net::Server::Proto classes, the UNIX types also have legacy calls to NS_unix_path and NS_unix_type. <p>Since version 2.000, NS_unix_path is simply an alias to NS_port. NS_unix_type is now redundant with NS_proto.</p> <p>These methods were missing between version 2.000 and 2.003 but have been returned as legacy bridges.</p> </dd>
</dl> <h2>QUICK PARAMETER LIST</h2>
<pre>  Key               Value                    Default
  # deprecated UNIX socket parameters
  unix_type         (SOCK_STREAM|SOCK_DGRAM) SOCK_STREAM
  port              &quot;filename&quot;               undef
  # more recent usage
  port              &quot;filename / UNIX&quot;
  port              &quot;filename / UNIXDGRAM&quot;
</pre> <h2>LICENCE</h2>
<p>Distributed under the same terms as Net::Server</p>
