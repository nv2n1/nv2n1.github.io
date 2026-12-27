---
title: "Net::Ping(3)"
name: "net-ping"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ping/"
description: "Net::Ping – check a remote host for reachability"
---

<p>Net::Ping – check a remote host for reachability</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Ping;
    my $p = Net::Ping-&gt;new();
    print "$host is alive.\n" if $p-&gt;ping($host);
    $p-&gt;close();
    my $p = Net::Ping-&gt;new("icmp");
    $p-&gt;bind($my_addr); # Specify source interface of pings
    foreach my $host (@host_array)
    {
        print "$host is ";
        print "NOT " unless $p-&gt;ping($host, 2);
        print "reachable.\n";
        sleep(1);
    }
    $p-&gt;close();
    my $p = Net::Ping-&gt;new("icmpv6");
    my $ip = "[fd00:dead:beef::4e]";
    print "$ip is alive.\n" if $p-&gt;ping($ip);
    my $p = Net::Ping-&gt;new("tcp", 2);
    # Try connecting to the www port instead of the echo port
    $p-&gt;port_number(scalar(getservbyname("http", "tcp")));
    while ($stop_time &gt; time())
    {
        print "$host not reachable ", scalar(localtime()), "\n"
            unless $p-&gt;ping($host);
        sleep(300);
    }
    undef($p);
    # Like tcp protocol, but with many hosts
    my $p = Net::Ping-&gt;new("syn");
    $p-&gt;port_number(getservbyname("http", "tcp"));
    foreach my $host (@host_array) {
      $p-&gt;ping($host);
    }
    while (my ($host, $rtt, $ip) = $p-&gt;ack) {
      print "HOST: $host [$ip] ACKed in $rtt seconds.\n";
    }
    # High precision syntax (requires Time::HiRes)
    my $p = Net::Ping-&gt;new();
    $p-&gt;hires();
    my ($ret, $duration, $ip) = $p-&gt;ping($host, 5.5);
    printf("$host [ip: $ip] is alive (packet return time: %.2f ms)\n",
            1000 * $duration)
      if $ret;
    $p-&gt;close();
    # For backward compatibility
    print "$host is alive.\n" if pingecho($host);</code></pre><h2>DESCRIPTION</h2>
