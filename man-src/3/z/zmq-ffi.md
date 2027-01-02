---
title: "ZMQ::FFI(3)"
name: "zmq-ffi"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq-ffi/"
description: "ZMQ::FFI – version agnostic Perl bindings for zeromq using ffi"
---

<p>ZMQ::FFI – version agnostic Perl bindings for zeromq using ffi</p> <h2>VERSION</h2>
<p>version 1.19</p> <h2>SYNOPSIS</h2>
<pre><code>    #### send/recv ####
    use 5.012;
    use ZMQ::FFI qw(ZMQ_REQ ZMQ_REP);
    my $endpoint = "ipc://zmq-ffi-$$";
    my $ctx      = ZMQ::FFI-&gt;new();
    my $s1 = $ctx-&gt;socket(ZMQ_REQ);
    $s1-&gt;connect($endpoint);
    my $s2 = $ctx-&gt;socket(ZMQ_REP);
    $s2-&gt;bind($endpoint);
    $s1-&gt;send('ohhai');
    say $s2-&gt;recv();
    # ohhai
    #### pub/sub ####
    use 5.012;
    use ZMQ::FFI qw(ZMQ_PUB ZMQ_SUB);
    use Time::HiRes q(usleep);
    my $endpoint = "ipc://zmq-ffi-$$";
    my $ctx      = ZMQ::FFI-&gt;new();
    my $s = $ctx-&gt;socket(ZMQ_SUB);
    my $p = $ctx-&gt;socket(ZMQ_PUB);
    $s-&gt;connect($endpoint);
    $p-&gt;bind($endpoint);
    # all topics
    {
        $s-&gt;subscribe('');
        until ($s-&gt;has_pollin) {
            # compensate for slow subscriber
            usleep 100_000;
            $p-&gt;send('ohhai');
        }
        say $s-&gt;recv();
        # ohhai
        $s-&gt;unsubscribe('');
    }
    # specific topics
    {
        $s-&gt;subscribe('topic1');
        $s-&gt;subscribe('topic2');
        until ($s-&gt;has_pollin) {
            usleep 100_000;
            $p-&gt;send('topic1 ohhai');
            $p-&gt;send('topic2 ohhai');
        }
        while ($s-&gt;has_pollin) {
            say join ' ', $s-&gt;recv();
            # topic1 ohhai
            # topic2 ohhai
        }
    }
    #### multipart ####
    use 5.012;
    use ZMQ::FFI qw(ZMQ_DEALER ZMQ_ROUTER);
    my $endpoint = "ipc://zmq-ffi-$$";
    my $ctx      = ZMQ::FFI-&gt;new();
    my $d = $ctx-&gt;socket(ZMQ_DEALER);
    $d-&gt;set_identity('dealer');
    my $r = $ctx-&gt;socket(ZMQ_ROUTER);
    $d-&gt;connect($endpoint);
    $r-&gt;bind($endpoint);
    $d-&gt;send_multipart([qw(ABC DEF GHI)]);
    say join ' ', $r-&gt;recv_multipart;
    # dealer ABC DEF GHI
    #### nonblocking ####
    use 5.012;
    use ZMQ::FFI qw(ZMQ_PUSH ZMQ_PULL);
    use AnyEvent;
    use EV;
    my $endpoint = "ipc://zmq-ffi-$$";
    my $ctx      = ZMQ::FFI-&gt;new();
    my @messages = qw(foo bar baz);
    my $pull = $ctx-&gt;socket(ZMQ_PULL);
    $pull-&gt;bind($endpoint);
    my $fd = $pull-&gt;get_fd();
    my $recv = 0;
    my $w = AE::io $fd, 0, sub {
        while ( $pull-&gt;has_pollin ) {
            say $pull-&gt;recv();
            # foo, bar, baz
            $recv++;
            if ($recv == 3) {
                EV::break();
            }
        }
    };
    my $push = $ctx-&gt;socket(ZMQ_PUSH);
    $push-&gt;connect($endpoint);
    my $sent = 0;
    my $t;
    $t = AE::timer 0, .1, sub {
        $push-&gt;send($messages[$sent]);
        $sent++;
        if ($sent == 3) {
            undef $t;
        }
    };
    EV::run();
    #### specifying versions ####
    use ZMQ::FFI;
    # 2.x context
    my $ctx = ZMQ::FFI-&gt;new( soname =&gt; 'libzmq.so.1' );
    my ($major, $minor, $patch) = $ctx-&gt;version;
    # 3.x context
    my $ctx = ZMQ::FFI-&gt;new( soname =&gt; 'libzmq.so.3' );
    my ($major, $minor, $patch) = $ctx-&gt;version;</code></pre><h2>DESCRIPTION</h2>
