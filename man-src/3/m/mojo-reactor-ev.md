---
title: "Mojo::Reactor::EV(3)"
name: "mojo-reactor-ev"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-reactor-ev/"
description: "Mojo::Reactor::EV – Low-level event reactor with libev support"
---

<p>Mojo::Reactor::EV – Low-level event reactor with libev support</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Reactor::EV;
  # Watch if handle becomes readable or writable
  my $reactor = Mojo::Reactor::EV-&gt;new;
  $reactor-&gt;io($first =&gt; sub ($reactor, $writable) {
    say $writable ? 'First handle is writable' : 'First handle is readable';
  });
  # Change to watching only if handle becomes writable
  $reactor-&gt;watch($first, 0, 1);
  # Turn file descriptor into handle and watch if it becomes readable
  my $second = IO::Handle-&gt;new_from_fd($fd, 'r');
  $reactor-&gt;io($second =&gt; sub ($reactor, $writable) {
    say $writable ? 'Second handle is writable' : 'Second handle is readable';
  })-&gt;watch($second, 1, 0);
  # Add a timer
  $reactor-&gt;timer(15 =&gt; sub ($reactor) {
    $reactor-&gt;remove($first);
    $reactor-&gt;remove($second);
    say 'Timeout!';
  });
  # Start reactor if necessary
  $reactor-&gt;start unless $reactor-&gt;is_running;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Reactor::EV is a low-level event reactor based on EV (4.32+).</p> <h2>EVENTS</h2>
<p>Mojo::Reactor::EV inherits all events from Mojo::Reactor::Poll.</p> <h2>METHODS</h2>
<p>Mojo::Reactor::EV inherits all methods from Mojo::Reactor::Poll and implements the following new ones.</p> <h3>again</h3>
<pre>  $reactor-&gt;again($id);
  $reactor-&gt;again($id, 0.5);
</pre>
<p>Restart timer and optionally change the invocation time. Note that this method requires an active timer.</p> <h3>new</h3>
<pre>  my $reactor = Mojo::Reactor::EV-&gt;new;
</pre>
<p>Construct a new Mojo::Reactor::EV object.</p> <h3>one_tick</h3>
<pre>  $reactor-&gt;one_tick;
</pre>
<p>Run reactor until an event occurs or no events are being watched anymore.</p>

<pre>  # Don't block longer than 0.5 seconds
  my $id = $reactor-&gt;timer(0.5 =&gt; sub {});
  $reactor-&gt;one_tick;
  $reactor-&gt;remove($id);
</pre> <h3>recurring</h3>
<pre>  my $id = $reactor-&gt;recurring(0.25 =&gt; sub {...});
</pre>
<p>Create a new recurring timer, invoking the callback repeatedly after a given amount of time in seconds.</p> <h3>start</h3>
<pre>  $reactor-&gt;start;
</pre>
<p>Start watching for I/O and timer events, this will block until &quot;stop&quot; is called or no events are being watched anymore.</p>

<pre>  # Start reactor only if it is not running already
  $reactor-&gt;start unless $reactor-&gt;is_running;
</pre> <h3>stop</h3>
<pre>  $reactor-&gt;stop;
</pre>
<p>Stop watching for I/O and timer events.</p> <h3>timer</h3>
<pre>  my $id = $reactor-&gt;timer(0.5 =&gt; sub {...});
</pre>
<p>Create a new timer, invoking the callback after a given amount of time in seconds.</p> <h3>watch</h3>
<pre>  $reactor = $reactor-&gt;watch($handle, $readable, $writable);
</pre>
<p>Change I/O events to watch handle for with true and false values. Note that this method requires an active I/O watcher.</p>

<pre>  # Watch only for readable events
  $reactor-&gt;watch($handle, 1, 0);
  # Watch only for writable events
  $reactor-&gt;watch($handle, 0, 1);
  # Watch for readable and writable events
  $reactor-&gt;watch($handle, 1, 1);
  # Pause watching for events
  $reactor-&gt;watch($handle, 0, 0);
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
