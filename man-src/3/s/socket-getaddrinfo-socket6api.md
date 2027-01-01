---
title: "Socket::GetAddrInfo::Socket6api(3)"
name: "socket-getaddrinfo-socket6api"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socket-getaddrinfo-socket6api/"
description: "\"Socket::GetAddrInfo::Socket6api\" – Provide Socket::GetAddrInfo functions using Socket6 API"
---

<p>&quot;Socket::GetAddrInfo::Socket6api&quot; – Provide Socket::GetAddrInfo functions using Socket6 API</p> <h2>SYNOPSIS</h2>
<pre><code> use Socket qw( AF_UNSPEC SOCK_STREAM );
 use Socket::GetAddrInfo::Socket6api qw( getaddrinfo getnameinfo );
 my $sock;
 my @res = getaddrinfo( "www.google.com", "www", AF_UNSPEC, SOCK_STREAM );
 die "Cannot resolve name - $res[0]" if @res == 1;
 while( @res &gt;= 5 ) {
    my ( $family, $socktype, $protocol, $addr, undef ) = splice @res, 0, 5, ();
    $sock = IO::Socket-&gt;new();
    $sock-&gt;socket( $family, $socktype, $protocol ) or
      undef $sock, next;
    $sock-&gt;connect( $addr ) or undef $sock, next;
    last;
 }
 if( $sock ) {
    my ( $host, $service ) = getnameinfo( $sock-&gt;peername );
    print "Connected to $host:$service\n" if defined $host;
 }</code></pre><h2>DESCRIPTION</h2>
<p>Socket::GetAddrInfo provides the functions of &quot;getaddrinfo&quot; and &quot;getnameinfo&quot; using a convenient interface where hints and address structures are represented as hashes. Socket6 also provides these functions, in a form taking and returning flat lists of values.</p>
<p>This module wraps the functions provided by &quot;Socket::GetAddrInfo&quot; to provide them in an identical API to &quot;Socket6&quot;. It is intended to stand as a utility for existing code written for the &quot;Socket6&quot; API to use these functions instead.</p> <h2>FUNCTIONS</h2> <h3>@res = getaddrinfo( $host, $service, $family, $socktype, $protocol, $flags )</h3>
<p>This version of the API takes the hints values as separate ordered parameters. Unspecified parameters should be passed as 0.</p>
<p>If successful, this function returns a flat list of values, five for each returned address structure. Each group of five elements will contain, in order, the &quot;family&quot;, &quot;socktype&quot;, &quot;protocol&quot;, &quot;addr&quot; and &quot;canonname&quot; values of the address structure.</p>
<p>If unsuccessful, it will return a single value, containing the string error message. To remain compatible with the &quot;Socket6&quot; interface, this value does not have the error integer part.</p> <h3>( $host, $service ) = getnameinfo( $addr, $flags )</h3>
<p>This version of the API returns only the host name and service name, if successfully resolved. On error, it will return an empty list. To remain compatible with the &quot;Socket6&quot; interface, no error information will be supplied.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