<p>ZMQ::FFI exposes a high level, transparent, OO interface to zeromq independent of the underlying libzmq version. Where semantics differ, it will dispatch to the appropriate backend for you. As it uses ffi, there is no dependency on XS or compilation.</p>
<p>As of 1.00 ZMQ::FFI is implemented using FFI::Platypus. This version has substantial performance improvements and you are encouraged to use 1.00 or newer.</p> <h2>CONTEXT API</h2> <h3>new</h3>
<pre>    my $ctx = ZMQ::FFI-&gt;new(%options);
</pre>
<p>returns a new context object, appropriate for the version of libzmq found on your system. It accepts the following optional attributes:</p>
<p><i>options</i></p>
<dl> 
<dt>threads</dt> 
<dd>zeromq thread pool size. Default: 1</dd> 
<dt>max_sockets</dt> 
<dd><i>requires zmq &gt;= 3.x</i> <p>max number of sockets allowed for context. Default: 1024</p> </dd> 
<dt>soname</dt> 
<dd> <pre>    ZMQ::FFI-&gt;new( soname =&gt; '/path/to/libzmq.so' );
    ZMQ::FFI-&gt;new( soname =&gt; 'libzmq.so.3' );
    </pre> <p>specify the libzmq library name to load. By default ZMQ::FFI will first try the generic soname for the system, then the soname for each version of zeromq (e.g. libzmq.so.3). &quot;soname&quot; can also be the path to a particular libzmq so file</p> <p>It is technically possible to have multiple contexts of different versions in the same process, though the utility of doing such a thing is dubious</p> </dd>
</dl> <h3>version</h3>
<pre>    my ($major, $minor, $patch) = $ctx-&gt;version();
</pre>
<p>return the libzmq version as the list &quot;($major, $minor, $patch)&quot;</p> <h3>get</h3>
<p><i>requires zmq &gt;= 3.x</i></p>

<pre>    my $threads = $ctx-&gt;get(ZMQ_IO_THREADS)
</pre>
<p>get a context option value</p> <h3>set</h3>
<p><i>requires zmq &gt;= 3.x</i></p>

<pre>    $ctx-&gt;set(ZMQ_MAX_SOCKETS, 42)
</pre>
<p>set a context option value</p> <h3>socket</h3>
<pre>    my $socket = $ctx-&gt;socket(ZMQ_REQ)
</pre>
<p>returns a socket of the specified type. See &quot;SOCKET API&quot; below</p> <h3>proxy</h3>
<pre>    $ctx-&gt;proxy($frontend, $backend);
    $ctx-&gt;proxy($frontend, $backend, $capture);
</pre>
<p>sets up and runs a &quot;zmq_proxy&quot;. For zmq 2.x this will use a &quot;ZMQ_STREAMER&quot; device to simulate the proxy. The optional $capture is only supported for zmq &gt;= 3.x however</p> <h3>device</h3>
<p><i>zmq 2.x only</i></p>

<pre>    $ctx-&gt;device($type, $frontend, $backend);
</pre>
<p>sets up and runs a &quot;zmq_device&quot; with specified frontend and backend sockets</p> <h3>destroy</h3>
<p>destroy the underlying zmq context. In general you shouldn't have to call this directly as it is called automatically for you when the object gets reaped</p>
<p>See &quot;CLEANUP&quot; below</p> <h2>SOCKET API</h2>
<p>The following API is available on socket objects created by &quot;$ctx-&gt;socket&quot;.</p>
<p>For core attributes and functions, common across all versions of zeromq, convenience methods are provided. Otherwise, generic get/set methods are provided that will work independent of version.</p>
<p>As attributes are constantly being added/removed from zeromq, it is unlikely the 'static' accessors will grow much beyond the current set.</p> <h3>version</h3>
<pre>    my ($major, $minor, $patch) = $socket-&gt;version();
</pre>
<p>same as Context &quot;version&quot; above</p> <h3>connect</h3>
<pre>    $socket-&gt;connect($endpoint);
</pre>
<p>does socket connect on the specified endpoint</p> <h3>disconnect</h3>
<p><i>requires zmq &gt;= 3.x</i></p>

<pre>    $socket-&gt;disconnect($endpoint);
</pre>
<p>does socket disconnect on the specified endpoint</p> <h3>bind</h3>
<pre>    $socket-&gt;bind($endpoint);
</pre>
<p>does socket bind on the specified endpoint</p> <h3>unbind</h3>
<p><i>requires zmq &gt;= 3.x</i></p>

<pre>    $socket-&gt;unbind($endpoint);
</pre>
<p>does socket unbind on the specified endpoint</p> <h3>get_linger, set_linger</h3>
<pre>    my $linger = $socket-&gt;get_linger();
    $socket-&gt;set_linger($millis);
