---
title: "IO::Socket(3)"
name: "io-socket"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-socket/"
description: "IO::Socket – Object interface to socket communications"
---

<p>IO::Socket – Object interface to socket communications</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use IO::Socket qw(AF_INET AF_UNIX);
    # create a new AF_INET socket
    my $sock = IO::Socket-&gt;new(Domain =&gt; AF_INET);
    # which is the same as
    $sock = IO::Socket::INET-&gt;new();
    # create a new AF_UNIX socket
    $sock = IO::Socket-&gt;new(Domain =&gt; AF_UNIX);
    # which is the same as
    $sock = IO::Socket::UNIX-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::Socket&quot; provides an object-oriented, IO::Handle-based interface to creating and using sockets via Socket, which provides a near one-to-one interface to the C socket library.</p>
<p>&quot;IO::Socket&quot; is a base class that really only defines methods for those operations which are common to all types of sockets. Operations which are specific to a particular socket domain have methods defined in subclasses of &quot;IO::Socket&quot;. See IO::Socket::INET, IO::Socket::UNIX, and IO::Socket::IP for examples of such a subclass.</p>
<p>&quot;IO::Socket&quot; will export all functions (and constants) defined by Socket.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>Given that &quot;IO::Socket&quot; doesn't have attributes in the traditional sense, the following arguments, rather than attributes, can be passed into the constructor.</p>
<p>Constructor arguments should be passed in &quot;Key =&gt; 'Value'&quot; pairs.</p>
<p>The only required argument is &quot;Domain&quot; in IO::Socket.</p> <h3>Blocking</h3>
<pre>    my $sock = IO::Socket-&gt;new(..., Blocking =&gt; 1);
    $sock = IO::Socket-&gt;new(..., Blocking =&gt; 0);
</pre>
<p>If defined but false, the socket will be set to non-blocking mode. If not specified it defaults to 1 (blocking mode).</p> <h3>Domain</h3>
<pre>    my $sock = IO::Socket-&gt;new(Domain =&gt; IO::Socket::AF_INET);
    $sock = IO::Socket-&gt;new(Domain =&gt; IO::Socket::AF_UNIX);
</pre>
<p>The socket domain will define which subclass of &quot;IO::Socket&quot; to use. The two options available along with this distribution are &quot;AF_INET&quot; and &quot;AF_UNIX&quot;.</p>
<p>&quot;AF_INET&quot; is for the internet address family of sockets and is handled via IO::Socket::INET. &quot;AF_INET&quot; sockets are bound to an internet address and port.</p>
<p>&quot;AF_UNIX&quot; is for the unix domain socket and is handled via IO::Socket::UNIX. &quot;AF_UNIX&quot; sockets are bound to the file system as their address name space.</p>
<p>This argument is <b>required</b>. All other arguments are optional.</p> <h3>Listen</h3>
<pre>    my $sock = IO::Socket-&gt;new(..., Listen =&gt; 5);
</pre>
<p>Listen should be an integer value or left unset.</p>
<p>If provided, this argument will place the socket into listening mode. New connections can then be accepted using the &quot;accept&quot; in IO::Socket method. The value given is used as the <a href="/docs/linux/man/2-listen/">listen</a>(2) queue size.</p>
<p>If the &quot;Listen&quot; argument is given, but false, the queue size will be set to 5.</p> <h3>Timeout</h3>
<pre>    my $sock = IO::Socket-&gt;new(..., Timeout =&gt; 5);
</pre>
<p>The timeout value, in seconds, for this socket connection. How exactly this value is utilized is defined in the socket domain subclasses that make use of the value.</p> <h3>Type</h3>
<pre>    my $sock = IO::Socket-&gt;new(..., Type =&gt; IO::Socket::SOCK_STREAM);
</pre>
<p>The socket type that will be used. These are usually &quot;SOCK_STREAM&quot;, &quot;SOCK_DGRAM&quot;, or &quot;SOCK_RAW&quot;. If this argument is left undefined an attempt will be made to infer the type from the service name.</p>
<p>For example, you'll usually use &quot;SOCK_STREAM&quot; with a &quot;tcp&quot; connection and &quot;SOCK_DGRAM&quot; with a &quot;udp&quot; connection.</p> <h2>CONSTRUCTORS</h2>
<p>&quot;IO::Socket&quot; extends the IO::Handle constructor.</p> <h3>new</h3>
<pre>    my $sock = IO::Socket-&gt;new();
    # get a new IO::Socket::INET instance
    $sock = IO::Socket-&gt;new(Domain =&gt; IO::Socket::AF_INET);
    # get a new IO::Socket::UNIX instance
    $sock = IO::Socket-&gt;new(Domain =&gt; IO::Socket::AF_UNIX);
    # Domain is the only required argument
    $sock = IO::Socket-&gt;new(
        Domain =&gt; IO::Socket::AF_INET, # AF_INET, AF_UNIX
        Type =&gt; IO::Socket::SOCK_STREAM, # SOCK_STREAM, SOCK_DGRAM, ...
        Proto =&gt; 'tcp', # 'tcp', 'udp', IPPROTO_TCP, IPPROTO_UDP
        # and so on...
    );
