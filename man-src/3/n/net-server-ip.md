---
title: "Net::Server::IP(3)"
name: "net-server-ip"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-ip/"
description: "Net::Server::IP – IPv4 / IPv6 compatibility module"
---

<p>Net::Server::IP – IPv4 / IPv6 compatibility module</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Server::IP;
    my $sock = Net::Server::IP-&gt;new(
        LocalAddr =&gt; "[::]",
        LocalPort =&gt; 8080,
        Listen =&gt; 1,
    ) or die "IPv6 listen error: $@ $!";
    my $sock = Net::Server::IP-&gt;new(
        PeerAddr =&gt; "[::1]:8080",
    ) or die "IPv6 connect error: $@ $!";
    my $sock = Net::Server::IP-&gt;new(
        PeerAddr =&gt; "127.0.0.1:8080",
    ) or die "IPv4 connect error: $@ $!";</code></pre><h2>DESCRIPTION</h2>
<p>In order to support IPv6, Net::Server:IP inherits from either IO::Socket::IP or IO::Socket::INET6, whichever is available. This provides a consistent convention regardless of any differences between these modules. If only IPv4 is required based on its parameters, then neither module needs to be installed. Everything will still work fine by only inheriting from IO::Socket::INET. IO::Socket::IP will take preference, if available. To override this default behavior:</p>

<pre>    $Net::Server::IP::ipv6_package = 'Custom::Mod::Handle';
</pre> <h2>INPUTS</h2> <h3>$sock = Net::Server::IP-&gt;new( %args )</h3>
<p>Creates a new &quot;Net::Server::IP&quot; handle object. The arguments recognized are similar to &quot;IO::Socket::IP&quot; or &quot;IO::Socket::INET6&quot;. If the constructor fails, check $@ for the error message.</p>
<p>Special consideration applies to the following parameters:</p>
<dl> 
<dt>Family =&gt; INT (like &quot;IO::Socket::IP&quot;)</dt> 
 
<dt>Domain =&gt; INT (like &quot;IO::Socket::INET6&quot;)</dt> 
<dd>Address family for the socket. (e.g. &quot;AF_INET&quot;, &quot;AF_INET6&quot;) &quot;Domain&quot; is synonym for &quot;Family&quot;. Both args are the same. &quot;Family&quot; will take precedence if both are supplied. <p>If provided, this will be used to determine if IPv6 is required.</p> </dd> 
<dt>LocalHost =&gt; STRING</dt> 
 
<dt>LocalAddr =&gt; STRING</dt> 
 
<dt>PeerHost =&gt; STRING</dt> 
 
<dt>PeerAddr =&gt; STRING</dt> 
<dd>Hostname with optional Port. If &quot;Family&quot; is not provided, then this will be scanned as a hint for which &quot;Family&quot; to use.</dd> 
<dt>GetAddrInfoFlags =&gt; INT</dt> 
<dd>Normally with IO::Socket::IP, GetAddrInfoFlags will default this to Socket::AI_ADDRCONFIG. But this can cause problems on certain legacy emulation platforms, such as the OpenVZ spoofed venet and loopback interface. In such cases, GetAddrInfoFlags will default to 0 instead.</dd> 
<dt>V6Only =&gt; BOOL</dt> 
<dd>With IO::Socket::IP nothing will change. IO::Socket::INET6 normally ignores V6Only, so to make the convention consistent, now the same functionality will just work. So even if IO::Socket::IP is not installed, the V6Only option will be emulated with IO::Socket::INET6. <p>If V6Only is true, then IPv4 sockets will not work on this handle. Set V6Only to 0 to enable Dual-Stack sockets to support IPv4-mapped IPv6 addresses (i.e., ::ffff:127.0.0.1) within the same handle. If V6Only is not set or is undef, then the Dual-Stack behavior will be whatever the Operating System default is. To avoid expected behaviors across different platforms, the V6Only arg should always be explicitly set (i.e., 0 or 1) rather than letting the OS choose.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p>
<p>Rob Brown &lt;bbb@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>IO::Socket::IP, IO::Socket::INET, IO::Socket::INET6</p> <h2>LICENSE</h2>
<p>Distributed under the same terms as Net::Server</p>