</pre>
<p>get or set the socket linger period. Default: 0 (no linger)</p>
<p>See &quot;CLEANUP&quot; below</p> <h3>get_identity, set_identity</h3>
<pre>    my $ident = $socket-&gt;get_identity();
    $socket-&gt;set_identity($ident);
</pre>
<p>get or set the socket identity for request/reply patterns</p> <h3>get_fd</h3>
<pre>    my $fd = $socket-&gt;get_fd();
</pre>
<p>get the file descriptor associated with the socket</p> <h3>get</h3>
<pre>    my $option_value = $socket-&gt;get($option_name, $option_type);
    my $linger = $socket-&gt;get(ZMQ_LINGER, 'int');
</pre>
<p>generic method to get the value for any socket option. $option_type is the type associated with $option_value in the zeromq API (&quot;zmq_getsockopt&quot; man page)</p> <h3>set</h3>
<pre>    $socket-&gt;set($option_name, $option_type, $option_value);
    $socket-&gt;set(ZMQ_IDENTITY, 'binary', 'foo');
</pre>
<p>generic method to set the value for any socket option. $option_type is the type associated with $option_value in the zeromq API (&quot;zmq_setsockopt&quot; man page)</p> <h3>subscribe</h3>
<pre>    $socket-&gt;subscribe($topic);
</pre>
<p>add $topic to the subscription list</p> <h3>unsubscribe</h3>
<pre>    $socket-&gt;unsubscribe($topic);
</pre>
<p>remove $topic from the subscription list</p> <h3>send</h3>
<pre>    $socket-&gt;send($msg);
    $socket-&gt;send($msg, $flags);
</pre>
<p>sends a message using the optional flags</p> <h3>send_multipart</h3>
<pre>    $socket-&gt;send($parts_aref);
    $socket-&gt;send($parts_aref, $flags);
</pre>
<p>given an array ref of message parts, sends the multipart message using the optional flags. ZMQ_SNDMORE semantics are handled for you</p> <h3>recv</h3>
<pre>    my $msg = $socket-&gt;recv();
    my $msg = $socket-&gt;recv($flags);
</pre>
<p>receives a message using the optional flags</p> <h3>recv_multipart</h3>
<pre>    my @parts = $socket-&gt;recv_multipart();
    my @parts = $socket-&gt;recv_multipart($flags);
</pre>
<p>receives a multipart message, returning an array of parts. ZMQ_RCVMORE semantics are handled for you</p> <h3>has_pollin, has_pollout</h3>
<pre>    while ( $socket-&gt;has_pollin ) { ... }
</pre>
<p>checks ZMQ_EVENTS for ZMQ_POLLIN and ZMQ_POLLOUT respectively, and returns true/false depending on the state</p> <h3>close</h3>
<p>close the underlying zmq socket. In general you shouldn't have to call this directly as it is called automatically for you when the object gets reaped</p>
<p>See &quot;CLEANUP&quot; below</p> <h3>die_on_error</h3>
<pre>    $socket-&gt;die_on_error(0);
    $socket-&gt;die_on_error(1);