</pre>
<p>Creates an &quot;IO::Socket&quot;, which is a reference to a newly created symbol (see the Symbol package). &quot;new&quot; optionally takes arguments, these arguments are defined in &quot;CONSTRUCTOR ARGUMENTS&quot; in IO::Socket.</p>
<p>Any of the &quot;CONSTRUCTOR ARGUMENTS&quot; in IO::Socket may be passed to the constructor, but if any arguments are provided, then one of them must be the &quot;Domain&quot; in IO::Socket argument. The &quot;Domain&quot; in IO::Socket argument can, by default, be either &quot;AF_INET&quot; or &quot;AF_UNIX&quot;. Other domains can be used if a proper subclass for the domain family is registered. All other arguments will be passed to the &quot;configuration&quot; method of the package for that domain.</p>
<p>If the constructor fails it will return &quot;undef&quot; and set the $errstr package variable to contain an error message.</p>

<pre>    $sock = IO::Socket-&gt;new(...)
        or die &quot;Cannot create socket - $IO::Socket::errstr\n&quot;;
</pre>
<p>For legacy reasons the error message is also set into the global $@ variable, and you may still find older code which looks here instead.</p>

<pre>    $sock = IO::Socket-&gt;new(...)
        or die &quot;Cannot create socket - $@\n&quot;;
</pre> <h2>METHODS</h2>
<p>&quot;IO::Socket&quot; inherits all methods from IO::Handle and implements the following new ones.</p> <h3>accept</h3>
<pre>    my $client_sock = $sock-&gt;accept();
    my $inet_sock = $sock-&gt;accept('IO::Socket::INET');
</pre>
<p>The accept method will perform the system call &quot;accept&quot; on the socket and return a new object. The new object will be created in the same class as the listen socket, unless a specific package name is specified. This object can be used to communicate with the client that was trying to connect.</p>
<p>This differs slightly from the &quot;accept&quot; function in perlfunc.</p>
<p>In a scalar context the new socket is returned, or &quot;undef&quot; upon failure. In a list context a two-element array is returned containing the new socket and the peer address; the list will be empty upon failure.</p> <h3>atmark</h3>
<pre>    my $integer = $sock-&gt;atmark();
    # read in some data on a given socket
    my $data;
    $sock-&gt;read($data, 1024) until $sock-&gt;atmark;
    # or, export the function to use:
    use IO::Socket 'sockatmark';
    $sock-&gt;read($data, 1024) until sockatmark($sock);
</pre>
<p>True if the socket is currently positioned at the urgent data mark, false otherwise. If your system doesn't yet implement &quot;sockatmark&quot; this will throw an exception.</p>
<p>If your system does not support &quot;sockatmark&quot;, the &quot;use&quot; declaration will fail at compile time.</p> <h3>autoflush</h3>
<pre>    # by default, autoflush will be turned on when referenced
    $sock-&gt;autoflush(); # turns on autoflush
    # turn off autoflush
    $sock-&gt;autoflush(0);
    # turn on autoflush
    $sock-&gt;autoflush(1);
</pre>
<p>This attribute isn't overridden from IO::Handle's implementation. However, since we turn it on by default, it's worth mentioning here.</p> <h3>bind</h3>
<pre>    use Socket qw(pack_sockaddr_in);
    my $port = 3000;
    my $ip_address = '0.0.0.0';
    my $packed_addr = pack_sockaddr_in($port, $ip_address);
    $sock-&gt;bind($packed_addr);
</pre>
<p>Binds a network address to a socket, just as <a href="/docs/linux/man/2-bind/">bind</a>(2) does. Returns true if it succeeded, false otherwise. You should provide a packed address of the appropriate type for the socket.</p> <h3>connected</h3>
<pre>    my $peer_addr = $sock-&gt;connected();
    if ($peer_addr) {
        say &quot;We're connected to $peer_addr&quot;;
    }
