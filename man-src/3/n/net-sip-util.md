---
title: "Net::SIP::Util(3)"
name: "net-sip-util"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-util/"
description: "Net::SIP::Util – utility functions used by all of Net::SIP"
---

<p>Net::SIP::Util – utility functions used by all of Net::SIP</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::SIP::Util qw( create_rtp_sockets );
  my ($port,@socks) = create_rtp_sockets( '192.168.0.10' ) or die;</code></pre><h2>DESCRIPTION</h2>
<p>This package implements various utility function used within various Net::SIP packages and partly usable for the user of Net::SIP too.</p>
<p>Each of this functions is exportable, but none is exported per default. All functions can be exported at once with the import flag &quot;:all&quot;.</p> <h2>SUBROUTINES</h2>
<dl> 
<dt>invoke_callback ( CALLBACK, @ARGS )</dt> 
<dd>Invokes callback CALLBACK with additional args @ARGS. CALLBACK can be:</dd>
</dl> <dl> 
<dt>A code reference</dt> 
<dd>In this case it will be called as $CALLBACK-&gt;(@ARGS) and return the return value of this call.</dd> 
<dt>A reference to a scalar</dt> 
<dd>In this case the scalar will be set to $ARGS[0] and the rest of @ARGS will be ignored. If no @ARGS are given the scalar will be set to TRUE. It will return with the value of the scalar.</dd> 
<dt>An object which has a method <b>run</b></dt> 
<dd>In this case it will call &quot;$CALLBACK-&gt;run(@ARGS)&quot; and return with the return value of this call.</dd> 
<dt>A reference to an array</dt> 
<dd>The first element of the array will be interpreted as code reference, while the rest as args, e.g. it will do:  <pre>  my ($coderef,@cb_args) = @$CALLBACK;
  return $coderef-&gt;( @cb_args, @ARGS );
    </pre> </dd> 
<dt>A regular expression</dt> 
<dd>In this case it will try to match all @ARGS against the regex. If anything matches it will return TRUE, else FALSE.</dd>
</dl> 
<dl> 
<dt>laddr4dst(DST) -&gt; SRC</dt> 
<dd>This will try to find out which local IP address <b>SRC</b> is used for connections to target <b>DST</b>. This will be done by creating a connected UDP socket to the target and using <b>getsockname</b> to get the local IP address of this socket.</dd> 
<dt>create_socket_to ( ADDR, [ PROTO ] )</dt> 
<dd>Creates socket with protocol PROTO (default 'udp'). It will use &quot;laddr4dst&quot; to find the appropriate local source IP address. <p>It will try to bind the socket to port 5060 (default SIP port). If this fails it will try port 5062..5100 and if it cannot bind to any of these ports it will just use any port which gets assigned by the OS.</p> <p>For multihomed hosts where several addresses are bound to the same interface it will just use one of these addresses. If you need more control about the address the socket is bound to (and which will be used as the local IP in outgoing packets) you need to create the socket yourself.</p> <p>In scalar context it just returns the newly created socket. In array context it will return the socket and the &quot;ip:port&quot; the created socket is bound to. If the creation of the socket fails it will return &quot;()&quot; and set $!.</p> <p>Example:</p>  <pre>  my ($sock,$ip_port) = create_socket_to ( '192.168.0.1' )
        or die $!;
    </pre> </dd> 
<dt>create_rtp_sockets ( LADDR, [ RANGE, MINPORT, MAXPORT, TRIES ] )</dt> 
<dd>This tries to allocate sockets for RTP. RTP consists usually of a data socket on an even port number and a control socket (RTCP) and the following port. It will try to create these sockets. MINPORT is the minimal port number to use (default 2000), MAXPORT the highest port (default MINPORT+10000), TRIES is the number of attempts it makes to create such socket pairs and defaults to 1000. <p>RANGE is the number of consecutive ports it needs to allocate and defaults to 2 (e.g. data and control socket).</p> <p>Allocation will be done by choosing a random even number between MINPORT and MAXPORT and then trying to allocate all the sockets on this and the following port numbers.</p> <p>If the allocation fails after TRIES attempts were made it will return &quot;()&quot;, otherwise it will return an array with at first the starting port number followed by all the allocated sockets.</p> <p>Example:</p>  <pre>  my ($port,$rtp_sock,$rtcp_sock) = create_rtp_sockets( '192.168.0.10' )
        or die &quot;allocation failed&quot;;
    </pre> </dd> 
