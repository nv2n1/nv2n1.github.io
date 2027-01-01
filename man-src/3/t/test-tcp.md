---
title: "Test::TCP(3)"
name: "test-tcp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-tcp/"
description: "Test::TCP – testing TCP program"
---

<p>Test::TCP – testing TCP program</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::TCP;
    my $server = Test::TCP-&gt;new(
        listen =&gt; 1,
        code =&gt; sub {
            my $socket = shift;
            ...
        },
    );
    my $client = MyClient-&gt;new(host =&gt; '127.0.0.1', port =&gt; $server-&gt;port);
    undef $server; # kill child process on DESTROY</code></pre><p>If using a server that can only accept a port number, e.g. memcached:</p><pre><code>    use Test::TCP;
    my $memcached = Test::TCP-&gt;new(
        code =&gt; sub {
            my $port = shift;
            exec $bin, '-p' =&gt; $port;
            die "cannot execute $bin: $!";
        },
    );
    my $memd = Cache::Memcached-&gt;new({servers =&gt; ['127.0.0.1:' . $memcached-&gt;port]});
    ...</code></pre><p>N.B.: This is vulnerable to race conditions, if another process binds to the same port after Net::EmptyPort found it available.</p><p>And functional interface is available:</p><pre><code>    use Test::TCP;
    test_tcp(
        listen =&gt; 1,
        client =&gt; sub {
            my ($port, $server_pid) = @_;
            # send request to the server
        },
        server =&gt; sub {
            my $socket = shift;
            # run server, calling $socket-&gt;accept
        },
    );
    test_tcp(
        client =&gt; sub {
            my ($port, $server_pid) = @_;
            # send request to the server
        },
        server =&gt; sub {
            my $port = shift;
            # run server, binding to $port
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>Test::TCP is a test utility to test TCP/IP-based server programs.</p> <h2>METHODS</h2>
<dl> 
<dt>test_tcp</dt> 
<dd>Functional interface.  <pre>    test_tcp(
        listen =&gt; 1,
        client =&gt; sub {
            my $port = shift;
            # send request to the server
        },
        server =&gt; sub {
            my $socket = shift;
            # run server
        },
        # optional
        host =&gt; '127.0.0.1', # specify '::1' to test using IPv6
        port =&gt; 8080,
        max_wait =&gt; 3, # seconds
    );
    </pre> <p>If &quot;listen&quot; is false, &quot;server&quot; is instead passed a port number that was free before it was called.</p> </dd> 
<dt>wait_port</dt> 
<dd> <pre>    wait_port(8080);
    </pre> <p>Waits for a particular port is available for connect.</p> </dd>
</dl> <h2>Object Oriented interface</h2>
<dl> 
<dt>my $server = Test::TCP-&gt;new(%args);</dt> 
<dd>Create new instance of Test::TCP. <p>Arguments are following:</p> </dd>
</dl> <dl> 
<dt>$args{auto_start}: Boolean</dt> 
<dd>Call &quot;$server-&gt;start()&quot; after create instance. <p>Default: true</p> </dd> 
<dt>$args{code}: CodeRef</dt> 
<dd>The callback function. Argument for callback function is: &quot;$code-&gt;($socket)&quot; or &quot;$code-&gt;($port)&quot;, depending on the value of &quot;listen&quot;. <p>This parameter is required.</p> </dd> 
<dt>$args{max_wait} : Number</dt> 
<dd>Will wait for at most $max_wait seconds before checking port. <p>See also Net::EmptyPort.</p> <p><i>Default: 10</i></p> </dd> 
<dt>$args{listen} : Boolean</dt> 
<dd>If true, open a listening socket and pass this to the callback. Otherwise find a free port and pass the number of it to the callback.</dd>
</dl> 
<dl> 
<dt>$server-&gt;<b>start()</b></dt> 
<dd>Start the server process. Normally, you don't need to call this method.</dd> 
<dt>$server-&gt;<b>stop()</b></dt> 
<dd>Stop the server process.</dd> 
<dt>my $pid = $server-&gt;<b>pid()</b>;</dt> 
<dd>Get the pid of child process.</dd> 
<dt>my $port = $server-&gt;<b>port()</b>;</dt> 
<dd>Get the port number of child process.</dd>
</dl> <h2>FAQ</h2>
<dl> 
<dt>How to invoke two servers?</dt> 
<dd>You can call <b>test_tcp()</b> twice!  <pre>    test_tcp(
        client =&gt; sub {
            my $port1 = shift;
            test_tcp(
                client =&gt; sub {
                    my $port2 = shift;
                    # some client code here
                },
                server =&gt; sub {
                    my $port2 = shift;
                    # some server2 code here
                },
            );
        },
        server =&gt; sub {
            my $port1 = shift;
            # some server1 code here
        },
    );
    </pre> <p>Or use the OO interface instead.</p>  <pre>    my $server1 = Test::TCP-&gt;new(code =&gt; sub {
        my $port1 = shift;
        ...
    });
    my $server2 = Test::TCP-&gt;new(code =&gt; sub {
        my $port2 = shift;
        ...
    });
    # your client code here.
    ...
    </pre> </dd> 
<dt>How do you test server program written in other languages like memcached?</dt> 
<dd>You can use &quot;exec()&quot; in child process.  <pre>    use strict;
    use warnings;
    use utf8;
    use Test::More;
    use Test::TCP 1.08;
    use File::Which;
    my $bin = scalar which 'memcached';
    plan skip_all =&gt; 'memcached binary is not found' unless defined $bin;
    my $memcached = Test::TCP-&gt;new(
        code =&gt; sub {
            my $port = shift;
            exec $bin, '-p' =&gt; $port;
            die &quot;cannot execute $bin: $!&quot;;
        },
    );
    use Cache::Memcached;
    my $memd = Cache::Memcached-&gt;new({servers =&gt; ['127.0.0.1:' . $memcached-&gt;port]});
    $memd-&gt;set(foo =&gt; 'bar');
    is $memd-&gt;get('foo'), 'bar';
    done_testing;
    </pre> </dd> 
<dt>How do I use address other than &quot;127.0.0.1&quot; for testing?</dt> 
<dd>You can use the &quot;host&quot; parameter to specify the bind address.  <pre>    # let the server bind to &quot;0.0.0.0&quot; for testing
    test_tcp(
        client =&gt; sub {
            ...
        },
        server =&gt; sub {
            ...
        },
        host =&gt; '0.0.0.0',
    );
    </pre> </dd> 
<dt>How should I write IPv6 tests?</dt> 
<dd>You should use the &quot;can_bind&quot; in Net::EmptyPort function to check if the program can bind to the loopback address of IPv6, as well as the &quot;host&quot; parameter of the &quot;test_tcp&quot; function to specify the same address as the bind address.  <pre>    use Net::EmptyPort qw(can_bind);
    plan skip_all =&gt; &quot;IPv6 not available&quot;
        unless can_bind('::1');
    test_tcp(
        client =&gt; sub {
            ...
        },
        server =&gt; sub {
            ...
        },
        host =&gt; '::1',
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom@gmail.com&gt;</p> <h2>THANKS TO</h2>
<p>kazuhooku</p>
<p>dragon3</p>
<p>charsbar</p>
<p>Tatsuhiko Miyagawa</p>
<p>lestrrat</p>  <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
