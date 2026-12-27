---
title: "IO::Socket::IP(3)"
name: "io-socket-ip"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-socket-ip/"
description: "\"IO::Socket::IP\" – Family-neutral IP socket supporting both IPv4 and IPv6"
---

<p>&quot;IO::Socket::IP&quot; – Family-neutral IP socket supporting both IPv4 and IPv6</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Socket::IP;
   my $sock = IO::Socket::IP-&gt;new(
      PeerHost =&gt; "www.google.com",
      PeerPort =&gt; "http",
      Type     =&gt; SOCK_STREAM,
   ) or die "Cannot construct socket - $IO::Socket::errstr";
   my $familyname = ( $sock-&gt;sockdomain == PF_INET6 ) ? "IPv6" :
                    ( $sock-&gt;sockdomain == PF_INET  ) ? "IPv4" :
                                                        "unknown";
   printf "Connected to google via %s\n", $familyname;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a protocol-independent way to use IPv4 and IPv6 sockets, intended as a replacement for IO::Socket::INET. Most constructor arguments and methods are provided in a backward-compatible way. For a list of known differences, see the &quot;IO::Socket::INET&quot; INCOMPATIBILITIES section below.</p>
<p>It uses the <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) function to convert hostnames and service names or port numbers into sets of possible addresses to connect to or listen on. This allows it to work for IPv6 where the system supports it, while still falling back to IPv4-only on systems which don't.</p> <h2>REPLACING &quot;IO::Socket&quot; DEFAULT BEHAVIOUR</h2>
<p>By placing &quot;-register&quot; in the import list to &quot;IO::Socket::IP&quot;, it will register itself with IO::Socket as the class that handles &quot;PF_INET&quot;. It will also ask to handle &quot;PF_INET6&quot; as well, provided that constant is available.</p>
<p>Changing &quot;IO::Socket&quot;'s default behaviour means that calling the &quot;IO::Socket&quot; constructor with either &quot;PF_INET&quot; or &quot;PF_INET6&quot; as the &quot;Domain&quot; parameter will yield an &quot;IO::Socket::IP&quot; object.</p>

<pre>   use IO::Socket::IP -register;
   my $sock = IO::Socket-&gt;new(
      Domain    =&gt; PF_INET6,
      LocalHost =&gt; &quot;::1&quot;,
      Listen    =&gt; 1,
   ) or die &quot;Cannot create socket - $IO::Socket::errstr\n&quot;;
   print &quot;Created a socket of type &quot; . ref($sock) . &quot;\n&quot;;
</pre>
<p>Note that &quot;-register&quot; is a global setting that applies to the entire program; it cannot be applied only for certain callers, removed, or limited by lexical scope.</p> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre>   $sock = IO::Socket::IP-&gt;new( %args )
</pre>
<p>Creates a new &quot;IO::Socket::IP&quot; object, containing a newly created socket handle according to the named arguments passed. The recognised arguments are:</p>
<dl> 
<dt>PeerHost =&gt; STRING</dt> 
 
<dt>PeerService =&gt; STRING</dt> 
<dd>Hostname and service name for the peer to connect() to. The service name may be given as a port number, as a decimal string.</dd> 
<dt>PeerAddr =&gt; STRING</dt> 
 
<dt>PeerPort =&gt; STRING</dt> 
<dd>For symmetry with the accessor methods and compatibility with &quot;IO::Socket::INET&quot;, these are accepted as synonyms for &quot;PeerHost&quot; and &quot;PeerService&quot; respectively.</dd> 
<dt>PeerAddrInfo =&gt; ARRAY</dt> 
<dd>Alternate form of specifying the peer to connect() to. This should be an array of the form returned by &quot;Socket::getaddrinfo&quot;. <p>This parameter takes precedence over the &quot;Peer*&quot;, &quot;Family&quot;, &quot;Type&quot; and &quot;Proto&quot; arguments.</p> </dd> 
<dt>LocalHost =&gt; STRING</dt> 
 