<dt>sip_hdrval2parts ( KEY, VALUE )</dt> 
<dd>Interprets VALUE as a value for the SIP header field KEY and splits it into the parts (prefix, parameter). Because for most keys the delimiter is &quot;;&quot;, but for some keys &quot;,&quot; the field name KEY need to be known. <p>KEY needs to be normalized already (lower case, no abbreviation).</p> <p>Returns array with initial data (up to first delimiter) and the parameters as hash.</p> <p>Example for key 'to':</p>  <pre>  '&quot;Silver; John&quot; &lt;silver@example.com&gt;; tag=...; protocol=TCP'
  -&gt; ( '&quot;Silver; John&quot; &lt;silver@example.com&gt;', { tag =&gt; ..., protocol =&gt; 'TCP' } )
    </pre> <p>Example for key 'www-authenticate':</p>  <pre>  'Digest method=&quot;md5&quot;, qop=&quot;auth&quot;'
  -&gt; ( 'Digest', { method =&gt; 'md5', qop =&gt; 'auth' } )
    </pre> </dd> 
<dt>sip_parts2hdrval ( KEY, PREFIX, \%PARAMETER )</dt> 
<dd>Inverse function to <b>sip_hdrval2parts</b>, e.g constructs header value for KEY from PREFIX and %PARAMETER and returns value.</dd> 
<dt>sip_uri2parts(URI) -&gt; (DOMAIN, USER, PROTO, PARAM, DATA) | DOMAIN</dt> 
<dd>Returns parts from URI. If called in scalar context it returns only the domain part. In array context it returns an array with the following values:</dd>
</dl> <dl> 
<dt>DOMAIN</dt> 
<dd>The lower cased domain part as given in the URI, i.e. &quot;host&quot;, &quot;host:port&quot;, &quot;[ipv6]:port&quot; etc.</dd> 
<dt>USER</dt> 
<dd>The optional user part of the SIP address.</dd> 
<dt>PROTO</dt> 
<dd>The protocol, e.g. &quot;sip&quot; or &quot;sips&quot;. If not explicitly given it will default to &quot;sip&quot;.</dd> 
<dt>PARAM</dt> 
<dd>A hash reference to any parameters following &quot;data&quot; as returned by <b>sip_hdrval2parts</b>.</dd> 
<dt>DATA</dt> 
<dd>The original full part before any parameter, i.e. the part containing the domain, optional user and optional proto.</dd>
</dl> 
<dl> 
<dt>sip_parts2uri(DOMAIN, USER, PROTO, PARAM) -&gt; URI</dt> 
<dd>Returns URI from parts, i.e. the reverse to <b>sip_uri2parts</b>. For the meaning of the parameters see there.</dd> 
<dt>sip_uri2sockinfo(URI; OPAQUE) -&gt; (PROTO, HOST, PORT, FAMILY)</dt> 
<dd>This extracts information from <b>URI</b> which are needed for creating the socket: <b>HOST</b> is the IP address or host name, <b>PORT</b> the port (undef if not given) and <b>FAMILY</b> the family, i.e. AF_INET, AF_INET6 or undef if <b>HOST</b> is not an IP address. <b>PROTO</b> will be set based on the SIP protocol and parameters, i.e. &quot;tls&quot; for &quot;sips&quot; URI, &quot;tcp&quot; or &quot;udp&quot; for &quot;sip&quot; URI with explicit &quot;transport&quot; parameter and &quot;undef&quot; otherwise. <p>If <b>OPAQUE</b> the host name is not required to be a valid name. See <b>OPAQUE</b> in &quot;ip_string2parts&quot; for more information.</p> </dd> 
<dt>sip_sockinfo2uri(PROTO, HOST, PORT, FAMILY) -&gt; URI</dt> 
<dd>This is the reverse to <b>sip_uri2sockinfo</b>. See there for the meaning of the parameters. <p>If the first argument is a hash ref it will expected to provided the arguments in the keys &quot;proto&quot;, &quot;host&quot;, &quot;port&quot; and &quot;family&quot;.</p> </dd> 
<dt>sip_uri_eq ( URI1, URI2 )</dt> 
<dd>Returns true if both URIs point to the same SIP address. This compares user part case sensitive, domain part case insensitive (does no DNS resolution) protocol and ports in domain (assumes default ports for protocol if no port is given).</dd> 
<dt>ip_string2parts(STR;OPAQUE) -&gt; (HOST, PORT, FAMILY) | \%HASH</dt> 
<dd>This will parse the given string STR and split it into the parts as follows:  <pre>  IPv4, [IPv4]               -&gt; (IPv4, undef, AF_INET)
  IPv4:port, [IPv4]:port     -&gt; (IPv4, port,  AF_INET)
  IPv6, [IPv6]               -&gt; (IPv6, undef, AF_INET6)
  [IPv6]:port                -&gt; (IPv6, port,  AF_INET6)
  host, [host]               -&gt; (host, undef, undef)
  host:port, [host]:port     -&gt; (host, port,  undef)
    </pre> <p>The IP address and host will be returned in a canonicalized way.</p> <p>If this function is used to parse strings where the host part is not a real hostname but some identifier with more allowed characters than a hostname then OPAQUE should be set and in this way no strict checking and no canonicalization is done.</p> <p>If the function is called with a scalar context it will return the result as a hash ref with the keys &quot;host&quot;, &quot;addr&quot;, &quot;port&quot;, &quot;family&quot; where &quot;addr&quot; is only set if it is IP address.</p> </dd> 
