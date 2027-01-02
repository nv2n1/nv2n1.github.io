---
title: "Net::SSLGlue::Socket(3)"
name: "net-sslglue-socket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sslglue-socket/"
description: "Net::SSLGlue::Socket – socket which can be either SSL or plain IP (IPv4/IPv6)"
---

<p>Net::SSLGlue::Socket – socket which can be either SSL or plain IP (IPv4/IPv6)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SSLGlue::Socket;
    # SSL right from start
    my $ssl = Net::SSLGlue::Socket-&gt;new(
        PeerHost =&gt; ...,  # IPv4|IPv6 address
        PeerPort =&gt; ...,
        SSL =&gt; 1,
        SSL_ca_path =&gt; ...
    );
    # SSL through upgrade of plain connection
    my $plain = Net::SSLGlue::Socket-&gt;new(...);
    $plain-&gt;start_SSL( SSL_ca_path =&gt; ... );
    ...
    $plain-&gt;stop_SSL</code></pre><h2>DESCRIPTION</h2>
<p>First, it is recommended to use IO::Socket::SSL directly instead of this module, since this kind of functionality is available in IO::Socket::SSL since version 1.994.</p>
<p>Net::SSLGlue::Socket implements a socket which can be either plain or SSL. If IO::Socket::IP or IO::Socket::INET6 are installed it will also transparently handle IPv6 connections.</p>
<p>A socket can be either start directly with SSL or it can be start plain and later be upgraded to SSL (because of a STARTTLS commando or similar) and also downgraded again.</p>
<p>It is possible but not recommended to use the socket in non-blocking mode, because in this case special care must be taken with SSL (see documentation of IO::Socket::SSL).</p>
<p>Additionally to the usual socket methods the following methods are defined or extended:</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>The method &quot;new&quot; of Net::SSLGlue::Socket can have the argument SSL. If this is true the SSL upgrade will be done immediately. If not set any SSL_* args will still be saved and used at a later start_SSL call.</dd> 
<dt>start_SSL</dt> 
<dd>This will upgrade the plain socket to SSL. See IO::Socket::SSL for arguments to &quot;start_SSL&quot;. Any SSL_* arguments given to new will be applied here too.</dd> 
<dt>stop_SSL</dt> 
<dd>This will downgrade the socket from SSL to plain.</dd> 
<dt>peer_certificate ...</dt> 
<dd>Once the SSL connection is established you can use this method to get information about the certificate. See the IO::Socket::SSL documentation.</dd> 
<dt>can_read(timeout)</dt> 
<dd>This will check for available data. For a plain socket this will only use &quot;select&quot; to check the socket, but for SSL it will check if there are any pending data before trying a select. Because SSL needs to read the whole frame before decryption can be done, a successful return of can_read is no guarantee that data can be read immediately, only that new data are either available or in the process of arriving.</dd>
</dl> <h2>SEE ALSO</h2>
<p>IO::Socket::SSL</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2013..2015, Steffen Ullrich. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