</pre>
<p>If the socket is in a connected state, the peer address is returned. If the socket is not in a connected state, &quot;undef&quot; is returned.</p>
<p>Note that this method considers a half-open TCP socket to be &quot;in a connected state&quot;. Specifically, it does not distinguish between the <b>ESTABLISHED</b> and <b>CLOSE-WAIT</b> TCP states; it returns the peer address, rather than &quot;undef&quot;, in either case. Thus, in general, it cannot be used to reliably learn whether the peer has initiated a graceful shutdown because in most cases (see below) the local TCP state machine remains in <b>CLOSE-WAIT</b> until the local application calls &quot;shutdown&quot; in IO::Socket or &quot;close&quot;. Only at that point does this function return &quot;undef&quot;.</p>
<p>The &quot;in most cases&quot; hedge is because local TCP state machine behavior may depend on the peer's socket options. In particular, if the peer socket has &quot;SO_LINGER&quot; enabled with a zero timeout, then the peer's &quot;close&quot; will generate a &quot;RST&quot; segment. Upon receipt of that segment, the local TCP transitions immediately to <b>CLOSED</b>, and in that state, this method <i>will</i> return &quot;undef&quot;.</p> <h3>getsockopt</h3>
<pre>    my $value = $sock-&gt;getsockopt(SOL_SOCKET, SO_REUSEADDR);
    my $buf = $socket-&gt;getsockopt(SOL_SOCKET, SO_RCVBUF);
    say &quot;Receive buffer is $buf bytes&quot;;
</pre>
<p>Get an option associated with the socket. Levels other than &quot;SOL_SOCKET&quot; may be specified here. As a convenience, this method will unpack a byte buffer of the correct size back into a number.</p> <h3>listen</h3>
<pre>    $sock-&gt;listen(5);
</pre>
<p>Does the same thing that the <a href="/docs/linux/man/2-listen/">listen</a>(2) system call does. Returns true if it succeeded, false otherwise. Listens to a socket with a given queue size.</p> <h3>peername</h3>
<pre>    my $sockaddr_in = $sock-&gt;peername();
</pre>
<p>Returns the packed &quot;sockaddr&quot; address of the other end of the socket connection. It calls &quot;getpeername&quot;.</p> <h3>protocol</h3>
<pre>    my $proto = $sock-&gt;protocol();
</pre>
<p>Returns the number for the protocol being used on the socket, if known. If the protocol is unknown, as with an &quot;AF_UNIX&quot; socket, zero is returned.</p> <h3>recv</h3>
<pre>    my $buffer = &quot;&quot;;
    my $length = 1024;
    my $flags = 0; # default. optional
    $sock-&gt;recv($buffer, $length);
    $sock-&gt;recv($buffer, $length, $flags);
</pre>
<p>Similar in functionality to &quot;recv&quot; in perlfunc.</p>
<p>Receives a message on a socket. Attempts to receive $length characters of data into $buffer from the specified socket. $buffer will be grown or shrunk to the length actually read. Takes the same flags as the system call of the same name. Returns the address of the sender if socket's protocol supports this; returns an empty string otherwise. If there's an error, returns &quot;undef&quot;. This call is actually implemented in terms of the <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2) system call.</p>
<p>Flags are ORed together values, such as &quot;MSG_BCAST&quot;, &quot;MSG_OOB&quot;, &quot;MSG_TRUNC&quot;. The default value for the flags is 0.</p>
<p>The cached value of &quot;peername&quot; in IO::Socket is updated with the result of &quot;recv&quot;.</p>
<p><b>Note:</b> In Perl v5.30 and newer, if the socket has been marked as &quot;:utf8&quot;, &quot;recv&quot; will throw an exception. The :encoding(...) layer implicitly introduces the &quot;:utf8&quot; layer. See &quot;binmode&quot; in perlfunc.</p>
<p><b>Note:</b> In Perl versions older than v5.30, depending on the status of the socket, either (8-bit) bytes or characters are received. By default all sockets operate on bytes, but for example if the socket has been changed using &quot;binmode&quot; in perlfunc to operate with the :encoding(UTF-8) I/O layer (see the &quot;open&quot; in perlfunc pragma), the I/O will operate on UTF8-encoded Unicode characters, not bytes. Similarly for the &quot;:encoding&quot; layer: in that case pretty much any characters can be read.</p> <h3>send</h3>
<pre>    my $message = &quot;Hello, world!&quot;;
    my $flags = 0; # defaults to zero
    my $to = '0.0.0.0'; # optional destination
    my $sent = $sock-&gt;send($message);
    $sent = $sock-&gt;send($message, $flags);
    $sent = $sock-&gt;send($message, $flags, $to);