</pre>
<p>controls whether error handling should be exceptional or not. This is set to true by default. See &quot;ERROR HANDLING&quot; below</p> <h3>has_error</h3>
<p>returns true or false depending on whether the last socket operation had an error. This is really just an alias for &quot;last_errno&quot;</p> <h3>last_errno</h3>
<p>returns the system &quot;errno&quot; set by the last socket operation, or 0 if there was no error</p> <h3>last_strerror</h3>
<p>returns the human readable system error message associated with the socket &quot;last_errno&quot;</p> <h2>CLEANUP</h2>
<p>With respect to cleanup &quot;ZMQ::FFI&quot; follows either the zeromq guide &lt;http://zguide.zeromq.org/page:all#Making-a-Clean-Exit&gt; recommendations or the behavior of other zmq bindings. That is:</p>
<ul> <li>it uses 0 linger by default (this is the default used by czmq &lt;https://github.com/zeromq/czmq&gt; and jzmq &lt;https://github.com/zeromq/jzmq&gt;)</li> <li>during object destruction it will call close/destroy for you</li> <li>it arranges the reference hierarchy such that sockets will be properly <br/> cleaned up before their associated contexts</li> <li>it detects fork/thread situations and ensures sockets/contexts are only <br/> cleaned up in their originating process/thread</li> <li>it guards against double closes/destroys</li>
</ul>
<p>Given the above you're probably better off letting &quot;ZMQ::FFI&quot; handle cleanup for you. But if for some reason you want to do explicit cleanup yourself you can. All the below will accomplish the same thing:</p>

<pre>    # implicit cleanup
    {
        my $context = ZMQ::FFI-&gt;new();
        my $socket  = $ctx-&gt;socket($type);
        ...
        # close/destroy called in destructors at end of scope
    }
    # explicit cleanup
    $socket-&gt;close();
    $context-&gt;destroy();
    # ditto
    undef $socket;
    undef $context;
</pre>
<p>Regarding &quot;linger&quot;, you can always set this to a value you prefer if you don't like the default. Once set the new value will be used when the socket is subsequently closed (either implicitly or explicitly):</p>

<pre>    $socket-&gt;set_linger(-1); # infinite linger
                             # $context-&gt;destroy will block forever
                             # (or until all pending messages have been sent)
</pre> <h2>ERROR HANDLING</h2>
<p>By default, ZMQ::FFI checks the return codes of underlying zmq functions for you, and in the case of an error it will die with the human readable system error message.</p>

<pre>    $ctx-&gt;socket(-1);
    # dies with 'zmq_socket: Invalid argument'
</pre>
<p>Usually this is what you want, but not always. Some zmq operations can return errors that are not fatal and should be handled. For example using &quot;ZMQ_DONTWAIT&quot; with send/recv can return &quot;EAGAIN&quot; and simply means try again, not die.</p>
<p>For situations such as this you can turn off exceptional error handling by setting &quot;die_on_error&quot; to 0. It is then for you to check and manage any zmq errors by checking &quot;last_errno&quot;:</p>

<pre>    use Errno qw(EAGAIN);
    my $ctx = ZMQ::FFI-&gt;new();
    my $s   = $ctx-&gt;socket(ZMQ_DEALER);
    $s-&gt;bind('tcp://*:7200');
    $s-&gt;die_on_error(0); # turn off exceptional error handling
    while (1) {
        my $msg = $s-&gt;recv(ZMQ_DONTWAIT);
        if ($s-&gt;last_errno == EAGAIN) {
            sleep 1;
        }
        elsif ($s-&gt;last_errno) {
            die $s-&gt;last_strerror;
        }
        else {
            warn &quot;recvd: $msg&quot;;
            last;
        }
    }
    $s-&gt;die_on_error(1); # turn back on exceptional error handling
</pre> <h2>FFI VS XS PERFORMANCE</h2>
<p>ZMQ::FFI uses FFI::Platypus on the backend. In addition to a friendly, usable interface, FFI::Platypus's killer feature is &quot;attach&quot;. &quot;attach&quot; makes it possible to bind ffi functions in memory as first class Perl xsubs. This results in dramatic performance gains and gives you the flexibility of ffi with performance approaching that of XS.</p>
<p>Testing indicates FFI::Platypus xsubs are around 30% slower than &quot;real&quot; XS xsubs. That may sound like a lot, but to put it in perspective that means, for zeromq, the XS bindings can send 10 million messages 1-2 seconds faster than the ffi ones.</p>
<p>If you really care about 1-2 seconds over 10 million messages you should be writing your solution in C anyways. An equivalent C implementation will be several <i>hundred</i> percent faster or more.</p>
<p>Keep in mind also that the small speed bump you get using XS can easily be wiped out by crappy and poorly optimized Perl code.</p>
<p>Now that Perl finally has a great ffi interface, it is hard to make the case to continue using XS. The slight speed bump just isn't worth giving up the convenience, flexibility, and portability of ffi.</p>
<p>You can find the detailed performance results that informed this section at: &lt;https://gist.github.com/calid/17df5bcfb81c83786d6f&gt;</p> <h2>BUGS</h2>
<p>&quot;ZMQ::FFI&quot; is free as in beer in addition to being free as in speech. While I've done my best to ensure it's tasty, high quality beer, it probably isn't perfect. If you encounter problems, or otherwise see room for improvement, please open an issue (or even better a pull request!) on github &lt;https://github.com/zeromq/perlzmq&gt;</p> <h2>SEE ALSO</h2>
<ul> <li>ZMQ::FFI::Constants</li> <li>ZMQ::FFI::Util</li> <li>FFI::Platypus</li> <li>FFI::Raw</li> <li>ZMQ::LibZMQ3</li>
</ul> <h2>CREDITS</h2>
<p>Thank you to the following for patches, bug reports, feedback, or suggestions:</p>
<p>Dave Lambley, Graham Ollis, Klaus Ita, Marc Mims, Parth Gandhi, Pawel Pabian, Robert Hunter, Sergey KHripchenko, Slaven Rezic, Whitney Jackson, pipcet</p> <h2>AUTHOR</h2>
<p>Dylan Cali &lt;calid1984@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Dylan Cali.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
