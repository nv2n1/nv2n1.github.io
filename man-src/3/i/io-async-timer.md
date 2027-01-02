---
title: "IO::Async::Timer(3)"
name: "io-async-timer"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-timer/"
description: "\"IO::Async::Timer\" – base class for Notifiers that use timed delays"
---

<p>&quot;IO::Async::Timer&quot; – base class for Notifiers that use timed delays</p> <h2>DESCRIPTION</h2>
<p>This module provides a subclass of IO::Async::Notifier for implementing notifiers that use timed delays. For specific implementations, see one of the subclasses:</p>
<ul> <li>IO::Async::Timer::Absolute - event callback at a fixed future time</li> <li>IO::Async::Timer::Countdown - event callback after a fixed delay</li> <li>IO::Async::Timer::Periodic - event callback at regular intervals</li>
</ul> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $timer = IO::Async::Timer-&gt;new( %args );
</pre>
<p>Constructs a particular subclass of &quot;IO::Async::Timer&quot; object, and returns it. This constructor is provided for backward compatibility to older code which doesn't use the subclasses. New code should directly construct a subclass instead.</p>
<dl> 
<dt>mode =&gt; STRING</dt> 
<dd>The type of timer to create. Currently the only allowed mode is &quot;countdown&quot; but more types may be added in the future.</dd>
</dl>
<p>Once constructed, the &quot;Timer&quot; will need to be added to the &quot;Loop&quot; before it will work. It will also need to be started by the &quot;start&quot; method.</p> <h2>METHODS</h2> <h3>is_running</h3>
<pre>   $running = $timer-&gt;is_running;
</pre>
<p>Returns true if the Timer has been started, and has not yet expired, or been stopped.</p> <h3>start</h3>
<pre>   $timer-&gt;start;
</pre>
<p>Starts the Timer. Throws an error if it was already running.</p>
<p>If the Timer is not yet in a Loop, the actual start will be deferred until it is added. Once added, it will be running, and will expire at the given duration after the time it was added.</p>
<p>As a convenience, $timer is returned. This may be useful for starting timers at construction time:</p>

<pre>   $loop-&gt;add( IO::Async::Timer-&gt;new( ... )-&gt;start );
</pre> <h3>stop</h3>
<pre>   $timer-&gt;stop;
</pre>
<p>Stops the Timer if it is running. If it has not yet been added to the &quot;Loop&quot; but there is a start pending, this will cancel it.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
