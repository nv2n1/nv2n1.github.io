---
title: "Socket::GetAddrInfo::Strict(3)"
name: "socket-getaddrinfo-strict"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socket-getaddrinfo-strict/"
description: "\"Socket::GetAddrInfo::Strict\" – Provide Socket::GetAddrInfo functions which throw exceptions"
---

<p>&quot;Socket::GetAddrInfo::Strict&quot; – Provide Socket::GetAddrInfo functions which throw exceptions</p> <h2>SYNOPSIS</h2>
<pre><code> use Socket qw( SOCK_STREAM );
 use Socket::GetAddrInfo::Strict qw( getaddrinfo getnameinfo );
 use IO::Socket;
 my $sock;
 my %hints = ( socktype =&gt; SOCK_STREAM );
 my @res = getaddrinfo( "www.google.com", "www", \%hints );
 while( my $ai = shift @res ) {
    $sock = IO::Socket-&gt;new();
    $sock-&gt;socket( $ai-&gt;{family}, $ai-&gt;{socktype}, $ai-&gt;{protocol} ) or
       undef $sock, next;
    $sock-&gt;connect( $ai-&gt;{addr} ) or undef $sock, next;
    last;
 }
 if( $sock ) {
    my ( $host, $service ) = getnameinfo( $sock-&gt;peername );
    print "Connected to $host:$service\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>Socket::GetAddrInfo provides the functions of &quot;getaddrinfo&quot; and &quot;getnameinfo&quot;, which return lists whose first element is error value, or false indicating no error occurred.</p>
<p>This module wraps the functions provided by &quot;Socket::GetAddrInfo&quot; to check this error value, and throw an exception (using &quot;die&quot;) if an error occurred. If not, then the remaining values are returned as normal. This can simplify the logic of a program which otherwise simply throws its own exception on failure anyway.</p> <h2>FUNCTIONS</h2> <h3>@res = getaddrinfo( $host, $service, $hints )</h3>
<p>After a successful lookup, returns the list of address structures, as documented in Socket::GetAddrInfo. If the lookup fails, an exception containing the string form of the error is thrown instead.</p> <h3>( $host, $service ) = getnameinfo( $addr, $flags, $xflags )</h3>
<p>After a successful lookup, returns the host and service name, as documented in Socket::GetAddrInfo. If the lookup fails, an exception containing the string form of the error is thrown instead.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
