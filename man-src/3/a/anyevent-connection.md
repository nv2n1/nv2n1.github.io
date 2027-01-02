---
title: "AnyEvent::Connection(3)"
name: "anyevent-connection"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-connection/"
description: "AnyEvent::Connection – Base class for tcp connectful clients"
---

<p>AnyEvent::Connection – Base class for tcp connectful clients</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyTCPClient;
    use base 'AnyEvent::Connection';
    package main;
    my $client = MyTCPClient-&gt;new(
        host =&gt; 'localhost',
        port =&gt; 12345,
    );
    $client-&gt;reg_cb(
        connected =&gt; sub {
            my ($client,$connection,$host,$port) = @_;
            # ...
            $client-&gt;after(
                $interval, sub {
                    # Called after interval, if connection still alive
                }
            );
        }
        connfail = sub {
            my ($client,$reason) = @_;
            # ...
        },
        disconnect =&gt; sub {
            my ($client,$reason) = @_;
        },
        error =&gt; sub {
            my ($client,$error) = @_;
            # Called in error conditions for callbackless methods
        },
    );
    $client-&gt;connect;</code></pre><h2>EVENTS</h2>
<dl> 
<dt>connected ($connobject, $host, $port)</dt> 
<dd>Called when client get connected.</dd> 
<dt>connfail</dt> 
<dd>Called, when client fails to connect</dd> 
<dt>disconnect</dt> 
<dd>Called whenever client disconnects</dd> 
<dt>error</dt> 
<dd>Called in error conditions for callbackless methods (for ex: when calling push_write on non-connected client)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>host</dt> 
<dd>Host to connect to</dd> 
<dt>port</dt> 
<dd>Port to connect to</dd> 
<dt>timeout [ = 3 ]</dt> 
<dd>Connect/read/write timeout in seconds</dd> 
<dt>reconnect [ = 1 ]</dt> 
<dd>If true, automatically reconnect after disconnect/connfail after delay $reconnect seconds</dd> 
<dt>rawcon [ = AnyEvent::Connection::Raw ]</dt> 
<dd>Class that implements low-level connection</dd>
</dl> <h2>OPERATION METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Cleates connection object (see OPTIONS)</dd> 
<dt>connect</dt> 
<dd>Begin connection</dd> 
<dt>disconnect ($reason)</dt> 
<dd>Close current connection. reason is optional</dd> 
<dt>reconnect</dt> 
<dd>Close current connection and establish a new one</dd> 
<dt>after($interval, $cb-&gt;())</dt> 
<dd>Helper method. AE::timer(after), associated with current connection <p>Will be destroyed if connection is destroyed, so no timer invocation after connection destruction.</p> </dd> 
<dt>periodic($interval, $cb-&gt;())</dt> 
<dd>Helper method. AE::timer(periodic), associated with current connection <p>Will be destroyed if connection is destroyed, so no timer invocation after connection destruction.</p> </dd> 
<dt><b>periodic_stop()</b></dt> 
<dd>If called within periodic callback, periodic will be stopped.  <pre>    my $count;
    $client-&gt;periodic(1,sub {
        $client-&gt;periodic_stop if ++$count &gt; 10;
    });
    
    # callback will be called only 10 times;
    </pre> </dd> 
<dt>destroy</dt> 
<dd>Close connection, destroy all associated objects and timers, clean self</dd>
</dl> <h2>CONNECT METHODS</h2>
<p>When connected, there are some methods, that proxied to raw connection or to AE::Handle</p>
<dl> 
<dt>push_write</dt> 
<dd>See AE::Handle::push_write</dd> 
<dt>push_read</dt> 
<dd>See AE::Handle::push_read</dd> 
<dt>unshift_read</dt> 
<dd>See AE::Handle::unshift_read</dd> 
<dt>say</dt> 
<dd>Same as push_write + newline</dd> 
<dt>reply</dt> 
<dd>Same as push_write + newline</dd>
</dl>
<p>For next methods there is a feature. Callback will be called in any way, either by successful processing or by error or object destruction</p>
<dl> 
<dt>recv($bytes, %args, cb =&gt; $cb-&gt;())</dt> 
<dd>Similar to  <pre>    $fh-&gt;push_read(chunk =&gt; $bytes, $cb-&gt;());
    </pre> </dd> 
<dt>command($data, %args, cb =&gt; $cb-&gt;());</dt> 
<dd>Similar to  <pre>    $fh-&gt;push_write($data);
    $fh-&gt;push_read(line =&gt; $cb-&gt;());
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Mons Anderson, &quot;&lt;mons at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-anyevent-connection at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=AnyEvent-Connection&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc AnyEvent::Connection
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=AnyEvent-Connection&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/AnyEvent-Connection&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/AnyEvent-Connection&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/AnyEvent-Connection/&gt;</p> </li>
</ul>  <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Mons Anderson, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