<dt>LocalService =&gt; STRING</dt> 
<dd>Hostname and service name for the local address to bind() to.</dd> 
<dt>LocalAddr =&gt; STRING</dt> 
 
<dt>LocalPort =&gt; STRING</dt> 
<dd>For symmetry with the accessor methods and compatibility with &quot;IO::Socket::INET&quot;, these are accepted as synonyms for &quot;LocalHost&quot; and &quot;LocalService&quot; respectively.</dd> 
<dt>LocalAddrInfo =&gt; ARRAY</dt> 
<dd>Alternate form of specifying the local address to bind() to. This should be an array of the form returned by &quot;Socket::getaddrinfo&quot;. <p>This parameter takes precedence over the &quot;Local*&quot;, &quot;Family&quot;, &quot;Type&quot; and &quot;Proto&quot; arguments.</p> </dd> 
<dt>Family =&gt; INT</dt> 
<dd>The address family to pass to &quot;getaddrinfo&quot; (e.g. &quot;AF_INET&quot;, &quot;AF_INET6&quot;). Normally this will be left undefined, and &quot;getaddrinfo&quot; will search using any address family supported by the system.</dd> 
<dt>Type =&gt; INT</dt> 
<dd>The socket type to pass to &quot;getaddrinfo&quot; (e.g. &quot;SOCK_STREAM&quot;, &quot;SOCK_DGRAM&quot;). Normally defined by the caller; if left undefined &quot;getaddrinfo&quot; may attempt to infer the type from the service name.</dd> 
<dt>Proto =&gt; STRING or INT</dt> 
<dd>The IP protocol to use for the socket (e.g. 'tcp', &quot;IPPROTO_TCP&quot;, 'udp',&quot;IPPROTO_UDP&quot;). Normally this will be left undefined, and either &quot;getaddrinfo&quot; or the kernel will choose an appropriate value. May be given either in string name or numeric form.</dd> 
<dt>GetAddrInfoFlags =&gt; INT</dt> 
<dd>More flags to pass to the getaddrinfo() function. If not supplied, a default of &quot;AI_ADDRCONFIG&quot; will be used. <p>These flags will be combined with &quot;AI_PASSIVE&quot; if the &quot;Listen&quot; argument is given. For more information see the documentation about getaddrinfo() in the Socket module.</p> </dd> 
<dt>Listen =&gt; INT</dt> 
<dd>If defined, puts the socket into listening mode where new connections can be accepted using the &quot;accept&quot; method. The value given is used as the <a href="/docs/linux/man/2-listen/">listen</a>(2) queue size.</dd> 
<dt>ReuseAddr =&gt; BOOL</dt> 
<dd>If true, set the &quot;SO_REUSEADDR&quot; sockopt</dd> 
<dt>ReusePort =&gt; BOOL</dt> 
<dd>If true, set the &quot;SO_REUSEPORT&quot; sockopt (not all OSes implement this sockopt)</dd> 
<dt>Broadcast =&gt; BOOL</dt> 
<dd>If true, set the &quot;SO_BROADCAST&quot; sockopt</dd> 
<dt>Sockopts =&gt; ARRAY</dt> 
<dd>An optional array of other socket options to apply after the three listed above. The value is an ARRAY containing 2- or 3-element ARRAYrefs. Each inner array relates to a single option, giving the level and option name, and an optional value. If the value element is missing, it will be given the value of a platform-sized integer 1 constant (i.e. suitable to enable most of the common boolean options). <p>For example, both options given below are equivalent to setting &quot;ReuseAddr&quot;.</p>  <pre>   Sockopts =&gt; [
      [ SOL_SOCKET, SO_REUSEADDR ],
      [ SOL_SOCKET, SO_REUSEADDR, pack( &quot;i&quot;, 1 ) ],
   ]
    </pre> </dd> 
