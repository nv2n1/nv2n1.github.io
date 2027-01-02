---
title: "IO::Socket::Timeout(3)"
name: "io-socket-timeout"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-socket-timeout/"
description: "IO::Socket::Timeout – IO::Socket with read/write timeout"
---

<p>IO::Socket::Timeout – IO::Socket with read/write timeout</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>  use IO::Socket::Timeout;
  # creates a standard IO::Socket::INET object, with a connection timeout
  my $socket = IO::Socket::INET-&gt;new( Timeout =&gt; 2 );
  # enable read and write timeouts on the socket
  IO::Socket::Timeout-&gt;enable_timeouts_on($socket);
  # setup the timeouts
  $socket-&gt;read_timeout(0.5);
  $socket-&gt;write_timeout(0.5);
  # When using the socket:
  use Errno qw(ETIMEDOUT EWOULDBLOCK);
  print $socket "some request";
  my $response = &lt;$socket&gt;;
  if (! $response &amp;&amp; ( 0+$! == ETIMEDOUT || 0+$! == EWOULDBLOCK )) {
    die "timeout reading on the socket";
  }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::Socket&quot; provides a way to set a timeout on the socket, but the timeout will be used only for connection, not for reading / writing operations.</p>
<p>This module provides a way to set a timeout on read / write operations on an &quot;IO::Socket&quot; instance, or any &quot;IO::Socket::*&quot; modules, like &quot;IO::Socket::INET&quot;.</p> <h2>CLASS METHOD</h2> <h3>enable_timeouts_on</h3>
<pre>  IO::Socket::Timeout-&gt;enable_timeouts_on($socket);
</pre>
<p>Given a socket, it'll return it, but will enable read and write timeouts on it. You'll have to use &quot;read_timeout&quot; and &quot;write_timeout&quot; on it later on.</p>
<p>Returns the socket, so that you can chain this method with others.</p>
<p>If the argument is &quot;undef&quot;, the method simply returns empty list.</p> <h2>METHODS</h2>
<p>These methods are to be called on a socket that has been previously passed to &quot;enable_timeouts_on()&quot;.</p> <h3>read_timeout</h3>
<pre>  my $current_timeout = $socket-&gt;read_timeout();
  $socket-&gt;read_timeout($new_timeout);
</pre>
<p>Get or set the read timeout value for a socket created with this module.</p> <h3>write_timeout</h3>
<pre>  my $current_timeout = $socket-&gt;write_timeout();
  $socket-&gt;write_timeout($new_timeout);
</pre>
<p>Get or set the write timeout value for a socket created with this module.</p> <h3>disable_timeout</h3>
<pre>  $socket-&gt;disable_timeout;
</pre>
<p>Disable the read and write timeouts for a socket created with this module.</p> <h3>enable_timeout</h3>
<pre>  $socket-&gt;enable_timeout;
</pre>
<p>Re-enable the read and write timeouts for a socket created with this module.</p> <h3>timeout_enabled</h3>
<pre>  my $is_timeout_enabled = $socket-&gt;timeout_enabled();
  $socket-&gt;timeout_enabled(0);
</pre>
<p>Get or Set the fact that a socket has timeouts enabled.</p> <h2>WHEN TIMEOUT IS HIT</h2>
<p>When a timeout (read, write) is hit on the socket, the function trying to be performed will return &quot;undef&quot; or empty string, and $! will be set to &quot;ETIMEOUT&quot; or &quot;EWOULDBLOCK&quot;. You should test for both.</p>
<p>You can import &quot;ETIMEOUT&quot; and &quot;EWOULDBLOCK&quot; by using &quot;POSIX&quot;:</p>

<pre>  use Errno qw(ETIMEDOUT EWOULDBLOCK);
</pre> <h2>IF YOU NEED TO RETRY</h2>
<p>If you want to implement a try / wait / retry mechanism, I recommend using a third-party module, like &quot;Action::Retry&quot;. Something like this:</p>

<pre>  my $socket;
  my $action = Action::Retry-&gt;new(
    attempt_code =&gt; sub {
        # (re-)create the socket if needed
        if (! $socket) {
          $socket = IO::Socket-&gt;new(...);
          IO::Socket::Timeout-&gt;enable_timeouts_on($socket);
          $socket-&gt;read_timeout(0.5);
        }
        # send the request, read the answer
        $socket-&gt;print($_[0]);
        defined(my $answer = $socket-&gt;getline)
          or $socket = undef, die $!;
        $answer;
    },
    on_failure_code =&gt; sub { die 'aborting, to many retries' },
  );
  my $reply = $action-&gt;run('GET mykey');
</pre> <h2>IMPORT options</h2>
<p>You can give a list of socket modules names when use-ing this module, so that internally, composed classes needed gets created and loaded at compile time.</p>

<pre>  use IO::Socket::Timeout qw(IO::Socket::INET);
</pre> <h2>ENVIRONMENT VARIABLE</h2> <h3>PERL_IO_SOCKET_TIMEOUT_FORCE_SELECT</h3>
<p>This module implements timeouts using one of two strategies. If possible (if the operating system is linux, freebsd or mac), it uses &quot;setsockopt()&quot; to set read / write timeouts. Otherwise it uses &quot;select()&quot; before performing socket operations.</p>
<p>To force the use of &quot;select()&quot;, you can set PERL_IO_SOCKET_TIMEOUT_FORCE_SELECT to a true value at compile time (typically in a BEGIN block)</p> <h2>SEE ALSO</h2>
<p>Action::Retry, IO::Select, PerlIO::via::Timeout, Time::Out</p> <h2>THANKS</h2>
<p>Thanks to Vincent Pitt, Christian Hansen and Toby Inkster for various help and useful remarks.</p> <h2>AUTHOR</h2>
<p>Damien &quot;dams&quot; Krotkine</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Damien &quot;dams&quot; Krotkine.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