<p>This module contains methods to test the reachability of remote hosts on a network. A ping object is first created with optional parameters, a variable number of hosts may be pinged multiple times and then the connection is closed.</p>
<p>You may choose one of six different protocols to use for the ping. The &quot;tcp&quot; protocol is the default. Note that a live remote host may still fail to be pingable by one or more of these protocols. For example, www.microsoft.com is generally alive but not &quot;icmp&quot; pingable.</p>
<p>With the &quot;tcp&quot; protocol the <b>ping()</b> method attempts to establish a connection to the remote host's echo port. If the connection is successfully established, the remote host is considered reachable. No data is actually echoed. This protocol does not require any special privileges but has higher overhead than the &quot;udp&quot; and &quot;icmp&quot; protocols.</p>
<p>Specifying the &quot;udp&quot; protocol causes the <b>ping()</b> method to send a udp packet to the remote host's echo port. If the echoed packet is received from the remote host and the received packet contains the same data as the packet that was sent, the remote host is considered reachable. This protocol does not require any special privileges. It should be borne in mind that, for a udp ping, a host will be reported as unreachable if it is not running the appropriate echo service. For Unix-like systems see <b>inetd</b>(8) for more information.</p>
<p>If the &quot;icmp&quot; protocol is specified, the <b>ping()</b> method sends an icmp echo message to the remote host, which is what the UNIX ping program does. If the echoed message is received from the remote host and the echoed information is correct, the remote host is considered reachable. Specifying the &quot;icmp&quot; protocol requires that the program be run as root or that the program be setuid to root.</p>
<p>If the &quot;external&quot; protocol is specified, the <b>ping()</b> method attempts to use the &quot;Net::Ping::External&quot; module to ping the remote host. &quot;Net::Ping::External&quot; interfaces with your system's default &quot;ping&quot; utility to perform the ping, and generally produces relatively accurate results. If &quot;Net::Ping::External&quot; if not installed on your system, specifying the &quot;external&quot; protocol will result in an error.</p>
<p>If the &quot;syn&quot; protocol is specified, the &quot;ping&quot; method will only send a TCP SYN packet to the remote host then immediately return. If the syn packet was sent successfully, it will return a true value, otherwise it will return false. NOTE: Unlike the other protocols, the return value does NOT determine if the remote host is alive or not since the full TCP three-way handshake may not have completed yet. The remote host is only considered reachable if it receives a TCP ACK within the timeout specified. To begin waiting for the ACK packets, use the &quot;ack&quot; method as explained below. Use the &quot;syn&quot; protocol instead the &quot;tcp&quot; protocol to determine reachability of multiple destinations simultaneously by sending parallel TCP SYN packets. It will not block while testing each remote host. This protocol does not require any special privileges.</p> <h3>Functions</h3>
<dl> 
<dt>Net::Ping-&gt;new([proto, timeout, bytes, device, tos, ttl, family, host, port, bind, gateway, retrans, pingstring, source_verify econnrefused dontfrag IPV6_USE_MIN_MTU IPV6_RECVPATHMTU])</dt> 
<dd>Create a new ping object. All of the parameters are optional and can be passed as hash ref. All options besides the first 7 must be passed as hash ref. <p>&quot;proto&quot; specifies the protocol to use when doing a ping. The current choices are &quot;tcp&quot;, &quot;udp&quot;, &quot;icmp&quot;, &quot;icmpv6&quot;, &quot;stream&quot;, &quot;syn&quot;, or &quot;external&quot;. The default is &quot;tcp&quot;.</p> <p>If a &quot;timeout&quot; in seconds is provided, it is used when a timeout is not given to the <b>ping()</b> method (below). The timeout must be greater than 0 and the default, if not specified, is 5 seconds.</p> <p>If the number of data bytes (&quot;bytes&quot;) is given, that many data bytes are included in the ping packet sent to the remote host. The number of data bytes is ignored if the protocol is &quot;tcp&quot;. The minimum (and default) number of data bytes is 1 if the protocol is &quot;udp&quot; and 0 otherwise. The maximum number of data bytes that can be specified is 65535, but staying below the MTU (1472 bytes for ICMP) is recommended. Many small devices cannot deal with fragmented ICMP packets.</p> <p>If &quot;device&quot; is given, this device is used to bind the source endpoint before sending the ping packet. I believe this only works with superuser privileges and with udp and icmp protocols at this time.</p> <p>If &lt;tos&gt; is given, this ToS is configured into the socket.</p> <p>For icmp, &quot;ttl&quot; can be specified to set the TTL of the outgoing packet.</p> <p>Valid &quot;family&quot; values for IPv4:</p>  <pre>   4, v4, ip4, ipv4, AF_INET (constant)
    </pre> <p>Valid &quot;family&quot; values for IPv6:</p>  <pre>   6, v6, ip6, ipv6, AF_INET6 (constant)
    </pre> <p>The &quot;host&quot; argument implicitly specifies the family if the family argument is not given.</p> <p>The &quot;port&quot; argument is only valid for a udp, tcp or stream ping, and will not do what you think it does. ping returns true when we get a &quot;Connection refused&quot;! The default is the echo port.</p> <p>The &quot;bind&quot; argument specifies the local_addr to bind to. By specifying a bind argument you don't need the bind method.</p> <p>The &quot;gateway&quot; argument is only valid for IPv6, and requires a IPv6 address.</p> <p>The &quot;retrans&quot; argument the exponential backoff rate, default 1.2. It matches the $def_factor global.</p> <p>The &quot;dontfrag&quot; argument sets the IP_DONTFRAG bit, but note that IP_DONTFRAG is not yet defined by Socket, and not available on many systems. Then it is ignored. On linux it also sets IP_MTU_DISCOVER to IP_PMTUDISC_DO but need we don't chunk oversized packets. You need to set $data_size manually.</p> </dd> 
