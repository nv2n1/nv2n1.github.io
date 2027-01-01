---
title: "Mojo::EventEmitter(3)"
name: "mojo-eventemitter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-eventemitter/"
description: "Mojo::EventEmitter – Event emitter base class"
---

<p>Mojo::EventEmitter – Event emitter base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Cat;
  use Mojo::Base 'Mojo::EventEmitter', -signatures;
  # Emit events
  sub poke ($self) { $self-&gt;emit(roar =&gt; 3) }
  package main;
  # Subscribe to events
  my $tiger = Cat-&gt;new;
  $tiger-&gt;on(roar =&gt; sub ($tiger, $times) { say 'RAWR!' for 1 .. $times });
  $tiger-&gt;poke;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::EventEmitter is a simple base class for event emitting objects.</p> <h2>EVENTS</h2>
<p>Mojo::EventEmitter can emit the following events.</p> <h3>error</h3>
<pre>  $e-&gt;on(error =&gt; sub ($e, $err) {...});
</pre>
<p>This is a special event for errors, it will not be emitted directly by this class, but is fatal if unhandled. Subclasses may choose to emit it, but are not required to do so.</p>

<pre>  $e-&gt;on(error =&gt; sub ($e, $err) { say &quot;This looks bad: $err&quot; });
</pre> <h2>METHODS</h2>
<p>Mojo::EventEmitter inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>catch</h3>
<pre>  $e = $e-&gt;catch(sub {...});
</pre>
<p>Subscribe to &quot;error&quot; event.</p>

<pre>  # Longer version
  $e-&gt;on(error =&gt; sub {...});
</pre> <h3>emit</h3>
<pre>  $e = $e-&gt;emit('foo');
  $e = $e-&gt;emit('foo', 123);
</pre>
<p>Emit event.</p> <h3>has_subscribers</h3>
<pre>  my $bool = $e-&gt;has_subscribers('foo');
</pre>
<p>Check if event has subscribers.</p> <h3>on</h3>
<pre>  my $cb = $e-&gt;on(foo =&gt; sub {...});
</pre>
<p>Subscribe to event.</p>

<pre>  $e-&gt;on(foo =&gt; sub ($e, @args) {...});
</pre> <h3>once</h3>
<pre>  my $cb = $e-&gt;once(foo =&gt; sub {...});
</pre>
<p>Subscribe to event and unsubscribe again after it has been emitted once.</p>

<pre>  $e-&gt;once(foo =&gt; sub ($e, @args) {...});
</pre> <h3>subscribers</h3>
<pre>  my $subscribers = $e-&gt;subscribers('foo');
</pre>
<p>All subscribers for event.</p>

<pre>  # Unsubscribe last subscriber
  $e-&gt;unsubscribe(foo =&gt; $e-&gt;subscribers('foo')-&gt;[-1]);
  # Change order of subscribers
  @{$e-&gt;subscribers('foo')} = reverse @{$e-&gt;subscribers('foo')};
</pre> <h3>unsubscribe</h3>
<pre>  $e = $e-&gt;unsubscribe('foo');
  $e = $e-&gt;unsubscribe(foo =&gt; $cb);
</pre>
<p>Unsubscribe from event.</p> <h2>DEBUGGING</h2>
<p>You can set the &quot;MOJO_EVENTEMITTER_DEBUG&quot; environment variable to get some advanced diagnostics information printed to &quot;STDERR&quot;.</p>

<pre>  MOJO_EVENTEMITTER_DEBUG=1
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