<dt>V6Only =&gt; BOOL</dt> 
<dd>If defined, set the &quot;IPV6_V6ONLY&quot; sockopt when creating &quot;PF_INET6&quot; sockets to the given value. If true, a listening-mode socket will only listen on the &quot;AF_INET6&quot; addresses; if false it will also accept connections from &quot;AF_INET&quot; addresses. <p>If not defined, the socket option will not be changed, and default value set by the operating system will apply. For repeatable behaviour across platforms it is recommended this value always be defined for listening-mode sockets.</p> <p>Note that not all platforms support disabling this option. Some, at least OpenBSD and MirBSD, will fail with &quot;EINVAL&quot; if you attempt to disable it. To determine whether it is possible to disable, you may use the class method</p>  <pre>   if( IO::Socket::IP-&gt;CAN_DISABLE_V6ONLY ) {
      ...
   }
   else {
      ...
   }
    </pre> <p>If your platform does not support disabling this option but you still want to listen for both &quot;AF_INET&quot; and &quot;AF_INET6&quot; connections you will have to create two listening sockets, one bound to each protocol.</p> </dd> 
<dt>MultiHomed</dt> 
<dd>This &quot;IO::Socket::INET&quot;-style argument is ignored, except if it is defined but false. See the &quot;IO::Socket::INET&quot; INCOMPATIBILITIES section below. <p>However, the behaviour it enables is always performed by &quot;IO::Socket::IP&quot;.</p> </dd> 
<dt>Blocking =&gt; BOOL</dt> 
<dd>If defined but false, the socket will be set to non-blocking mode. Otherwise it will default to blocking mode. See the NON-BLOCKING section below for more detail.</dd> 
<dt>Timeout =&gt; NUM</dt> 
<dd>If defined, gives a maximum time in seconds to block per connect() call when in blocking mode. If missing, no timeout is applied other than that provided by the underlying operating system. When in non-blocking mode this parameter is ignored. <p>Note that if the hostname resolves to multiple address candidates, the same timeout will apply to each connection attempt individually, rather than to the operation as a whole. Further note that the timeout does not apply to the initial hostname resolve operation, if connecting by hostname.</p> <p>This behaviour is copied inspired by &quot;IO::Socket::INET&quot;; for more fine grained control over connection timeouts, consider performing a nonblocking connect directly.</p> </dd>
</dl>
<p>If neither &quot;Type&quot; nor &quot;Proto&quot; hints are provided, a default of &quot;SOCK_STREAM&quot; and &quot;IPPROTO_TCP&quot; respectively will be set, to maintain compatibility with &quot;IO::Socket::INET&quot;. Other named arguments that are not recognised are ignored.</p>
<p>If neither &quot;Family&quot; nor any hosts or addresses are passed, nor any *AddrInfo, then the constructor has no information on which to decide a socket family to create. In this case, it performs a &quot;getaddrinfo&quot; call with the &quot;AI_ADDRCONFIG&quot; flag, no host name, and a service name of &quot;0&quot;, and uses the family of the first returned result.</p>
<p>If the constructor fails, it will set $IO::Socket::errstr and $@ to an appropriate error message; this may be from $! or it may be some other string; not every failure necessarily has an associated &quot;errno&quot; value.</p> <h3>new (one arg)</h3>
<pre>   $sock = IO::Socket::IP-&gt;new( $peeraddr )
</pre>
<p>As a special case, if the constructor is passed a single argument (as opposed to an even-sized list of key/value pairs), it is taken to be the value of the &quot;PeerAddr&quot; parameter. This is parsed in the same way, according to the behaviour given in the &quot;PeerHost&quot; AND &quot;LocalHost&quot; PARSING section below.</p> <h2>METHODS</h2>
<p>As well as the following methods, this class inherits all the methods in IO::Socket and IO::Handle.</p> <h3>sockhost_service</h3>
<pre>   ( $host, $service ) = $sock-&gt;sockhost_service( $numeric );
</pre>
<p>Returns the hostname and service name of the local address (that is, the socket address given by the &quot;sockname&quot; method).</p>
<p>If $numeric is true, these will be given in numeric form rather than being resolved into names.</p>
<p>The following four convenience wrappers may be used to obtain one of the two values returned here. If both host and service names are required, this method is preferable to the following wrappers, because it will call <a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a>(3) only once.</p> <h3>sockhost</h3>
<pre>   $addr = $sock-&gt;sockhost;
</pre>
<p>Return the numeric form of the local address as a textual representation</p> <h3>sockport</h3>
<pre>   $port = $sock-&gt;sockport;
</pre>
<p>Return the numeric form of the local port number</p> <h3>sockhostname</h3>
<pre>   $host = $sock-&gt;sockhostname;
</pre>
<p>Return the resolved name of the local address</p> <h3>sockservice</h3>
<pre>   $service = $sock-&gt;sockservice;
</pre>
<p>Return the resolved name of the local port number</p> <h3>sockaddr</h3>
<pre>   $addr = $sock-&gt;sockaddr;
</pre>
<p>Return the local address as a binary octet string</p> <h3>peerhost_service</h3>
<pre>   ( $host, $service ) = $sock-&gt;peerhost_service( $numeric );
</pre>
<p>Returns the hostname and service name of the peer address (that is, the socket address given by the &quot;peername&quot; method), similar to the &quot;sockhost_service&quot; method.</p>
<p>The following four convenience wrappers may be used to obtain one of the two values returned here. If both host and service names are required, this method is preferable to the following wrappers, because it will call <a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a>(3) only once.</p> <h3>peerhost</h3>
<pre>   $addr = $sock-&gt;peerhost;
</pre>
<p>Return the numeric form of the peer address as a textual representation</p> <h3>peerport</h3>
<pre>   $port = $sock-&gt;peerport;
</pre>
<p>Return the numeric form of the peer port number</p> <h3>peerhostname</h3>
<pre>   $host = $sock-&gt;peerhostname;
</pre>
<p>Return the resolved name of the peer address</p> <h3>peerservice</h3>
<pre>   $service = $sock-&gt;peerservice;
</pre>
<p>Return the resolved name of the peer port number</p> <h3>peeraddr</h3>
<pre>   $addr = $peer-&gt;peeraddr;
</pre>
<p>Return the peer address as a binary octet string</p> <h3>as_inet</h3>
<pre>   $inet = $sock-&gt;as_inet;
</pre>
<p>Returns a new IO::Socket::INET instance wrapping the same filehandle. This may be useful in cases where it is required, for backward-compatibility, to have a real object of &quot;IO::Socket::INET&quot; type instead of &quot;IO::Socket::IP&quot;. The new object will wrap the same underlying socket filehandle as the original, so care should be taken not to continue to use both objects concurrently. Ideally the original $sock should be discarded after this method is called.</p>
<p>This method checks that the socket domain is &quot;PF_INET&quot; and will throw an exception if it isn't.</p> <h2>NON-BLOCKING</h2>
<p>If the constructor is passed a defined but false value for the &quot;Blocking&quot; argument then the socket is put into non-blocking mode. When in non-blocking mode, the socket will not be set up by the time the constructor returns, because the underlying <a href="/docs/linux/man/2-connect/">connect</a>(2) syscall would otherwise have to block.</p>
<p>The non-blocking behaviour is an extension of the &quot;IO::Socket::INET&quot; API, unique to &quot;IO::Socket::IP&quot;, because the former does not support multi-homed non-blocking connect.</p>
<p>When using non-blocking mode, the caller must repeatedly check for writeability on the filehandle (for instance using &quot;select&quot; or &quot;IO::Poll&quot;). Each time the filehandle is ready to write, the &quot;connect&quot; method must be called, with no arguments. Note that some operating systems, most notably &quot;MSWin32&quot; do not report a connect() failure using write-ready; so you must also select() for exceptional status.</p>
<p>While &quot;connect&quot; returns false, the value of $! indicates whether it should be tried again (by being set to the value &quot;EINPROGRESS&quot;, or &quot;EWOULDBLOCK&quot; on MSWin32), or whether a permanent error has occurred (e.g. &quot;ECONNREFUSED&quot;).</p>
<p>Once the socket has been connected to the peer, &quot;connect&quot; will return true and the socket will now be ready to use.</p>
<p>Note that calls to the platform's underlying <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) function may block. If &quot;IO::Socket::IP&quot; has to perform this lookup, the constructor will block even when in non-blocking mode.</p>
<p>To avoid this blocking behaviour, the caller should pass in the result of such a lookup using the &quot;PeerAddrInfo&quot; or &quot;LocalAddrInfo&quot; arguments. This can be achieved by using Net::LibAsyncNS, or the <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) function can be called in a child process.</p>