</pre>
<p>Similar in functionality to &quot;send&quot; in perlfunc.</p>
<p>Sends a message on a socket. Attempts to send the scalar message to the socket. Takes the same flags as the system call of the same name. On unconnected sockets, you must specify a destination to send to, in which case it does a <a href="/docs/linux/man/2-sendto/">sendto</a>(2) syscall. Returns the number of characters sent, or &quot;undef&quot; on error. The <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2) syscall is currently unimplemented.</p>
<p>The &quot;flags&quot; option is optional and defaults to 0.</p>
<p>After a successful send with $to, further calls to &quot;send&quot; on an unconnected socket without $to will send to the same address, and $to will be used as the result of &quot;peername&quot; in IO::Socket.</p>
<p><b>Note:</b> In Perl v5.30 and newer, if the socket has been marked as &quot;:utf8&quot;, &quot;send&quot; will throw an exception. The :encoding(...) layer implicitly introduces the &quot;:utf8&quot; layer. See &quot;binmode&quot; in perlfunc.</p>
<p><b>Note:</b> In Perl versions older than v5.30, depending on the status of the socket, either (8-bit) bytes or characters are sent. By default all sockets operate on bytes, but for example if the socket has been changed using &quot;binmode&quot; in perlfunc to operate with the :encoding(UTF-8) I/O layer (see the &quot;open&quot; in perlfunc pragma), the I/O will operate on UTF8-encoded Unicode characters, not bytes. Similarly for the &quot;:encoding&quot; layer: in that case pretty much any characters can be sent.</p> <h3>setsockopt</h3>
<pre>    $sock-&gt;setsockopt(SOL_SOCKET, SO_REUSEADDR, 1);
    $sock-&gt;setsockopt(SOL_SOCKET, SO_RCVBUF, 64*1024);
</pre>
<p>Set option associated with the socket. Levels other than &quot;SOL_SOCKET&quot; may be specified here. As a convenience, this method will convert a number into a packed byte buffer.</p> <h3>shutdown</h3>
<pre>    $sock-&gt;shutdown(SHUT_RD); # we stopped reading data
    $sock-&gt;shutdown(SHUT_WR); # we stopped writing data
    $sock-&gt;shutdown(SHUT_RDWR); # we stopped using this socket
</pre>
<p>Shuts down a socket connection in the manner indicated by the value passed in, which has the same interpretation as in the syscall of the same name.</p>
<p>This is useful with sockets when you want to tell the other side you're done writing but not done reading, or vice versa. It's also a more insistent form of &quot;close&quot; because it also disables the file descriptor in any forked copies in other processes.</p>
<p>Returns 1 for success; on error, returns &quot;undef&quot; if the socket is not a valid filehandle, or returns 0 and sets $! for any other failure.</p> <h3>sockdomain</h3>
<pre>    my $domain = $sock-&gt;sockdomain();
</pre>
<p>Returns the number for the socket domain type. For example, for an &quot;AF_INET&quot; socket the value of &amp;AF_INET will be returned.</p> <h3>socket</h3>
<pre>    my $sock = IO::Socket-&gt;new(); # no values given
    # now let's actually get a socket with the socket method
    # domain, type, and protocol are required
    $sock = $sock-&gt;socket(AF_INET, SOCK_STREAM, 'tcp');
</pre>
<p>Opens a socket of the specified kind and returns it. Domain, type, and protocol are specified the same as for the syscall of the same name.</p> <h3>socketpair</h3>
<pre>    my ($r, $w) = $sock-&gt;socketpair(AF_UNIX, SOCK_STREAM, PF_UNSPEC);
    ($r, $w) = IO::Socket::UNIX
        -&gt;socketpair(AF_UNIX, SOCK_STREAM, PF_UNSPEC);
</pre>
<p>Will return a list of two sockets created (read and write), or an empty list on failure.</p>
<p>Differs slightly from &quot;socketpair&quot; in perlfunc in that the argument list is a bit simpler.</p> <h3>sockname</h3>
<pre>    my $packed_addr = $sock-&gt;sockname();
</pre>
<p>Returns the packed &quot;sockaddr&quot; address of this end of the connection. It's the same as <a href="/docs/linux/man/2-getsockname/">getsockname</a>(2).</p> <h3>sockopt</h3>
<pre>    my $value = $sock-&gt;sockopt(SO_REUSEADDR);
    $sock-&gt;sockopt(SO_REUSEADDR, 1);
