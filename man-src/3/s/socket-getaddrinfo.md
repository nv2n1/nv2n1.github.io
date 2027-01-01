---
title: "Socket::GetAddrInfo(3)"
name: "socket-getaddrinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socket-getaddrinfo/"
description: "\"Socket::GetAddrInfo\" – address-family independent name resolving functions"
---

<p>&quot;Socket::GetAddrInfo&quot; – address-family independent name resolving functions</p> <h2>SYNOPSIS</h2>
<pre><code> use Socket qw( SOCK_STREAM );
 use Socket::GetAddrInfo qw( getaddrinfo getnameinfo );
 use IO::Socket;
 my %hints = ( socktype =&gt; SOCK_STREAM );
 my ( $err, @res ) = getaddrinfo( "www.google.com", "www", \%hints );
 die "Cannot resolve name - $err" if $err;
 my $sock;
 foreach my $ai ( @res ) {
    my $candidate = IO::Socket-&gt;new();
    $candidate-&gt;socket( $ai-&gt;{family}, $ai-&gt;{socktype}, $ai-&gt;{protocol} )
       or next;
    $candidate-&gt;connect( $ai-&gt;{addr} )
       or next;
    $sock = $candidate;
    last;
 }
 if( $sock ) {
    my ( $err, $host, $service ) = getnameinfo( $sock-&gt;peername );
    print "Connected to $host:$service\n" if !$err;
 }</code></pre><h2>DESCRIPTION</h2>