<pre>   use IO::Socket::IP;
   use Errno qw( EINPROGRESS EWOULDBLOCK );
   my @peeraddrinfo = ... # Caller must obtain the getaddrinfo result here
   my $socket = IO::Socket::IP-&gt;new(
      PeerAddrInfo =&gt; \@peeraddrinfo,
      Blocking     =&gt; 0,
   ) or die &quot;Cannot construct socket - $@&quot;;
   while( !$socket-&gt;connect and ( $! == EINPROGRESS || $! == EWOULDBLOCK ) ) {
      my $wvec = '';
      vec( $wvec, fileno $socket, 1 ) = 1;
      my $evec = '';
      vec( $evec, fileno $socket, 1 ) = 1;
      select( undef, $wvec, $evec, undef ) or die &quot;Cannot select - $!&quot;;
   }
   die &quot;Cannot connect - $!&quot; if $!;
   ...
</pre>
<p>The example above uses select(), but any similar mechanism should work analogously. &quot;IO::Socket::IP&quot; takes care when creating new socket filehandles to preserve the actual file descriptor number, so such techniques as &quot;poll&quot; or &quot;epoll&quot; should be transparent to its reallocation of a different socket underneath, perhaps in order to switch protocol family between &quot;PF_INET&quot; and &quot;PF_INET6&quot;.</p>
<p>For another example using &quot;IO::Poll&quot; and &quot;Net::LibAsyncNS&quot;, see the <i>examples/nonblocking_libasyncns.pl</i> file in the module distribution.</p> <h2>&quot;PeerHost&quot; AND &quot;LocalHost&quot; PARSING</h2>
<p>To support the &quot;IO::Socket::INET&quot; API, the host and port information may be passed in a single string rather than as two separate arguments.</p>
<p>If either &quot;LocalHost&quot; or &quot;PeerHost&quot; (or their &quot;...Addr&quot; synonyms) have any of the following special forms then special parsing is applied.</p>
<p>The value of the &quot;...Host&quot; argument will be split to give both the hostname and port (or service name):</p>

