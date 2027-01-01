---
title: "AnyEvent::Socket(3)"
name: "anyevent-socket"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-socket/"
description: "AnyEvent::Socket – useful IPv4 and IPv6 stuff. also unix domain sockets. and stuff."
---

<p>AnyEvent::Socket – useful IPv4 and IPv6 stuff. also unix domain sockets. and stuff.</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::Socket;
   
   tcp_connect "gameserver.deliantra.net", 13327, sub {
      my ($fh) = @_
         or die "gameserver.deliantra.net connect failed: $!";
   
      # enjoy your filehandle
   };
   
   # a simple tcp server
   tcp_server undef, 8888, sub {
      my ($fh, $host, $port) = @_;
   
      syswrite $fh, "The internet is full, $host:$port. Go away!\015\012";
   };</code></pre><h2>DESCRIPTION</h2>
<p>This module implements various utility functions for handling internet protocol addresses and sockets, in an as transparent and simple way as possible.</p>
<p>All functions documented without &quot;AnyEvent::Socket::&quot; prefix are exported by default.</p>
<dl> 
<dt>$ipn = parse_ipv4 $dotted_quad</dt> 
<dd>Tries to parse the given dotted quad IPv4 address and return it in octet form (or undef when it isn't in a parsable format). Supports all forms specified by POSIX (e.g. 10.0.0.1, 10.1, &quot;10.0x020304&quot;, 0x12345678 or 0377.0377.0377.0377).</dd> 
<dt>$ipn = parse_ipv6 $textual_ipv6_address</dt> 
<dd>Tries to parse the given IPv6 address and return it in octet form (or undef when it isn't in a parsable format). <p>Should support all forms specified by RFC 2373 (and additionally all IPv4 forms supported by parse_ipv4). Note that scope-id's are not supported (and will not parse).</p> <p>This function works similarly to &quot;inet_pton AF_INET6, ...&quot;.</p> <p>Example:</p>  <pre>   print unpack &quot;H*&quot;, parse_ipv6 &quot;2002:5345::10.0.0.1&quot;;
   # =&gt; 2002534500000000000000000a000001
   print unpack &quot;H*&quot;, parse_ipv6 &quot;192.89.98.1&quot;;
   # =&gt; 00000000000000000000ffffc0596201
    </pre> </dd> 
<dt>$token = parse_unix $hostname</dt> 
<dd>This function exists mainly for symmetry to the other &quot;parse_protocol&quot; functions - it takes a hostname and, if it is &quot;unix/&quot;, it returns a special address token, otherwise &quot;undef&quot;. <p>The only use for this function is probably to detect whether a hostname matches whatever AnyEvent uses for unix domain sockets.</p> </dd> 
<dt>$ipn = parse_address $ip</dt> 
<dd>Combines &quot;parse_ipv4&quot;, &quot;parse_ipv6&quot; and &quot;parse_unix&quot; in one function. The address here refers to the host address (not socket address) in network form (binary). <p>If the $text is &quot;unix/&quot;, then this function returns a special token recognised by the other functions in this module to mean &quot;UNIX domain socket&quot;.</p> <p>If the $text to parse is a plain IPv4 or mapped IPv4 in IPv6 address (:ffff::&lt;ipv4&gt;), then it will be treated as an IPv4 address and four octets will be returned. If you don't want that, you have to call &quot;parse_ipv4&quot; and/or &quot;parse_ipv6&quot; manually (the latter always returning a 16 octet IPv6 address for mapped IPv4 addresses).</p> <p>Example:</p>  <pre>   print unpack &quot;H*&quot;, parse_address &quot;10.1.2.3&quot;;
   # =&gt; 0a010203
    </pre> </dd> 
<dt>$ipn = AnyEvent::Socket::aton $ip</dt> 
<dd>Same as &quot;parse_address&quot;, but not exported (think &quot;Socket::inet_aton&quot; but <i>without</i> name resolution).</dd> 
<dt>($name, $aliases, $proto) = getprotobyname $name</dt> 
<dd>Works like the builtin function of the same name, except it tries hard to work even on broken platforms (well, that's windows), where getprotobyname is traditionally very unreliable. <p>Example: get the protocol number for TCP (usually 6)</p>  <pre>   my $proto = getprotobyname &quot;tcp&quot;;
    </pre> </dd> 
<dt>($host, $service) = parse_hostport $string[, $default_service]</dt> 
<dd>Splitting a string of the form &quot;hostname:port&quot; is a common problem. Unfortunately, just splitting on the colon makes it hard to specify IPv6 addresses and doesn't support the less common but well standardised &quot;[ip literal]&quot; syntax. <p>This function tries to do this job in a better way, it supports (at least) the following formats, where &quot;port&quot; can be a numerical port number of a service name, or a &quot;name=port&quot; string, and the &quot; port&quot; and &quot;:port&quot; parts are optional. Also, everywhere where an IP address is supported a hostname or unix domain socket address is also supported (see &quot;parse_unix&quot;), and strings starting with &quot;/&quot; will also be interpreted as unix domain sockets.</p>  <pre>   hostname:port    e.g. &quot;www.linux.org&quot;, &quot;www.x.de:443&quot;, &quot;www.x.de:https=443&quot;,
   ipv4:port        e.g. &quot;198.182.196.56&quot;, &quot;127.1:22&quot;
   ipv6             e.g. &quot;::1&quot;, &quot;affe::1&quot;
   [ipv4or6]:port   e.g. &quot;[::1]&quot;, &quot;[10.0.1]:80&quot;
   [ipv4or6] port   e.g. &quot;[127.0.0.1]&quot;, &quot;[www.x.org] 17&quot;
   ipv4or6 port     e.g. &quot;::1 443&quot;, &quot;10.0.0.1 smtp&quot;
   unix/:path       e.g. &quot;unix/:/path/to/socket&quot;
   /path            e.g. &quot;/path/to/socket&quot;
    </pre> <p>It also supports defaulting the service name in a simple way by using $default_service if no service was detected. If neither a service was detected nor a default was specified, then this function returns the empty list. The same happens when a parse error was detected, such as a hostname with a colon in it (the function is rather forgiving, though).</p> <p>Example:</p>  <pre>  print join &quot;,&quot;, parse_hostport &quot;localhost:443&quot;;
  # =&gt; &quot;localhost,443&quot;
  print join &quot;,&quot;, parse_hostport &quot;localhost&quot;, &quot;https&quot;;
  # =&gt; &quot;localhost,https&quot;
  print join &quot;,&quot;, parse_hostport &quot;[::1]&quot;;
  # =&gt; &quot;,&quot; (empty list)
  print join &quot;,&quot;, parse_hostport &quot;/tmp/debug.sock&quot;;
  # =&gt; &quot;unix/&quot;, &quot;/tmp/debug.sock&quot;
    </pre> </dd> 
<dt>$string = format_hostport $host, $port</dt> 
<dd>Takes a host (in textual form) and a port and formats in unambigiously in a way that &quot;parse_hostport&quot; can parse it again. $port can be &quot;undef&quot;.</dd> 
<dt>$sa_family = address_family $ipn</dt> 
<dd>Returns the address family/protocol-family (AF_xxx/PF_xxx, in one value :) of the given host address in network format.</dd> 
<dt>$text = format_ipv4 $ipn</dt> 
<dd>Expects a four octet string representing a binary IPv4 address and returns its textual format. Rarely used, see &quot;format_address&quot; for a nicer interface.</dd> 
<dt>$text = format_ipv6 $ipn</dt> 
<dd>Expects a sixteen octet string representing a binary IPv6 address and returns its textual format. Rarely used, see &quot;format_address&quot; for a nicer interface.</dd> 
<dt>$text = format_address $ipn</dt> 
<dd>Covnvert a host address in network format (e.g. 4 octets for IPv4 or 16 octets for IPv6) and convert it into textual form. <p>Returns &quot;unix/&quot; for UNIX domain sockets.</p> <p>This function works similarly to &quot;inet_ntop AF_INET || AF_INET6, ...&quot;, except it automatically detects the address type.</p> <p>Returns &quot;undef&quot; if it cannot detect the type.</p> <p>If the $ipn is a mapped IPv4 in IPv6 address (:ffff::&lt;ipv4&gt;), then just the contained IPv4 address will be returned. If you do not want that, you have to call &quot;format_ipv6&quot; manually.</p> <p>Example:</p>  <pre>   print format_address &quot;\x01\x02\x03\x05&quot;;
   =&gt; 1.2.3.5
    </pre> </dd> 
<dt>$text = AnyEvent::Socket::ntoa $ipn</dt> 
<dd>Same as format_address, but not exported (think &quot;inet_ntoa&quot;).</dd> 
<dt>inet_aton $name_or_address, $cb-&gt;(@addresses)</dt> 
<dd>Works similarly to its Socket counterpart, except that it uses a callback. Use the length to distinguish between ipv4 and ipv6 (4 octets for IPv4, 16 for IPv6), or use &quot;format_address&quot; to convert it to a more readable format. <p>Note that &quot;resolve_sockaddr&quot;, while initially a more complex interface, resolves host addresses, IDNs, service names and SRV records and gives you an ordered list of socket addresses to try and should be preferred over &quot;inet_aton&quot;.</p> <p>Example.</p>  <pre>   inet_aton &quot;www.google.com&quot;, my $cv = AE::cv;
   say unpack &quot;H*&quot;, $_
      for $cv-&gt;recv;
   # =&gt; d155e363
   # =&gt; d155e367 etc.
   inet_aton &quot;ipv6.google.com&quot;, my $cv = AE::cv;
   say unpack &quot;H*&quot;, $_
      for $cv-&gt;recv;
   # =&gt; 20014860a00300000000000000000068
    </pre> </dd> 
<dt>$sa = AnyEvent::Socket::pack_sockaddr $service, $host</dt> 
<dd>Pack the given port/host combination into a binary sockaddr structure. Handles both IPv4 and IPv6 host addresses, as well as UNIX domain sockets ($host == &quot;unix/&quot; and $service == absolute pathname). <p>Example:</p>  <pre>   my $bind = AnyEvent::Socket::pack_sockaddr 43, v195.234.53.120;
   bind $socket, $bind
      or die &quot;bind: $!&quot;;
    </pre> </dd> 
<dt>($service, $host) = AnyEvent::Socket::unpack_sockaddr $sa</dt> 
<dd>Unpack the given binary sockaddr structure (as used by bind, getpeername etc.) into a &quot;$service, $host&quot; combination. <p>For IPv4 and IPv6, $service is the port number and $host the host address in network format (binary).</p> <p>For UNIX domain sockets, $service is the absolute pathname and $host is a special token that is understood by the other functions in this module (&quot;format_address&quot; converts it to &quot;unix/&quot;).</p> </dd> 
<dt>AnyEvent::Socket::resolve_sockaddr $node, $service, $proto, $family, $type, $cb-&gt;([$family, $type, $proto, $sockaddr], ...)</dt> 
<dd>Tries to resolve the given nodename and service name into protocol families and sockaddr structures usable to connect to this node and service in a protocol-independent way. It works remotely similar to the getaddrinfo posix function. <p>For internet addresses, $node is either an IPv4 or IPv6 address, an internet hostname (DNS domain name or IDN), and $service is either a service name (port name from <i>/etc/services</i>) or a numerical port number. If both $node and $service are names, then SRV records will be consulted to find the real service, otherwise they will be used as-is. If you know that the service name is not in your services database, then you can specify the service in the format &quot;name=port&quot; (e.g. &quot;http=80&quot;).</p> <p>If a host cannot be found via DNS, then it will be looked up in <i>/etc/hosts</i> (or the file specified via $ENV{PERL_ANYEVENT_HOSTS}). If they are found, the addresses there will be used. The effect is as if entries from <i>/etc/hosts</i> would yield &quot;A&quot; and &quot;AAAA&quot; records for the host name unless DNS already had records for them.</p> <p>For UNIX domain sockets, $node must be the string &quot;unix/&quot; and $service must be the absolute pathname of the socket. In this case, $proto will be ignored.</p> <p>$proto must be a protocol name, currently &quot;tcp&quot;, &quot;udp&quot; or &quot;sctp&quot;. The default is currently &quot;tcp&quot;, but in the future, this function might try to use other protocols such as &quot;sctp&quot;, depending on the socket type and any SRV records it might find.</p> <p>$family must be either 0 (meaning any protocol is OK), 4 (use only IPv4) or 6 (use only IPv6). The default is influenced by $ENV{PERL_ANYEVENT_PROTOCOLS}.</p> <p>$type must be &quot;SOCK_STREAM&quot;, &quot;SOCK_DGRAM&quot; or &quot;SOCK_SEQPACKET&quot; (or &quot;undef&quot; in which case it gets automatically chosen to be &quot;SOCK_STREAM&quot; unless $proto is &quot;udp&quot;).</p> <p>The callback will receive zero or more array references that contain &quot;$family, $type, $proto&quot; for use in &quot;socket&quot; and a binary $sockaddr for use in &quot;connect&quot; (or &quot;bind&quot;).</p> <p>The application should try these in the order given.</p> <p>Example:</p>  <pre>   resolve_sockaddr &quot;google.com&quot;, &quot;http&quot;, 0, undef, undef, sub { ... };
    </pre> </dd> 
<dt>$guard = tcp_connect $host, $service, $connect_cb[, $prepare_cb]</dt> 
<dd>This is a convenience function that creates a TCP socket and makes a 100% non-blocking connect to the given $host (which can be a DNS/IDN hostname or a textual IP address, or the string &quot;unix/&quot; for UNIX domain sockets) and $service (which can be a numeric port number or a service name, or a &quot;servicename=portnumber&quot; string, or the pathname to a UNIX domain socket). <p>If both $host and $port are names, then this function will use SRV records to locate the real target(s).</p> <p>In either case, it will create a list of target hosts (e.g. for multihomed hosts or hosts with both IPv4 and IPv6 addresses) and try to connect to each in turn.</p> <p>After the connection is established, then the $connect_cb will be invoked with the socket file handle (in non-blocking mode) as first, and the peer host (as a textual IP address) and peer port as second and third arguments, respectively. The fourth argument is a code reference that you can call if, for some reason, you don't like this connection, which will cause &quot;tcp_connect&quot; to try the next one (or call your callback without any arguments if there are no more connections). In most cases, you can simply ignore this argument.</p>  <pre>   $cb-&gt;($filehandle, $host, $port, $retry)
    </pre> <p>If the connect is unsuccessful, then the $connect_cb will be invoked without any arguments and $! will be set appropriately (with &quot;ENXIO&quot; indicating a DNS resolution failure).</p> <p>The callback will <i>never</i> be invoked before &quot;tcp_connect&quot; returns, even if &quot;tcp_connect&quot; was able to connect immediately (e.g. on unix domain sockets).</p> <p>The file handle is perfect for being plugged into AnyEvent::Handle, but can be used as a normal perl file handle as well.</p> <p>Unless called in void context, &quot;tcp_connect&quot; returns a guard object that will automatically cancel the connection attempt when it gets destroyed - in which case the callback will not be invoked. Destroying it does not do anything to the socket after the connect was successful - you cannot &quot;uncall&quot; a callback that has been invoked already.</p> <p>Sometimes you need to &quot;prepare&quot; the socket before connecting, for example, to &quot;bind&quot; it to some port, or you want a specific connect timeout that is lower than your kernel's default timeout. In this case you can specify a second callback, $prepare_cb. It will be called with the file handle in not-yet-connected state as only argument and must return the connection timeout value (or 0, &quot;undef&quot; or the empty list to indicate the default timeout is to be used).</p> <p>Note to the poor Microsoft Windows users: Windows (of course) doesn't correctly signal connection errors, so unless your event library works around this, failed connections will simply hang. The only event libraries that handle this condition correctly are EV and Glib. Additionally, AnyEvent works around this bug with Event and in its pure-perl backend. All other libraries cannot correctly handle this condition. To lessen the impact of this windows bug, a default timeout of 30 seconds will be imposed on windows. Cygwin is not affected.</p> <p>Simple Example: connect to localhost on port 22.</p>  <pre>   tcp_connect localhost =&gt; 22, sub {
      my $fh = shift
         or die &quot;unable to connect: $!&quot;;
      # do something
   };
    </pre> <p>Complex Example: connect to www.google.com on port 80 and make a simple GET request without much error handling. Also limit the connection timeout to 15 seconds.</p>  <pre>   tcp_connect &quot;www.google.com&quot;, &quot;http&quot;,
      sub {
         my ($fh) = @_
            or die &quot;unable to connect: $!&quot;;
         my $handle; # avoid direct assignment so on_eof has it in scope.
         $handle = new AnyEvent::Handle
            fh     =&gt; $fh,
            on_error =&gt; sub {
               AE::log error =&gt; $_[2];
               $_[0]-&gt;destroy;
            },
            on_eof =&gt; sub {
               $handle-&gt;destroy; # destroy handle
               AE::log info =&gt; &quot;Done.&quot;;
            };
         $handle-&gt;push_write (&quot;GET / HTTP/1.0\015\012\015\012&quot;);
         $handle-&gt;push_read (line =&gt; &quot;\015\012\015\012&quot;, sub {
            my ($handle, $line) = @_;
            # print response header
            print &quot;HEADER\n$line\n\nBODY\n&quot;;
            $handle-&gt;on_read (sub {
               # print response body
               print $_[0]-&gt;rbuf;
               $_[0]-&gt;rbuf = &quot;&quot;;
            });
         });
      }, sub {
         my ($fh) = @_;
         # could call $fh-&gt;bind etc. here
         15
      };
    </pre> <p>Example: connect to a UNIX domain socket.</p>  <pre>   tcp_connect &quot;unix/&quot;, &quot;/tmp/.X11-unix/X0&quot;, sub {
      ...
   }
    </pre> </dd> 
<dt>$guard = tcp_server $host, $service, $accept_cb[, $prepare_cb]</dt> 
<dd>Create and bind a stream socket to the given host address and port, set the SO_REUSEADDR flag (if applicable) and call &quot;listen&quot;. Unlike the name implies, this function can also bind on UNIX domain sockets. <p>For internet sockets, $host must be an IPv4 or IPv6 address (or &quot;undef&quot;, in which case it binds either to 0 or to &quot;::&quot;, depending on whether IPv4 or IPv6 is the preferred protocol, and maybe to both in future versions, as applicable).</p> <p>To bind to the IPv4 wildcard address, use 0, to bind to the IPv6 wildcard address, use &quot;::&quot;.</p> <p>The port is specified by $service, which must be either a service name or a numeric port number (or 0 or &quot;undef&quot;, in which case an ephemeral port will be used).</p> <p>For UNIX domain sockets, $host must be &quot;unix/&quot; and $service must be the absolute pathname of the socket. This function will try to &quot;unlink&quot; the socket before it tries to bind to it, and will try to unlink it after it stops using it. See SECURITY CONSIDERATIONS, below.</p> <p>For each new connection that could be &quot;accept&quot;ed, call the &quot;$accept_cb-&gt;($fh, $host, $port)&quot; with the file handle (in non-blocking mode) as first, and the peer host and port as second and third arguments (see &quot;tcp_connect&quot; for details).</p> <p>Croaks on any errors it can detect before the listen.</p> <p>In non-void context, this function returns a guard object whose lifetime it tied to the TCP server: If the object gets destroyed, the server will be stopped and the listening socket will be cleaned up/unlinked (already accepted connections will not be affected).</p> <p>When called in void-context, AnyEvent will keep the listening socket alive internally. In this case, there is no guarantee that the listening socket will be cleaned up or unlinked.</p> <p>In all cases, when the function returns to the caller, the socket is bound and in listening state.</p> <p>If you need more control over the listening socket, you can provide a &quot;$prepare_cb-&gt;($fh, $host, $port)&quot;, which is called just before the &quot;listen ()&quot; call, with the listen file handle as first argument, and IP address and port number of the local socket endpoint as second and third arguments.</p> <p>It should return the length of the listen queue (or 0 for the default).</p> <p>Note to IPv6 users: RFC-compliant behaviour for IPv6 sockets listening on &quot;::&quot; is to bind to both IPv6 and IPv4 addresses by default on dual-stack hosts. Unfortunately, only GNU/Linux seems to implement this properly, so if you want both IPv4 and IPv6 listening sockets you should create the IPv6 socket first and then attempt to bind on the IPv4 socket, but ignore any &quot;EADDRINUSE&quot; errors.</p> <p>Example: bind on some TCP port on the local machine and tell each client to go away.</p>  <pre>   tcp_server undef, undef, sub {
      my ($fh, $host, $port) = @_;
      syswrite $fh, &quot;The internet is full, $host:$port. Go away!\015\012&quot;;
   }, sub {
      my ($fh, $thishost, $thisport) = @_;
      AE::log info =&gt; &quot;Bound to $thishost, port $thisport.&quot;;
   };
    </pre> <p>Example: bind a server on a unix domain socket.</p>  <pre>   tcp_server &quot;unix/&quot;, &quot;/tmp/mydir/mysocket&quot;, sub {
      my ($fh) = @_;
   };
    </pre> </dd> 
<dt>$guard = AnyEvent::Socket::tcp_bind $host, $service, $done_cb[, $prepare_cb]</dt> 
<dd>Same as &quot;tcp_server&quot;, except it doesn't call &quot;accept&quot; in a loop for you but simply passes the listen socket to the $done_cb. This is useful when you want to have a convenient set up for your listen socket, but want to do the &quot;accept&quot;'ing yourself, for example, in another process. <p>In case of an error, &quot;tcp_bind&quot; either croaks, or passes &quot;undef&quot; to the $done_cb.</p> <p>In non-void context, a guard will be returned. It will clean up/unlink the listening socket when destroyed. In void context, no automatic clean up might be performed.</p> </dd> 
<dt>tcp_nodelay $fh, $enable</dt> 
<dd>Enables (or disables) the &quot;TCP_NODELAY&quot; socket option (also known as Nagle's algorithm). Returns false on error, true otherwise.</dd> 
<dt>tcp_congestion $fh, $algorithm</dt> 
<dd>Sets the tcp congestion avoidance algorithm (via the &quot;TCP_CONGESTION&quot; socket option). The default is OS-specific, but is usually &quot;reno&quot;. Typical other available choices include &quot;cubic&quot;, &quot;lp&quot;, &quot;bic&quot;, &quot;highspeed&quot;, &quot;htcp&quot;, &quot;hybla&quot;, &quot;illinois&quot;, &quot;scalable&quot;, &quot;vegas&quot;, &quot;veno&quot;, &quot;westwood&quot; and &quot;yeah&quot;.</dd>
</dl> <h2>SECURITY CONSIDERATIONS</h2>
<p>This module is quite powerful, with with power comes the ability to abuse as well: If you accept &quot;hostnames&quot; and ports from untrusted sources, then note that this can be abused to delete files (host=&quot;unix/&quot;). This is not really a problem with this module, however, as blindly accepting any address and protocol and trying to bind a server or connect to it is harmful in general.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
</pre>