</pre>
<p>Unified method to both set and get options in the &quot;SOL_SOCKET&quot; level. If called with one argument then &quot;getsockopt&quot; in IO::Socket is called, otherwise &quot;setsockopt&quot; in IO::Socket is called.</p> <h3>socktype</h3>
<pre>    my $type = $sock-&gt;socktype();
</pre>
<p>Returns the number for the socket type. For example, for a &quot;SOCK_STREAM&quot; socket the value of &amp;SOCK_STREAM will be returned.</p> <h3>timeout</h3>
<pre>    my $seconds = $sock-&gt;timeout();
    my $old_val = $sock-&gt;timeout(5); # set new and return old value
</pre>
<p>Set or get the timeout value (in seconds) associated with this socket. If called without any arguments then the current setting is returned. If called with an argument the current setting is changed and the previous value returned.</p>
<p>This method is available to all &quot;IO::Socket&quot; implementations but may or may not be used by the individual domain subclasses.</p> <h2>EXAMPLES</h2>
<p>Let's create a TCP server on &quot;localhost:3333&quot;.</p>

<pre>    use strict;
    use warnings;
    use feature 'say';
    use IO::Socket qw(AF_INET AF_UNIX SOCK_STREAM SHUT_WR);
    my $server = IO::Socket-&gt;new(
        Domain =&gt; AF_INET,
        Type =&gt; SOCK_STREAM,
        Proto =&gt; 'tcp',
        LocalHost =&gt; '0.0.0.0',
        LocalPort =&gt; 3333,
        ReusePort =&gt; 1,
        Listen =&gt; 5,
    ) || die &quot;Can't open socket: $IO::Socket::errstr&quot;;
    say &quot;Waiting on 3333&quot;;
    while (1) {
        # waiting for a new client connection
        my $client = $server-&gt;accept();
        # get information about a newly connected client
        my $client_address = $client-&gt;peerhost();
        my $client_port = $client-&gt;peerport();
        say &quot;Connection from $client_address:$client_port&quot;;
        # read up to 1024 characters from the connected client
        my $data = &quot;&quot;;
        $client-&gt;recv($data, 1024);
        say &quot;received data: $data&quot;;
        # write response data to the connected client
        $data = &quot;ok&quot;;
        $client-&gt;send($data);
        # notify client that response has been sent
        $client-&gt;shutdown(SHUT_WR);
    }
    $server-&gt;close();
</pre>
<p>A client for such a server could be</p>

<pre>    use strict;
    use warnings;
    use feature 'say';
    use IO::Socket qw(AF_INET AF_UNIX SOCK_STREAM SHUT_WR);
    my $client = IO::Socket-&gt;new(
        Domain =&gt; AF_INET,
        Type =&gt; SOCK_STREAM,
        proto =&gt; 'tcp',
        PeerPort =&gt; 3333,
        PeerHost =&gt; '0.0.0.0',
    ) || die &quot;Can't open socket: $IO::Socket::errstr&quot;;
    say &quot;Sending Hello World!&quot;;
    my $size = $client-&gt;send(&quot;Hello World!&quot;);
    say &quot;Sent data of length: $size&quot;;
    $client-&gt;shutdown(SHUT_WR);
    my $buffer;
    $client-&gt;recv($buffer, 1024);
    say &quot;Got back $buffer&quot;;
    $client-&gt;close();
</pre> <h2>LIMITATIONS</h2>
<p>On some systems, for an IO::Socket object created with &quot;new_from_fd&quot;, or created with &quot;accept&quot; in IO::Socket from such an object, the &quot;protocol&quot; in IO::Socket, &quot;sockdomain&quot; in IO::Socket and &quot;socktype&quot; in IO::Socket methods may return &quot;undef&quot;.</p> <h2>SEE ALSO</h2>
<p>Socket, IO::Handle, IO::Socket::INET, IO::Socket::UNIX, IO::Socket::IP</p> <h2>AUTHOR</h2>
<p>Graham Barr. <b>atmark()</b> by Lincoln Stein. Currently maintained by the Perl 5 Porters. Please report all bugs at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-8 Graham Barr &lt;gbarr@pobox.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The <b>atmark()</b> implementation: Copyright 2001, Lincoln Stein &lt;lstein@cshl.org&gt;. This module is distributed under the same terms as Perl itself. Feel free to use, modify and redistribute it as long as you retain the correct attribution.</p>