<p>The RFC 2553 functions &quot;getaddrinfo&quot; and &quot;getnameinfo&quot; provide an abstracted way to convert between a pair of host name/service name and socket addresses, or vice versa. &quot;getaddrinfo&quot; converts names into a set of arguments to pass to the socket() and connect() syscalls, and &quot;getnameinfo&quot; converts a socket address back into its host name/service name pair.</p>
<p>These functions provide a useful interface for performing either of these name resolution operation, without having to deal with IPv4/IPv6 transparency, or whether the underlying host can support IPv6 at all, or other such issues. However, not all platforms can support the underlying calls at the C layer, which means a dilema for authors wishing to write forward-compatible code. Either to support these functions, and cause the code not to work on older platforms, or stick to the older &quot;legacy&quot; resolvers such as gethostbyname(), which means the code becomes more portable.</p>
<p>This module attempts to solve this problem, by detecting at compiletime whether the underlying OS will support these functions. If it does not, the module will use pure-perl emulations of the functions using the legacy resolver functions instead. The emulations support the same interface as the real functions, and behave as close as is resonably possible to emulate using the legacy resolvers. See Socket::GetAddrInfo::Emul for details on the limits of this emulation.</p>
<p>As of Perl version 5.14.0, Perl already supports &quot;getaddrinfo&quot; in core. On such a system, this module simply uses the functions provided by &quot;Socket&quot;, and does not need to use its own compiled XS, or pure-perl legacy emulation.</p>
<p>As &quot;Socket&quot; in core now provides all the functions also provided by this module, it is likely this may be the last released version of this module. And code currently using this module would be advised to switch to using core &quot;Socket&quot; instead.</p> <h2>EXPORT TAGS</h2>
<p>The following tags may be imported by &quot;use Socket::GetAddrInfo qw( :tag )&quot;:</p>
<dl> 
<dt>AI</dt> 
<dd>Imports all of the &quot;AI_*&quot; constants for &quot;getaddrinfo&quot; flags</dd> 
<dt>NI</dt> 
<dd>Imports all of the &quot;NI_*&quot; constants for &quot;getnameinfo&quot; flags</dd> 
<dt>EAI</dt> 
<dd>Imports all of the &quot;EAI_*&quot; for error values</dd> 
<dt>constants</dt> 
<dd>Imports all of the above constants</dd>
</dl> <h2>FUNCTIONS</h2> <h3>( $err, @res ) = getaddrinfo( $host, $service, $hints )</h3>
<p>&quot;getaddrinfo&quot; turns human-readable text strings (containing hostnames, numeric addresses, service names, or port numbers) into sets of binary values containing socket-level representations of these addresses.</p>
<p>When given both host and service, this function attempts to resolve the host name to a set of network addresses, and the service name into a protocol and port number, and then returns a list of address structures suitable to <b>connect()</b> to it.</p>
<p>When given just a host name, this function attempts to resolve it to a set of network addresses, and then returns a list of these addresses in the returned structures.</p>
<p>When given just a service name, this function attempts to resolve it to a protocol and port number, and then returns a list of address structures that represent it suitable to <b>bind()</b> to.</p>
<p>When given neither name, it generates an error.</p>
<p>The optional $hints parameter can be passed a HASH reference to indicate how the results are generated. It may contain any of the following four fields:</p>
<dl> 
<dt>flags =&gt; INT</dt> 
<dd>A bitfield containing &quot;AI_*&quot; constants. At least the following flags will be available:</dd>
</dl> <ul> <li>&quot;AI_PASSIVE&quot; <p>Indicates that this resolution is for a local bind() for a passive (i.e. listening) socket, rather than an active (i.e. connecting) socket.</p> </li> <li>&quot;AI_CANONNAME&quot; <p>Indicates that the caller wishes the canonical hostname (&quot;canonname&quot;) field of the result to be filled in.</p> </li> <li>&quot;AI_NUMERICHOST&quot; <p>Indicates that the caller will pass a numeric address, rather than a hostname, and that &quot;getaddrinfo&quot; must not perform a resolve operation on this name. This flag will prevent a possibly-slow network lookup operation, and instead return an error, if a hostname is passed.</p> </li>
</ul> <p>Other flags may be provided by the OS.</p> <dl> 
<dt>family =&gt; INT</dt> 
<dd>Restrict to only generating addresses in this address family</dd> 
<dt>socktype =&gt; INT</dt> 
<dd>Restrict to only generating addresses of this socket type</dd> 
<dt>protocol =&gt; INT</dt> 
<dd>Restrict to only generating addresses for this protocol</dd>
</dl>
<p>Errors are indicated by the $err value returned; which will be non-zero in numeric context, and contain a string error message as a string. The value can be compared against any of the &quot;EAI_*&quot; constants to determine what the error is. Rather than explicitly checking, see also Socket::GetAddrInfo::Strict which provides functions that throw exceptions on errors.</p>
<p>If no error occurs, @res will contain HASH references, each representing one address. It will contain the following five fields:</p>
<dl> 
<dt>family =&gt; INT</dt> 
<dd>The address family (e.g. AF_INET)</dd> 
<dt>socktype =&gt; INT</dt> 
<dd>The socket type (e.g. SOCK_STREAM)</dd> 
<dt>protocol =&gt; INT</dt> 
<dd>The protocol (e.g. IPPROTO_TCP)</dd> 
<dt>addr =&gt; STRING</dt> 
<dd>The address in a packed string (such as would be returned by pack_sockaddr_in)</dd> 
<dt>canonname =&gt; STRING</dt> 
<dd>The canonical name for the host if the &quot;AI_CANONNAME&quot; flag was provided, or &quot;undef&quot; otherwise. This field will only be present on the first returned address.</dd>
</dl> <h3>( $err, $host, $service ) = getnameinfo( $addr, $flags, $xflags )</h3>
<p>&quot;getnameinfo&quot; turns a binary socket address into a pair of human-readable strings, containing the host name, numeric address, service name, or port number.</p>
<p>The optional $flags parameter is a bitfield containing &quot;NI_*&quot; constants. At least the following flags will be available:</p>
<ul> <li>&quot;NI_NUMERICHOST&quot; <p>Requests that a human-readable string representation of the numeric address is returned directly, rather than performing a name resolve operation that may convert it into a hostname.</p> </li> <li>&quot;NI_NUMERICSERV&quot; <p>Requests that the port number be returned directly as a number representation rather than performing a name resolve operation that may convert it into a service name.</p> </li> <li>&quot;NI_NAMEREQD&quot; <p>If a name resolve operation fails to provide a name, then this flag will cause &quot;getnameinfo&quot; to indicate an error, rather than returning the numeric representation as a human-readable string.</p> </li> <li>&quot;NI_DGRAM&quot; <p>Indicates that the socket address relates to a &quot;SOCK_DGRAM&quot; socket, for the services whose name differs between &quot;TCP&quot; and &quot;UDP&quot; protocols.</p> </li>
</ul>
<p>Other flags may be provided by the OS.</p>
<p>The optional $xflags parameter is a bitfield containing &quot;NIx_*&quot; constants. These are a Perl-level extension to the API, to indicate extra information.</p>
<ul> <li>&quot;NIx_NOHOST&quot; <p>Indicates that the caller is not interested in the hostname of the result, so it does not have to be converted; &quot;undef&quot; will be returned as the hostname.</p> </li> <li>&quot;NIx_NOSERV&quot; <p>Indicates that the caller is not interested in the service name of the result, so it does not have to be converted; &quot;undef&quot; will be returned as the service name.</p> </li>
</ul>
<p>Errors are indicated by the $err value returned; which will be non-zero in numeric context, and contain a string error message as a string. The value can be compared against any of the &quot;EAI_*&quot; constants to determine what the error is. Rather than explicitly checking, see also Socket::GetAddrInfo::Strict which provides functions that throw exceptions on errors.</p> <h2>EXAMPLES</h2> <h3>Lookup for &quot;connect&quot;</h3>
<p>The &quot;getaddrinfo&quot; function converts a hostname and a service name into a list of structures, each containing a potential way to connect() to the named service on the named host.</p>