<dt>ip_parts2string(HOST, [ PORT, FAMILY, IPv6_BRCKT]) -&gt; STR</dt> 
<dd>This is the reverse to ip_string2parts. If family is not given it will be determined by checking if ip_or_host contains ':' (i.e IPv6 address):  <pre>  (ip_or_host)              -&gt; ip_or_host
  (ipv4_or_host,port)       -&gt; ipv4_or_host:port
  (ipv6,port)               -&gt; [ipv6]:port
  (ipv6,undef,*,true)       -&gt; [ipv6]
    </pre> <p>If the first argument is a hash ref it will be treated as a hash ref as returned by <b>ip_string2parts</b>. In this case also &quot;use_host&quot; can be given which prefers &quot;host&quot; to &quot;addr&quot; for stringification. Also, &quot;default_port&quot; can be used to give a port number which will be treated as default and omitted from string.</p> </dd> 
<dt>ip_sockaddr2parts(SOCKADDR, [FAMILY]) -&gt; (IP, PORT, FAMILY)</dt> 
<dd>This will return the IP, PORT and FAMILY from a sockaddr_in or sockaddr_in6. If FAMILY is not given it will be determined based on the size of SOCKADDR. <p>If the function is called with a scalar context it will return the result as a hash ref as described for <b>ip_string2parts</b>.</p> </dd> 
<dt>ip_parts2sockaddr(IP, PORT, [FAMILY]) -&gt; SOCKADDR</dt> 
<dd>This will create a sockaddr_in or sockaddr_in6 from IP and PORT. FAMILY will be determined by checking the IP if not given. <p>If the first argument is a hash ref it will be treated as a hash ref as returned by <b>ip_sockaddr2parts</b>.</p> </dd> 
<dt>ip_sockaddr2string(SOCKADDR, [FAMILY]) -&gt; STR</dt> 
<dd>This will return the STR from a sockaddr_in or sockaddr_in6, i.e. like combining &quot;ip_sockaddr2parts&quot; with &quot;ip_parts2string&quot;. If FAMILY is not given it will be determined based on the size of SOCKADDR.</dd> 
<dt>ip_ptr(IP, [FAMILY]) -&gt; PTR_NAME</dt> 
<dd>This will create the hostname used in reverse lookup of an IP address, i.e. &quot;*.in-addr.arpa&quot; or &quot;*.ip6.arpa&quot;. If FAMILY is not given it will be determined based on the syntax of IP.</dd> 
<dt>ip_canonical(IP, [FAMILY]) -&gt; IP</dt> 
<dd>This will convert the given IP address into a canonical form suitable for comparison.</dd> 
<dt>hostname2ip(host, [FAMILY]) -&gt; @IP</dt> 
<dd>This will lookup the given name using getaddrinfo and return the IP addresses. If FAMILY is given only addresses matching the family will be returned.</dd> 
<dt>ip_is_v4(IP) -&gt; true|false</dt> 
<dd>This checks if the given IP address is a valid IPv4 address.</dd> 
<dt>ip_is_v6(IP) -&gt; true|false</dt> 
<dd>This checks if the given IP address is a valid IPv6 address.</dd> 
<dt>ip_is_v46(IP) -&gt; AF_INET|AF_INET6|undef</dt> 
<dd>This checks if the given IP address is a valid IPv4 or IPv6 address and returns the address family if this is an IP address.</dd> 
<dt>CAN_IPV6([bool]) -&gt; ipv6_available</dt> 
<dd>This checks if IPv6 is supported by Perl. Use can also be explicitly disabled this way by calling CAN_IPV6(0).</dd>
</dl>
