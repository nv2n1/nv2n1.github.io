---
title: "AnyEvent::Handle::UDP(3)"
name: "anyevent-handle-udp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-handle-udp/"
description: "AnyEvent::Handle::UDP – client/server UDP handles for AnyEvent"
---

<p>AnyEvent::Handle::UDP – client/server UDP handles for AnyEvent</p> <h2>VERSION</h2>
<p>version 0.050</p> <h2>SYNOPSIS</h2>
<pre><code> my $echo_server = AnyEvent::Handle::UDP-&gt;new(
     bind =&gt; ['0.0.0.0', 4000],
     on_recv =&gt; sub {
         my ($data, $ae_handle, $client_addr) = @_;
         $ae_handle-&gt;push_send($data, $client_addr);
     },
 );</code></pre><h2>DESCRIPTION</h2>
<p>This module is an abstraction around UDP sockets for use with AnyEvent.</p> <h2>ATTRIBUTES</h2> <h3>on_recv</h3>
<p>The callback for when a package arrives. It takes three arguments: the datagram, the handle and the address the datagram was received from.</p> <h3>on_error</h3>
<p>The callback for when an error occurs. It takes three arguments: the handle, a boolean indicating the error is fatal or not, and the error message.</p> <h3>on_bind</h3>
<p>The callback for when the bind has been performed (this may be after object construction if address lookup is involved).</p> <h3>on_connect</h3>
<p>The callback for when the connect has been performed (this may be after object construction if address lookup is involved).</p> <h3>on_drain</h3>
<p>This sets the callback that is called when the send buffer becomes empty. The callback takes the handle as its only argument.</p> <h3>autoflush</h3>
<p>Always attempt to send data to the operating system immediately, without waiting for the loop to indicate the filehandle is write-ready.</p> <h3>receive_size</h3>
<p>The buffer size for the receiving in bytes. It defaults to 1500, which is slightly more than the MTA on ethernet.</p> <h3>family</h3>
<p>Sets the socket family. The default is 0, which means either IPv4 or IPv6. The values 4 and 6 mean IPv4 and IPv6 respectively.</p> <h3>fh</h3>
<p>The underlying filehandle. Note that this doesn't cooperate with the &quot;connect&quot; and &quot;bind&quot; parameters.</p> <h3>reuse_addr</h3>
<p>If true will enable quick reuse of the bound address</p> <h3>timeout</h3> <h3>rtimeout</h3> <h3>wtimeout</h3>
<p>If non-zero, then these enables an &quot;inactivity&quot; timeout: whenever this many seconds pass without a successful read or write on the underlying file handle (or a call to &quot;timeout_reset&quot;), the on_timeout callback will be invoked (and if that one is missing, a non-fatal ETIMEDOUT error will be raised).</p>
<p>There are three variants of the timeouts that work independently of each other, for both read and write (triggered when nothing was read OR written), just read (triggered when nothing was read), and just write: timeout, rtimeout and wtimeout, with corresponding callbacks on_timeout, on_rtimeout and on_wtimeout, and reset functions timeout_reset, rtimeout_reset, and wtimeout_reset.</p>
<p>Note that timeout processing is active even when you do not have any outstanding read or write requests: If you plan to keep the connection idle then you should disable the timeout temporarily or ignore the timeout in the corresponding on_timeout callback, in which case AnyEvent::Handle will simply restart the timeout.</p>
<p>Calling &quot;clear_timeout&quot; (or setting it to zero, which does the same) disables the corresponding timeout.</p> <h3>on_timeout</h3> <h3>on_rtimeout</h3> <h3>on_wtimeout</h3>
<p>The callback that's called whenever the inactivity timeout passes. If you return from this callback, then the timeout will be reset as if some activity had happened, so this condition is not fatal in any way.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new UDP handle. As arguments it accepts any attribute, as well as these two:</p>
<ul> <li>connect <p>Set the address to which datagrams are sent by default, and the only address from which datagrams are received. It must be either a packed sockaddr struct or an arrayref containing a hostname and a portnumber.</p> </li> <li>bind <p>The address to bind the socket to. It must be either a packed sockaddr struct or an arrayref containing a hostname and a portnumber.</p> </li>
</ul>
<p>All except &quot;on_recv&quot; are optional, though using either &quot;connect&quot; or &quot;bind&quot; (or both) is strongly recommended unless you give it a connected/bound &quot;fh&quot;.</p> <h3>bind_to($address)</h3>
<p>Bind to the specified addres. Note that a bound socket may be rebound to another address. $address must be in the same form as the bind argument to new.</p> <h3>connect_to($address)</h3>
<p>Connect to the specified address. Note that a connected socket may be reconnected to another address. $address must be in the same form as the connect argument to new.</p> <h3>push_send($message, $to = undef, $cv = AnyEvent::CondVar-&gt;new)</h3>
<p>Try to send a message. If a socket is not connected a receptient address must also be given. If it is connected giving a receptient may not work as expected, depending on your platform. It returns $cv, which will become true when $message is sent.</p> <h3>timeout_reset</h3> <h3>rtimeout_reset</h3> <h3>wtimeout_reset</h3>
<p>Reset the activity timeout, as if data was received or sent.</p> <h3>sockname</h3>
<p>Get the local address, per &quot;getsockname&quot;.</p> <h3>peername</h3>
<p>Get the peer's address, per &quot;getpeername&quot;.</p> <h3>destroy</h3>
<p>Destroy the handle.</p> <h2>BACKWARDS COMPATIBILITY</h2>
<p>This module is <b>not</b> backwards compatible in any way with the defunct previous module of the same name by Jan Henning Thorsen.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;leont@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
