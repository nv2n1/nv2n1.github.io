---
title: "Mojo::Pg::PubSub(3)"
name: "mojo-pg-pubsub"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-pg-pubsub/"
description: "Mojo::Pg::PubSub – Publish/Subscribe"
---

<p>Mojo::Pg::PubSub – Publish/Subscribe</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Pg::PubSub;
  my $pubsub = Mojo::Pg::PubSub-&gt;new(pg =&gt; $pg);
  my $cb = $pubsub-&gt;listen(foo =&gt; sub ($pubsub, $payload) {
    say "Received: $payload";
  });
  $pubsub-&gt;notify(foo =&gt; 'I ♥ Mojolicious!');
  $pubsub-&gt;unlisten(foo =&gt; $cb);</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Pg::PubSub is a scalable implementation of the publish/subscribe pattern used by Mojo::Pg. It is based on PostgreSQL notifications and allows many consumers to share the same database connection, to avoid many common scalability problems.</p> <h2>EVENTS</h2>
<p>Mojo::Pg::PubSub inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>disconnect</h3>
<pre>  $pubsub-&gt;on(disconnect =&gt; sub ($pubsub, $db) {
    ...
  });
</pre>
<p>Emitted after the current database connection is lost.</p> <h3>reconnect</h3>
<pre>  $pubsub-&gt;on(reconnect =&gt; sub ($pubsub, $db) {
    ...
  });
</pre>
<p>Emitted after switching to a new database connection for sending and receiving notifications.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Pg::PubSub implements the following attributes.</p> <h3>pg</h3>
<pre>  my $pg  = $pubsub-&gt;pg;
  $pubsub = $pubsub-&gt;pg(Mojo::Pg-&gt;new);
</pre>
<p>Mojo::Pg object this publish/subscribe container belongs to. Note that this attribute is weakened.</p> <h3>reconnect_interval</h3>
<pre>  my $interval = $pubsub-&gt;reconnect_interval;
  $pubsub      = $pubsub-&gt;reconnect_interval(0.1);
</pre>
<p>Amount of time in seconds to wait to reconnect after disconnecting, defaults to 1.</p> <h2>METHODS</h2>
<p>Mojo::Pg::PubSub inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>db</h3>
<pre>  my $db = $pubsub-&gt;db;
</pre>
<p>Build and cache or get cached Mojo::Pg::Database connection from &quot;pg&quot;. Used to reconnect if disconnected.</p>

<pre>  # Reconnect immediately
  $pubsub-&gt;unsubscribe('disconnect')-&gt;on(disconnect =&gt; sub ($pubsub, $db) { pubsub-&gt;db });
</pre> <h3>json</h3>
<pre>  $pubsub = $pubsub-&gt;json('foo');
</pre>
<p>Activate automatic JSON encoding and decoding with &quot;to_json&quot; in Mojo::JSON and &quot;from_json&quot; in Mojo::JSON for a channel.</p>

<pre>  # Send and receive data structures
  $pubsub-&gt;json('foo')-&gt;listen(foo =&gt; sub ($pubsub, $payload) {
    say $payload-&gt;{bar};
  });
  $pubsub-&gt;notify(foo =&gt; {bar =&gt; 'I ♥ Mojolicious!'});
</pre> <h3>listen</h3>
<pre>  my $cb = $pubsub-&gt;listen(foo =&gt; sub {...});
</pre>
<p>Subscribe to a channel, there is no limit on how many subscribers a channel can have. Automatic decoding of JSON text to Perl values can be activated with &quot;json&quot;.</p>

<pre>  # Subscribe to the same channel twice
  $pubsub-&gt;listen(foo =&gt; sub ($pubsub, $payload) {
    say &quot;One: $payload&quot;;
  });
  $pubsub-&gt;listen(foo =&gt; sub ($pubsub, $payload) {
    say &quot;Two: $payload&quot;;
  });
</pre> <h3>new</h3>
<pre>  my $pubsub = Mojo::Pg::PubSub-&gt;new;
  my $pubsub = Mojo::Pg::PubSub-&gt;new(pg =&gt; Mojo::Pg-&gt;new);
  my $pubsub = Mojo::Pg::PubSub-&gt;new({pg =&gt; Mojo::Pg-&gt;new});
</pre>
<p>Construct a new Mojo::Pg::PubSub object and subscribe to the &quot;disconnect&quot; event with default reconnect logic.</p> <h3>notify</h3>
<pre>  $pubsub = $pubsub-&gt;notify('foo');
  $pubsub = $pubsub-&gt;notify(foo =&gt; 'I ♥ Mojolicious!');
  $pubsub = $pubsub-&gt;notify(foo =&gt; {bar =&gt; 'baz'});
</pre>
<p>Notify a channel. Automatic encoding of Perl values to JSON text can be activated with &quot;json&quot;.</p> <h3>reset</h3>
<pre>  $pubsub-&gt;reset;
</pre>
<p>Reset all subscriptions and the database connection. This is usually done after a new process has been forked, to prevent the child process from stealing notifications meant for the parent process.</p> <h3>unlisten</h3>
<pre>  $pubsub = $pubsub-&gt;unlisten('foo');
  $pubsub = $pubsub-&gt;unlisten(foo =&gt; $cb);
</pre>
<p>Unsubscribe from a channel.</p> <h2>SEE ALSO</h2>
<p>Mojo::Pg, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
