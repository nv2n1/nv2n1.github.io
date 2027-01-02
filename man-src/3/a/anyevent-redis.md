---
title: "AnyEvent::Redis(3)"
name: "anyevent-redis"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-redis/"
description: "AnyEvent::Redis – Non-blocking Redis client"
---

<p>AnyEvent::Redis – Non-blocking Redis client</p> <h2>SYNOPSIS</h2>
<pre><code>  use AnyEvent::Redis;
  my $redis = AnyEvent::Redis-&gt;new(
      host =&gt; '127.0.0.1',
      port =&gt; 6379,
      encoding =&gt; 'utf8',
      on_error =&gt; sub { warn @_ },
      on_cleanup =&gt; sub { warn "Connection closed: @_" },
  );
  # callback based
  $redis-&gt;set( 'foo'=&gt; 'bar', sub { warn "SET!" } );
  $redis-&gt;get( 'foo', sub { my $value = shift } );
  my ($key, $value) = ('list_key', 123);
  $redis-&gt;lpush( $key, $value );
  $redis-&gt;lpop( $key, sub { my $value = shift });
  # condvar based
  my $cv = $redis-&gt;lpop( $key );
  $cv-&gt;cb(sub { my $value = $_[0]-&gt;recv });</code></pre><h2>DESCRIPTION</h2>
<p>AnyEvent::Redis is a non-blocking (event-driven) Redis client.</p>
<p>This module is an AnyEvent user; you must install and use a supported event loop.</p> <h2>ESTABLISHING A CONNECTION</h2>
<p>To create a new connection, use the <b>new()</b> method with the following attributes:</p>
<dl> 
<dt>host =&gt; &lt;HOSTNAME&gt;</dt> 
<dd><b>Required.</b> The hostname or literal address of the server.</dd> 
<dt>port =&gt; &lt;PORT&gt;</dt> 
<dd>Optional. The server port.</dd> 
<dt>encoding =&gt; &lt;ENCODING&gt;</dt> 
<dd>Optional. Encode and decode data (when storing and retrieving, respectively) according to <i>ENCODING</i> (&quot;utf8&quot; is recommended or see Encode::Supported for details on possible <i>ENCODING</i> values). <p>Omit if you intend to handle raw binary data with this connection.</p> </dd> 
<dt>on_error =&gt; $cb-&gt;($errmsg)</dt> 
<dd>Optional. Callback that will be fired if a connection or database-level error occurs. The error message will be passed to the callback as the sole argument.</dd> 
<dt>on_cleanup =&gt; $cb-&gt;($errmsg)</dt> 
<dd>Optional. Callback that will be fired if a connection error occurs. The error message will be passed to the callback as the sole argument. After this callback, errors will be reported for all outstanding requests.</dd>
</dl> <h2>METHODS</h2>
<p>All methods supported by your version of Redis should be supported.</p> <h3>Normal commands</h3>
<p>There are two alternative approaches for handling results from commands:</p>
<ul> <li>AnyEvent::CondVar based:  <pre>  my $cv = $redis-&gt;command(
    # arguments to command
  );
  # Then...
  my $res;
  eval { 
      # Could die()
      $res = $cv-&gt;recv;
  }; 
  warn $@ if $@;
  # or...
  $cv-&gt;cb(sub {
    my ($cv) = @_;
    my ($result, $err) = $cv-&gt;recv
  });
    </pre> </li> <li>Callback:  <pre>  $redis-&gt;command(
    # arguments,
    sub {
      my ($result, $err) = @_;
    });
    </pre> <p>(Callback is a wrapper around the $cv approach.)</p> </li>
</ul> <h3>Transactions (MULTI/EXEC)</h3>
<p>Redis transactions begin with a &quot;multi&quot; command and end with an &quot;exec&quot; command. Commands in between are not executed immediately when they're sent. On receipt of the &quot;exec&quot;, the server executes all the saved commands atomically, and returns all their results as one bulk reply.</p>
<p>After a transaction is finished, results for each individual command are reported in the usual way. Thus, by the time any of these callbacks is called, the entire transaction is finished for better or worse.</p>
<p>Results of the &quot;exec&quot; (containing all the other results) will be returned as an array reference containing all of the individual results. This may in some cases make callbacks on the individual commands unnecessary, or vice versa. In this bulk reply, errors reported for each individual command are represented by objects of class &quot;AnyEvent::Redis::Error&quot;, which will respond to a &quot;-&gt;message&quot; method call with that error message.</p>
<p>It is not permitted to nest transactions. This module does not permit subscription-related commands in a transaction.</p> <h3>Subscriptions</h3>
<p>The subscription methods (&quot;subscribe&quot; and &quot;psubscribe&quot;) must be used with a callback:</p>

<pre>  my $cv = $redis-&gt;subscribe(&quot;test&quot;, sub {
    my ($message, $channel[, $actual_channel]) = @_;
    # ($actual_channel is provided for pattern subscriptions.)
  });
</pre>
<p>The $cv condition will be met on unsubscribing from the channel.</p>
<p>Due to limitations of the Redis protocol the only valid commands on a connection with an active subscription are subscribe and unsubscribe commands.</p> <h3>Common methods</h3>
<ul> <li>get</li> <li>set</li> <li>hset</li> <li>hget</li> <li>lpush</li> <li>lpop</li>
</ul>
<p>The Redis command reference (&lt;http://redis.io/commands&gt;) lists all commands Redis supports.</p> <h2>REQUIREMENTS</h2>
<p>This requires Redis &gt;= 1.2.</p> <h2>COPYRIGHT</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt; 2009-</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Tatsuhiko Miyagawa</p>
<p>David Leadbeater</p>
<p>Chia-liang Kao</p>
<p>franck cuny</p>
<p>Lee Aylward</p>
<p>Joshua Barratt</p>
<p>Jeremy Zawodny</p>
<p>Leon Brocard</p>
<p>Michael S. Fischer</p>
<p>Chip Salzenberg</p> <h2>SEE ALSO</h2>
<p>Redis, AnyEvent</p>