<dt>$p-&gt;ping($host [, $timeout [, $family]]);</dt> 
<dd>Ping the remote host and wait for a response. $host can be either the hostname or the IP number of the remote host. The optional timeout must be greater than 0 seconds and defaults to whatever was specified when the ping object was created. Returns a success flag. If the hostname cannot be found or there is a problem with the IP number, the success flag returned will be undef. Otherwise, the success flag will be 1 if the host is reachable and 0 if it is not. For most practical purposes, undef and 0 and can be treated as the same case. In array context, the elapsed time as well as the string form of the ip the host resolved to are also returned. The elapsed time value will be a float, as returned by the <b>Time::HiRes::time()</b> function, if <b>hires()</b> has been previously called, otherwise it is returned as an integer.</dd> 
<dt>$p-&gt;source_verify( { 0 | 1 } );</dt> 
<dd>Allows source endpoint verification to be enabled or disabled. This is useful for those remote destinations with multiples interfaces where the response may not originate from the same endpoint that the original destination endpoint was sent to. This only affects udp and icmp protocol pings. <p>This is enabled by default.</p> </dd> 
<dt>$p-&gt;service_check( { 0 | 1 } );</dt> 
<dd>Set whether or not the connect behavior should enforce remote service availability as well as reachability. Normally, if the remote server reported ECONNREFUSED, it must have been reachable because of the status packet that it reported. With this option enabled, the full three-way tcp handshake must have been established successfully before it will claim it is reachable. NOTE: It still does nothing more than connect and disconnect. It does not speak any protocol (i.e., HTTP or FTP) to ensure the remote server is sane in any way. The remote server CPU could be grinding to a halt and unresponsive to any clients connecting, but if the kernel throws the ACK packet, it is considered alive anyway. To really determine if the server is responding well would be application specific and is beyond the scope of Net::Ping. For udp protocol, enabling this option demands that the remote server replies with the same udp data that it was sent as defined by the udp echo service. <p>This affects the &quot;udp&quot;, &quot;tcp&quot;, and &quot;syn&quot; protocols.</p> <p>This is disabled by default.</p> </dd> 
<dt>$p-&gt;tcp_service_check( { 0 | 1 } );</dt> 
<dd>Deprecated method, but does the same as <b>service_check()</b> method.</dd> 
<dt>$p-&gt;hires( { 0 | 1 } );</dt> 
<dd>With 1 causes this module to use Time::HiRes module, allowing milliseconds to be returned by subsequent calls to <b>ping()</b>.</dd> 
<dt>$p-&gt;time</dt> 
<dd>The current time, hires or not.</dd> 
<dt>$p-&gt;socket_blocking_mode( $fh, $mode );</dt> 
<dd>Sets or clears the O_NONBLOCK flag on a file handle.</dd> 
<dt>$p-&gt;IPV6_USE_MIN_MTU</dt> 
<dd>With argument sets the option. Without returns the option value.</dd> 
<dt>$p-&gt;IPV6_RECVPATHMTU</dt> 
<dd>Notify an according IPv6 MTU. <p>With argument sets the option. Without returns the option value.</p> </dd> 
<dt>$p-&gt;IPV6_HOPLIMIT</dt> 
<dd>With argument sets the option. Without returns the option value.</dd> 
<dt>$p-&gt;IPV6_REACHCONF <i>NYI</i></dt> 
<dd>Sets ipv6 reachability IPV6_REACHCONF was removed in RFC3542. ping6 -R supports it. IPV6_REACHCONF requires root/admin permissions. <p>With argument sets the option. Without returns the option value.</p> <p>Not yet implemented.</p> </dd> 
<dt>$p-&gt;bind($local_addr);</dt> 
<dd>Sets the source address from which pings will be sent. This must be the address of one of the interfaces on the local host. $local_addr may be specified as a hostname or as a text IP address such as &quot;192.168.1.1&quot;. <p>If the protocol is set to &quot;tcp&quot;, this method may be called any number of times, and each call to the <b>ping()</b> method (below) will use the most recent $local_addr. If the protocol is &quot;icmp&quot; or &quot;udp&quot;, then <b>bind()</b> must be called at most once per object, and (if it is called at all) must be called before the first call to <b>ping()</b> for that object.</p> <p>The <b>bind()</b> call can be omitted when specifying the &quot;bind&quot; option to <b>new()</b>.</p> </dd> 
<dt>$p-&gt;message_type([$ping_type]);</dt> 
<dd>When you are using the &quot;icmp&quot; protocol, this call permit to change the message type to 'echo' or 'timestamp' (only for IPv4, see RFC 792). <p>Without argument, it returns the currently used icmp protocol message type. By default, it returns 'echo'.</p> </dd> 
<dt>$p-&gt;open($host);</dt> 
<dd>When you are using the &quot;stream&quot; protocol, this call pre-opens the tcp socket. It's only necessary to do this if you want to provide a different timeout when creating the connection, or remove the overhead of establishing the connection from the first ping. If you don't call open(), the connection is automatically opened the first time ping() is called. This call simply does nothing if you are using any protocol other than stream. <p>The $host argument can be omitted when specifying the &quot;host&quot; option to <b>new()</b>.</p> </dd> 
<dt>$p-&gt;ack( [ $host ] );</dt> 
<dd>When using the &quot;syn&quot; protocol, use this method to determine the reachability of the remote host. This method is meant to be called up to as many times as <b>ping()</b> was called. Each call returns the host (as passed to <b>ping()</b>) that came back with the TCP ACK. The order in which the hosts are returned may not necessarily be the same order in which they were SYN queued using the <b>ping()</b> method. If the timeout is reached before the TCP ACK is received, or if the remote host is not listening on the port attempted, then the TCP connection will not be established and <b>ack()</b> will return undef. In list context, the host, the ack time, the dotted ip string, and the port number will be returned instead of just the host. If the optional $host argument is specified, the return value will be pertaining to that host only. This call simply does nothing if you are using any protocol other than &quot;syn&quot;. <p>When &quot;new&quot; had a host option, this host will be used. Without $host argument, all hosts are scanned.</p> </dd> 
<dt>$p-&gt;nack( $failed_ack_host );</dt> 
<dd>The reason that &quot;host $failed_ack_host&quot; did not receive a valid ACK. Useful to find out why when ack($fail_ack_host) returns a false value.</dd> 
<dt>$p-&gt;ack_unfork($host)</dt> 
<dd>The variant called by &quot;ack&quot; with the &quot;syn&quot; protocol and $syn_forking enabled.</dd> 
<dt>$p-&gt;ping_icmp([$host, $timeout, $family])</dt> 
<dd>The &quot;ping&quot; method used with the icmp protocol.</dd> 
<dt>$p-&gt;ping_icmpv6([$host, $timeout, $family])</dt> 
<dd>The &quot;ping&quot; method used with the icmpv6 protocol.</dd> 
<dt>$p-&gt;ping_stream([$host, $timeout, $family])</dt> 
<dd>The &quot;ping&quot; method used with the stream protocol. <p>Perform a stream ping. If the tcp connection isn't already open, it opens it. It then sends some data and waits for a reply. It leaves the stream open on exit.</p> </dd> 
<dt>$p-&gt;ping_syn([$host, $ip, $start_time, $stop_time])</dt> 
<dd>The &quot;ping&quot; method used with the syn protocol. Sends a TCP SYN packet to host specified.</dd> 
<dt>$p-&gt;ping_syn_fork([$host, $timeout, $family])</dt> 
<dd>The &quot;ping&quot; method used with the forking syn protocol.</dd> 
<dt>$p-&gt;ping_tcp([$host, $timeout, $family])</dt> 
<dd>The &quot;ping&quot; method used with the tcp protocol.</dd> 
<dt>$p-&gt;ping_udp([$host, $timeout, $family])</dt> 
<dd>The &quot;ping&quot; method used with the udp protocol. <p>Perform a udp echo ping. Construct a message of at least the one-byte sequence number and any additional data bytes. Send the message out and wait for a message to come back. If we get a message, make sure all of its parts match. If they do, we are done. Otherwise go back and wait for the message until we run out of time. Return the result of our efforts.</p> </dd> 
<dt>$p-&gt;ping_external([$host, $timeout, $family])</dt> 
<dd>The &quot;ping&quot; method used with the external protocol. Uses Net::Ping::External to do an external ping.</dd> 
<dt>$p-&gt;tcp_connect([$ip, $timeout])</dt> 
<dd>Initiates a TCP connection, for a tcp ping.</dd> 
<dt>$p-&gt;tcp_echo([$ip, $timeout, $pingstring])</dt> 
<dd>Performs a TCP echo. It writes the given string to the socket and then reads it back. It returns 1 on success, 0 on failure.</dd> 
<dt>$p-&gt;<b>close()</b>;</dt> 
<dd>Close the network connection for this ping object. The network connection is also closed by &quot;undef $p&quot;. The network connection is automatically closed if the ping object goes out of scope (e.g. $p is local to a subroutine and you leave the subroutine).</dd> 
<dt>$p-&gt;port_number([$port_number])</dt> 
<dd>When called with a port number, the port number used to ping is set to $port_number rather than using the echo port. It also has the effect of calling &quot;$p-&gt;service_check(1)&quot; causing a ping to return a successful response only if that specific port is accessible. This function returns the value of the port that &quot;ping&quot; will connect to.</dd> 
<dt>$p-&gt;mselect</dt> 
<dd>A select() wrapper that compensates for platform peculiarities.</dd> 
<dt>$p-&gt;ntop</dt> 
<dd>Platform abstraction over inet_ntop()</dd> 
<dt>$p-&gt;checksum($msg)</dt> 
<dd>Do a checksum on the message. Basically sum all of the short words and fold the high order bits into the low order bits.</dd> 
<dt>$p-&gt;icmp_result</dt> 
<dd>Returns a list of addr, type, subcode.</dd> 
<dt>pingecho($host [, $timeout]);</dt> 
<dd>To provide backward compatibility with the previous version of Net::Ping, a pingecho() subroutine is available with the same functionality as before. pingecho() uses the tcp protocol. The return values and parameters are the same as described for the &quot;ping&quot; method. This subroutine is obsolete and may be removed in a future version of Net::Ping.</dd> 
<dt>wakeonlan($mac, [$host, [$port]])</dt> 
<dd>Emit the popular wake-on-lan magic udp packet to wake up a local device. See also Net::Wake, but this has the mac address as 1st arg. $host should be the local gateway. Without it will broadcast. <p>Default host: '255.255.255.255' Default port: 9</p>  <pre>  perl -MNet::Ping=wakeonlan -e'wakeonlan &quot;e0:69:95:35:68:d2&quot;'
    </pre> </dd>
