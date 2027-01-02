---
title: "Role::EventEmitter(3)"
name: "role-eventemitter"
section: "3"
letter: "r"
url: "/docs/linux/man/3-role-eventemitter/"
description: "Role::EventEmitter – Event emitter role"
---

<p>Role::EventEmitter – Event emitter role</p> <h2>SYNOPSIS</h2>
<pre><code>  package Channel;
  use Moo;
  with 'Role::EventEmitter';
  # Emit events
  sub send_message {
    my $self = shift;
    $self-&gt;emit(message =&gt; @_);
  }
  package main;
  # Subscribe to events
  my $channel_a = Channel-&gt;new;
  $channel_a-&gt;on(message =&gt; sub {
    my ($channel, $text) = @_;
    say "Received message: $text";
  });
  $channel_a-&gt;send_message('All is well');</code></pre><h2>DESCRIPTION</h2>
<p>Role::EventEmitter is a simple Role::Tiny role for event emitting objects based on Mojo::EventEmitter. This role can be applied to any hash-based object class such as those created with Class::Tiny, Moo, or Moose.</p> <h2>EVENTS</h2>
<p>Role::EventEmitter can emit the following events.</p> <h3>error</h3>
<pre>  $e-&gt;on(error =&gt; sub {
    my ($e, $err) = @_;
    ...
  });
</pre>
<p>This is a special event for errors, it will not be emitted directly by this role but is fatal if unhandled.</p>

<pre>  $e-&gt;on(error =&gt; sub {
    my ($e, $err) = @_;
    say &quot;This looks bad: $err&quot;;
  });
</pre> <h2>METHODS</h2>
<p>Role::EventEmitter composes the following methods.</p> <h3>catch</h3>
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

<pre>  $e-&gt;on(foo =&gt; sub {
    my ($e, @args) = @_;
    ...
  });
</pre> <h3>once</h3>
<pre>  my $cb = $e-&gt;once(foo =&gt; sub {...});
</pre>
<p>Subscribe to event and unsubscribe again after it has been emitted once.</p>

<pre>  $e-&gt;once(foo =&gt; sub {
    my ($e, @args) = @_;
    ...
  });
</pre> <h3>once_f</h3>
<pre>  my $f = $e-&gt;once_f('foo');
</pre>
<p>Subscribe to event as in &quot;once&quot;, returning a Future that will be marked complete after it has been emitted once. Requires Future to be installed.</p>

<pre>  my $f = $e-&gt;once_f('foo')-&gt;on_done(sub {
    my ($e, @args) = @_;
    ...
  });
</pre>
<p>To unsubscribe the returned Future early, cancel it.</p>

<pre>  $f-&gt;cancel;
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
<p>Unsubscribe from event. Related Futures will also be cancelled.</p> <h2>DEBUGGING</h2>
<p>You can set the &quot;ROLE_EVENTEMITTER_DEBUG&quot; environment variable to get some advanced diagnostics information printed to &quot;STDERR&quot;.</p>

<pre>  ROLE_EVENTEMITTER_DEBUG=1
</pre> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p>
<p>Code and tests adapted from Mojo::EventEmitter, an event emitter base class by the Mojolicious team.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2008-2015 Sebastian Riedel.</p>
<p>Copyright (c) 2015 Dan Book for adaptation to a role and further changes.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre> <h2>SEE ALSO</h2>
<p>Mojo::EventEmitter, Mixin::Event::Dispatch, Beam::Emitter, Event::Distributor</p>