<pre>   hostname.example.org:http    # Host name
   192.0.2.1:80                 # IPv4 address
   [2001:db8::1]:80             # IPv6 address
</pre>
<p>In each case, the port or service name (e.g. 80) is passed as the &quot;LocalService&quot; or &quot;PeerService&quot; argument.</p>
<p>Either of &quot;LocalService&quot; or &quot;PeerService&quot; (or their &quot;...Port&quot; synonyms) can be either a service name, a decimal number, or a string containing both a service name and number, in a form such as</p>

<pre>   http(80)
</pre>
<p>In this case, the name (&quot;http&quot;) will be tried first, but if the resolver does not understand it then the port number (80) will be used instead.</p>
<p>If the &quot;...Host&quot; argument is in this special form and the corresponding &quot;...Service&quot; or &quot;...Port&quot; argument is also defined, the one parsed from the &quot;...Host&quot; argument will take precedence and the other will be ignored.</p> <h3>split_addr</h3>
<pre>   ( $host, $port ) = IO::Socket::IP-&gt;split_addr( $addr )
</pre>
<p>Utility method that provides the parsing functionality described above. Returns a 2-element list, containing either the split hostname and port description if it could be parsed, or the given address and &quot;undef&quot; if it was not recognised.</p>

<pre>   IO::Socket::IP-&gt;split_addr( &quot;hostname:http&quot; );
                                # ( &quot;hostname&quot;,  &quot;http&quot; )
   IO::Socket::IP-&gt;split_addr( &quot;192.0.2.1:80&quot; );
                                # ( &quot;192.0.2.1&quot;, &quot;80&quot;   )
   IO::Socket::IP-&gt;split_addr( &quot;[2001:db8::1]:80&quot; );
                                # ( &quot;2001:db8::1&quot;, &quot;80&quot; )
   IO::Socket::IP-&gt;split_addr( &quot;something.else&quot; );
                                # ( &quot;something.else&quot;, undef )
