---
title: "Mojo::Reactor(3)"
name: "mojo-reactor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-reactor/"
description: "Mojo::Reactor – Low-level event reactor base class"
---

<p>Mojo::Reactor – Low-level event reactor base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Mojo::Reactor::MyEventLoop;
  use Mojo::Base 'Mojo::Reactor';
  sub again      {...}
  sub io         {...}
  sub is_running {...}
  sub next_tick  {...}
  sub one_tick   {...}
  sub recurring  {...}
  sub remove     {...}
  sub reset      {...}
  sub start      {...}
  sub stop       {...}
  sub timer      {...}
  sub watch      {...}</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Reactor is an abstract base class for low-level event reactors, like Mojo::Reactor::EV and Mojo::Reactor::Poll.</p> <h2>EVENTS</h2>
<p>Mojo::Reactor inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>error</h3>
<pre>  $reactor-&gt;on(error =&gt; sub ($reactor, $err) {...});
</pre>
<p>Emitted for exceptions caught in callbacks, fatal if unhandled. Note that if this event is unhandled or fails it might kill your program, so you need to be careful.</p>

<pre>  $reactor-&gt;on(error =&gt; sub ($reactor, $err) { say &quot;Something very bad happened: $err&quot; });
</pre> <h2>METHODS</h2>
<p>Mojo::Reactor inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>again</h3>
<pre>  $reactor-&gt;again($id);
  $reactor-&gt;again($id, 0.5);
</pre>
<p>Restart timer and optionally change the invocation time. Meant to be overloaded in a subclass. Note that this method requires an active timer.</p> <h3>detect</h3>
<pre>  my $class = Mojo::Reactor-&gt;detect;
</pre>
<p>Detect and load the best reactor implementation available, will try the value of the &quot;MOJO_REACTOR&quot; environment variable, Mojo::Reactor::EV or Mojo::Reactor::Poll.</p>

<pre>  # Instantiate best reactor implementation available
  my $reactor = Mojo::Reactor-&gt;detect-&gt;new;
</pre> <h3>io</h3>
<pre>  $reactor = $reactor-&gt;io($handle =&gt; sub {...});
</pre>
<p>Watch handle for I/O events, invoking the callback whenever handle becomes readable or writable. Meant to be overloaded in a subclass.</p>

<pre>  # Callback will be executed twice if handle becomes readable and writable
  $reactor-&gt;io($handle =&gt; sub ($reactor, $writable) {
    say $writable ? 'Handle is writable' : 'Handle is readable';
  });
</pre> <h3>is_running</h3>
<pre>  my $bool = $reactor-&gt;is_running;
</pre>
<p>Check if reactor is running. Meant to be overloaded in a subclass.</p> <h3>next_tick</h3>
<pre>  my $undef = $reactor-&gt;next_tick(sub {...});
</pre>
<p>Execute callback as soon as possible, but not before returning or other callbacks that have been registered with this method, always returns &quot;undef&quot;. Meant to be overloaded in a subclass.</p> <h3>one_tick</h3>
<pre>  $reactor-&gt;one_tick;
</pre>
<p>Run reactor until an event occurs. Note that this method can recurse back into the reactor, so you need to be careful. Meant to be overloaded in a subclass.</p>

<pre>  # Don't block longer than 0.5 seconds
  my $id = $reactor-&gt;timer(0.5 =&gt; sub {});
  $reactor-&gt;one_tick;
  $reactor-&gt;remove($id);
</pre> <h3>recurring</h3>
<pre>  my $id = $reactor-&gt;recurring(0.25 =&gt; sub {...});
</pre>
<p>Create a new recurring timer, invoking the callback repeatedly after a given amount of time in seconds. Meant to be overloaded in a subclass.</p> <h3>remove</h3>
<pre>  my $bool = $reactor-&gt;remove($handle);
  my $bool = $reactor-&gt;remove($id);
</pre>
<p>Remove handle or timer. Meant to be overloaded in a subclass.</p> <h3>reset</h3>
<pre>  $reactor-&gt;reset;
</pre>
<p>Remove all handles and timers. Meant to be overloaded in a subclass.</p> <h3>start</h3>
<pre>  $reactor-&gt;start;
</pre>
<p>Start watching for I/O and timer events, this will block until &quot;stop&quot; is called. Note that some reactors stop automatically if there are no events being watched anymore. Meant to be overloaded in a subclass.</p>

<pre>  # Start reactor only if it is not running already
  $reactor-&gt;start unless $reactor-&gt;is_running;
</pre> <h3>stop</h3>
<pre>  $reactor-&gt;stop;
</pre>
<p>Stop watching for I/O and timer events. Meant to be overloaded in a subclass.</p> <h3>timer</h3>
<pre>  my $id = $reactor-&gt;timer(0.5 =&gt; sub {...});
</pre>
<p>Create a new timer, invoking the callback after a given amount of time in seconds. Meant to be overloaded in a subclass.</p> <h3>watch</h3>
<pre>  $reactor = $reactor-&gt;watch($handle, $readable, $writable);
</pre>
<p>Change I/O events to watch handle for with true and false values. Meant to be overloaded in a subclass. Note that this method requires an active I/O watcher.</p>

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
