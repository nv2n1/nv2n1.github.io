---
title: "Coro::Socket(3)"
name: "coro-socket"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-socket/"
description: "Coro::Socket – non-blocking socket-I/O"
---

<p>Coro::Socket – non-blocking socket-I/O</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro::Socket;
 # listen on an ipv4 socket
 my $socket = new Coro::Socket PeerHost =&gt; "localhost",
                               PeerPort =&gt; 'finger';
 # listen on any other type of socket
 my $socket = Coro::Socket-&gt;new_from_fh
                 (IO::Socket::UNIX-&gt;new
                     Local  =&gt; "/tmp/socket",
                     Type   =&gt; SOCK_STREAM,
                 );</code></pre><h2>DESCRIPTION</h2>
<p>This module is an AnyEvent user, you need to make sure that you use and run a supported event loop.</p>
<p>This module implements socket-handles in a coroutine-compatible way, that is, other coroutines can run while reads or writes block on the handle. See Coro::Handle, especially the note about prefering method calls.</p> <h2>IPV6 WARNING</h2>
<p>This module was written to imitate the IO::Socket::INET API, and derive from it. Since IO::Socket::INET does not support IPv6, this module does neither.</p>
<p>Therefore it is not recommended to use Coro::Socket in new code. Instead, use AnyEvent::Socket and Coro::Handle, e.g.:</p>

<pre>   use Coro;
   use Coro::Handle;
   use AnyEvent::Socket;
   # use tcp_connect from AnyEvent::Socket
   # and call Coro::Handle::unblock on it.
   tcp_connect &quot;www.google.com&quot;, 80, Coro::rouse_cb;
   my $fh = unblock +(Coro::rouse_wait)[0];
   # now we have a perfectly thread-safe socket handle in $fh
   print $fh &quot;GET / HTTP/1.0\015\012\015\012&quot;;
   local $/;
   print &lt;$fh&gt;;
</pre>
<p>Using &quot;AnyEvent::Socket::tcp_connect&quot; gives you transparent IPv6, multi-homing, SRV-record etc. support.</p>
<p>For listening sockets, use &quot;AnyEvent::Socket::tcp_server&quot;.</p>
<dl> 
<dt>$fh = new Coro::Socket param =&gt; value, ...</dt> 
<dd>Create a new non-blocking tcp handle and connect to the given host and port. The parameter names and values are mostly the same as for IO::Socket::INET (as ugly as I think they are). <p>The parameters officially supported currently are: &quot;ReuseAddr&quot;, &quot;LocalPort&quot;, &quot;LocalHost&quot;, &quot;PeerPort&quot;, &quot;PeerHost&quot;, &quot;Listen&quot;, &quot;Timeout&quot;, &quot;SO_RCVBUF&quot;, &quot;SO_SNDBUF&quot;.</p>  <pre>   $fh = new Coro::Socket PeerHost =&gt; &quot;localhost&quot;, PeerPort =&gt; 'finger';
    </pre> </dd>
</dl> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
