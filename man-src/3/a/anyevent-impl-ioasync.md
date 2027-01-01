---
title: "AnyEvent::Impl::IOAsync(3)"
name: "anyevent-impl-ioasync"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-impl-ioasync/"
description: "AnyEvent::Impl::IOAsync – AnyEvent adaptor for IO::Async"
---

<p>AnyEvent::Impl::IOAsync – AnyEvent adaptor for IO::Async</p> <h2>SYNOPSIS</h2>
<pre><code>  use AnyEvent;
  use IO::Async::Loop;
  # optionally set another event loop
  use AnyEvent::Impl::IOAsync;
  my $loop = new IO::Async::Loop;
  AnyEvent::Impl::IOAsync::set_loop $loop;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides support for IO::Async as AnyEvent backend. It supports I/O, timers, signals and child process watchers. Idle watchers are emulated. I/O watchers need to dup their fh because IO::Async only supports IO handles, not plain file descriptors.</p> <h2>FUNCTIONS AND VARIABLES</h2>
<p>The only user-servicible part in this module is the &quot;set_loop&quot; function and $LOOP variable:</p>
<dl> 
<dt>AnyEvent::Impl::IOAsync::set_loop $new_loop</dt> 
<dd>Unfortunately, IO::Async has no concept of a default loop. Modules using IO::Async must be told by their caller which loop to use, which makes it impossible to transparently use IO::Async from a module. <p>This module is no exception. It creates a new IO::Async::Loop object when it is loaded. This might not be the right loop object, though, and thus you can replace it by a call to this function with the loop object of your choice.</p> <p>Note that switching loops while watchers are already initialised can have unexpected effects, and is not supported unless you can live with the consequences.</p> </dd> 
<dt>$AnyEvent::Impl::IOAsync::LOOP</dt> 
<dd>This variable always contains the IO::Async::Loop object used by this AnyEvent backend. See above for more info. <p>Storing the &quot;default&quot; loop makes this module a possible arbiter for other modules that want to use IO::Async transparently. It's advised to directly refer to this variable each time you want to use it, without making a local copy.</p> </dd>
</dl> <h2>PROBLEMS WITH IO::Async</h2>
<p>This section had a long list of problems and shortcomings that made it almost impossible to support IO::Async. With version 0.33 of IO::Async, however, most of these have been fixed, so IO::Async can now be used as easily as many other loops.</p>
<p>There are a few remaining problems that require emulation or workarounds:</p>
<dl> 
<dt>No support for multiple watchers per event</dt> 
<dd>In most (all? documentation?) cases you cannot have multiple watchers for the same event (what's the point of having all these fancy notifier classes when you cannot have multiple notifiers for the same event? That's like only allowing one timer per second or so...). <p>For I/O watchers, AnyEvent has to <b>dup()</b> every file handle, as IO::Async fails to support the same or different file handles pointing to the same fd (the good thing is that it is documented, but why not fix it instead?).</p> </dd>
</dl>
<p>Apart from these fatal flaws, there are a number of unpleasent properties that just need some mentioning:</p>
<dl> 
<dt>Confusing and misleading names</dt> 
<dd>Another rather negative point about this module family is its name, which is deeply confusing: Despite the &quot;async&quot; in the name, IO::Async only does <i>synchronous</i> I/O, there is nothing &quot;asynchronous&quot; about it whatsoever (when I first heard about it, I thought, &quot;wow, a second async I/O module, what does it do compared to IO::AIO&quot;, and was somehow set back when I learned that the only &quot;async&quot; aspect of it is the name).</dd> 
<dt>Inconsistent, incomplete and convoluted API</dt> 
<dd>Implementing AnyEvent's rather simple timers on top of IO::Async's timers was a nightmare (try implementing a timer with configurable interval and delay value...). <p>The method naming is chaotic: &quot;watch_child&quot; creates a child watcher, but &quot;watch_io&quot; is an internal method; &quot;detach_signal&quot; removes a signal watcher, but &quot;detach_child&quot; forks a subprocess and so on).</p> </dd> 
<dt>Unpleasant surprises on GNU/Linux</dt> 
<dd>When you develop your program on FreeBSD and run it on GNU/Linux, you might have unpleasant surprises, as IO::Async::Loop will by default use IO::Async::Loop::Epoll, which is incompatible with &quot;fork&quot;, so your network server will run into spurious and very hard to debug problems under heavy load, as IO::Async forks a lot of processes, e.g. for DNS resolution. It would be better if IO::Async would only load &quot;safe&quot; backends by default (or fix the epoll backend to work in the presence of fork, which admittedly is hard - EV does it for you, and also does not use unsafe backends by default).</dd>
</dl>
<p>On the positive side, performance with IO::Async is quite good even in my very demanding eyes.</p> <h2>SEE ALSO</h2>
<p>AnyEvent, IO::Async.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
 Paul Evans &lt;leonerd@leonerd.org.uk&gt;
 Rewrote the backend for IO::Async version 0.33.
</pre>