</dl> <h2>NOTES</h2>
<p>There will be less network overhead (and some efficiency in your program) if you specify either the udp or the icmp protocol. The tcp protocol will generate 2.5 times or more traffic for each ping than either udp or icmp. If many hosts are pinged frequently, you may wish to implement a small wait (e.g. 25ms or more) between each ping to avoid flooding your network with packets.</p>
<p>The icmp and icmpv6 protocols requires that the program be run as root or that it be setuid to root. The other protocols do not require special privileges, but not all network devices implement tcp or udp echo.</p>
<p>Local hosts should normally respond to pings within milliseconds. However, on a very congested network it may take up to 3 seconds or longer to receive an echo packet from the remote host. If the timeout is set too low under these conditions, it will appear that the remote host is not reachable (which is almost the truth).</p>
<p>Reachability doesn't necessarily mean that the remote host is actually functioning beyond its ability to echo packets. tcp is slightly better at indicating the health of a system than icmp because it uses more of the networking stack to respond.</p>
<p>Because of a lack of anything better, this module uses its own routines to pack and unpack ICMP packets. It would be better for a separate module to be written which understands all of the different kinds of ICMP packets.</p> <h2>INSTALL</h2>
<p>The latest source tree is available via git:</p>

<pre>  git clone https://github.com/rurban/Net-Ping.git
  cd Net-Ping