</pre> <h3>join_addr</h3>
<pre>   $addr = IO::Socket::IP-&gt;join_addr( $host, $port )
</pre>
<p>Utility method that performs the reverse of &quot;split_addr&quot;, returning a string formed by joining the specified host address and port number. The host address will be wrapped in &quot;[]&quot; brackets if required (because it is a raw IPv6 numeric address).</p>
<p>This can be especially useful when combined with the &quot;sockhost_service&quot; or &quot;peerhost_service&quot; methods.</p>

<pre>   say &quot;Connected to &quot;, IO::Socket::IP-&gt;join_addr( $sock-&gt;peerhost_service );
</pre> <h2>&quot;IO::Socket::INET&quot; INCOMPATIBILITIES</h2>
<ul> <li>The behaviour enabled by &quot;MultiHomed&quot; is in fact implemented by &quot;IO::Socket::IP&quot; as it is required to correctly support searching for a useable address from the results of the <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) call. The constructor will ignore the value of this argument, except if it is defined but false. An exception is thrown in this case, because that would request it disable the <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) search behaviour in the first place.</li> <li>&quot;IO::Socket::IP&quot; implements both the &quot;Blocking&quot; and &quot;Timeout&quot; parameters, but it implements the interaction of both in a different way. <p>In &quot;::INET&quot;, supplying a timeout overrides the non-blocking behaviour, meaning that the connect() operation will still block despite that the caller asked for a non-blocking socket. This is not explicitly specified in its documentation, nor does this author believe that is a useful behaviour - it appears to come from a quirk of implementation.</p> <p>In &quot;::IP&quot; therefore, the &quot;Blocking&quot; parameter takes precedence - if a non-blocking socket is requested, no operation will block. The &quot;Timeout&quot; parameter here simply defines the maximum time that a blocking connect() call will wait, if it blocks at all.</p> <p>In order to specifically obtain the &quot;blocking connect then non-blocking send and receive&quot; behaviour of specifying this combination of options to &quot;::INET&quot; when using &quot;::IP&quot;, perform first a blocking connect, then afterwards turn the socket into nonblocking mode.</p>  <pre>   my $sock = IO::Socket::IP-&gt;new(
      PeerHost =&gt; $peer,
      Timeout =&gt; 20,
   ) or die &quot;Cannot connect - $@&quot;;
   $sock-&gt;blocking( 0 );
    </pre> <p>This code will behave identically under both &quot;IO::Socket::INET&quot; and &quot;IO::Socket::IP&quot;.</p> </li>
</ul> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Investigate whether &quot;POSIX::dup2&quot; upsets BSD's &quot;kqueue&quot; watchers, and if so, consider what possible workarounds might be applied.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