<pre> my %hints = ( socktype =&gt; SOCK_STREAM );
 my ( $err, @res ) = getaddrinfo( $hostname, $servicename, \%hints );
 die &quot;Cannot getaddrinfo - $err&quot; if $err;
 my $sock;
 foreach my $ai ( @res ) {
    my $candidate = IO::Socket-&gt;new();
    $candidate-&gt;socket( $ai-&gt;{family}, $ai-&gt;{socktype}, $ai-&gt;{protocol} )
       or next;
    $candidate-&gt;connect( $ai-&gt;{addr} )
       or next;
    $sock = $candidate;
    last;
 }
</pre>
<p>Because a list of potential candidates is returned, the &quot;while&quot; loop tries each in turn until it it finds one that succeeds both the socket() and connect() calls.</p>
<p>This function performs the work of the legacy functions &quot;gethostbyname&quot;, &quot;getservbyname&quot;, &quot;inet_aton&quot; and &quot;pack_sockaddr_in&quot;.</p> <h3>Making a human-readable string out of an address</h3>
<p>The &quot;getnameinfo&quot; function converts a socket address, such as returned by &quot;getsockname&quot; or &quot;getpeername&quot;, into a pair of human-readable strings representing the address and service name.</p>

<pre> my ( $err, $hostname, $servicename ) = getnameinfo( $socket-&gt;peername );
 die &quot;Cannot getnameinfo - $err&quot; if $err;
 print &quot;The peer is connected from $hostname\n&quot;;
</pre>
<p>Since in this example only the hostname was used, the redundant conversion of the port number into a service name may be omitted by passing the &quot;NIx_NOSERV&quot; flag.</p>

<pre> my ( $err, $hostname ) = getnameinfo( $socket-&gt;peername, 0, NIx_NOSERV );
</pre>
<p>This function performs the work of the legacy functions &quot;unpack_sockaddr_in&quot;, &quot;inet_ntoa&quot;, &quot;gethostbyaddr&quot; and &quot;getservbyport&quot;.</p> <h3>Resolving hostnames into IP addresses</h3>
<p>To turn a hostname into a human-readable plain IP address use &quot;getaddrinfo&quot; to turn the hostname into a list of socket structures, then &quot;getnameinfo&quot; on each one to make it a readable IP address again.</p>

<pre> my ( $err, @res ) = getaddrinfo( $hostname, &quot;&quot;, { socktype =&gt; SOCK_RAW } );
 die &quot;Cannot getaddrinfo - $err&quot; if $err;
 while( my $ai = shift @res ) {
    my ( $err, $ipaddr ) = getnameinfo( $ai-&gt;{addr}, NI_NUMERICHOST, NIx_NOSERV );
    die &quot;Cannot getnameinfo - $err&quot; if $err;
    print &quot;$ipaddr\n&quot;;
 }
</pre>
<p>The &quot;socktype&quot; hint to &quot;getaddrinfo&quot; filters the results to only include one socket type and protocol. Without this most OSes return three combinations, for &quot;SOCK_STREAM&quot;, &quot;SOCK_DGRAM&quot; and &quot;SOCK_RAW&quot;, resulting in triplicate output of addresses. The &quot;NI_NUMERICHOST&quot; flag to &quot;getnameinfo&quot; causes it to return a string-formatted plain IP address, rather than reverse resolving it back into a hostname.</p>
<p>This combination performs the work of the legacy functions &quot;gethostbyname&quot; and &quot;inet_ntoa&quot;.</p> <h2>BUILDING WITHOUT XS CODE</h2>
<p>In some environments it may be preferred not to build the XS implementation, leaving a choice only of the core or pure-perl emulation implementations.</p>

<pre> $ perl Build.PL --pp
</pre>
<p>or</p>

<pre> $ PERL_SOCKET_GETADDRINFO_NO_BUILD_XS=1 perl Build.PL
</pre> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Appears to FAIL on older Darwin machines (e.g. &quot;osvers=8.11.1&quot;). The failure mode occurs in <i>t/02getnameinfo.t</i> and appears to relate to an endian bug; expecting to receive 80 and instead receiving 20480 (which is a 16-bit 80 byte-swapped).</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>&lt;http://tools.ietf.org/html/rfc2553&gt; - Basic Socket Interface Extensions for IPv6</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Christian Hansen &lt;chansen@cpan.org&gt; - for help with some XS features and Win32 build fixes.</p>
<p>Zefram &lt;zefram@fysh.org&gt; - for help with fixing some bugs in the XS code.</p>
<p>Reini Urban &lt;rurban@cpan.org&gt; - for help with older perls and more Win32 build fixes.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