</pre>
<p>The tarball can be created as follows:</p>

<pre>  perl Makefile.PL ; make ; make dist
</pre>
<p>The latest Net::Ping releases are included in cperl and perl5.</p> <h2>BUGS</h2>
<p>For a list of known issues, visit:</p>
<p>&lt;https://rt.cpan.org/NoAuth/Bugs.html?Dist=Net-Ping&gt; and &lt;https://github.com/rurban/Net-Ping/issues&gt;</p>
<p>To report a new bug, visit:</p>
<p>&lt;https://github.com/rurban/Net-Ping/issues&gt;</p> <h2>AUTHORS</h2>
<pre>  Current maintainers:
    perl11 (for cperl, with IPv6 support and more)
    p5p    (for perl5)
  Previous maintainers:
    bbb@cpan.org (Rob Brown)
    Steve Peters
  External protocol:
    colinm@cpan.org (Colin McMillen)
  Stream protocol:
    bronson@trestle.com (Scott Bronson)
  Wake-on-lan:
    1999-2003 Clinton Wong
  Original pingecho():
    karrer@bernina.ethz.ch (Andreas Karrer)
    pmarquess@bfsec.bt.co.uk (Paul Marquess)
  Original Net::Ping author:
    mose@ns.ccsn.edu (Russell Mosemann)
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2017-2020, Reini Urban. All rights reserved.</p>
<p>Copyright (c) 2016, cPanel Inc. All rights reserved.</p>
<p>Copyright (c) 2012, Steve Peters. All rights reserved.</p>
<p>Copyright (c) 2002-2003, Rob Brown. All rights reserved.</p>
<p>Copyright (c) 2001, Colin McMillen. All rights reserved.</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
