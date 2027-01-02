---
title: "Coro::EV(3)"
name: "coro-ev"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-ev/"
description: "Coro::EV – do events the coro-way, with EV"
---

<p>Coro::EV – do events the coro-way, with EV</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro;
 use Coro::EV;
 EV::READ &amp; Coro::EV::timed_io_once $fh, EV::READ, 60
    or die "timeout\n";
 EV::run;</code></pre><h2>DESCRIPTION</h2>
<p>This module does two things: First, it offers some utility functions that might be useful for threads (although Coro::AnyEvent offers more and more portable functions), and secondly, it integrates Coro into the EV main loop:</p>
<p>Before the process blocks (in EV::run) to wait for events, this module will schedule and run all ready (= runnable) threads of the same or higher priority. After that, it will cede once to a threads of lower priority, then continue in the event loop.</p>
<p>That means that threads with the same or higher priority as the threads running the main loop will inhibit event processing, while threads of lower priority will get the CPU, but cannot completeley inhibit event processing. Note that for that to work you actually have to run the EV event loop in some thread.</p> <h2>RUNNING WITH OR WITHOUT A MAINLOOP</h2>
<p>In general, you should always run EV::run, either in your main program, or in a separate coroutine. If you don't do that and all coroutines start waiting for some events, this module will run the event loop once, but this is very inefficient and will also not make it possible to run background threads.</p>
<p>To run the EV event loop in a separate thread, you can simply do this:</p>

<pre>  async { EV::run };
</pre> <h2>FUNCTIONS</h2>
<dl> 
<dt>$revents = Coro::EV::timed_io_once $fileno_or_fh, $events[, $timeout]</dt> 
<dd>Blocks the coroutine until either the given event set has occurred on the fd, or the timeout has been reached (if timeout is missing or &quot;undef&quot; then there will be no timeout). Returns the received flags. <p>Consider using &quot;Coro::AnyEvent::readable&quot; and &quot;Coro::AnyEvent::writable&quot; instead, they work with any AnyEvent-supported event loop.</p> </dd> 
<dt>Coro::EV::timer_once $after</dt> 
<dd>Blocks the coroutine for at least $after seconds. <p>Consider using &quot;Coro::AnyEvent::sleep&quot; instead, which works with any AnyEvent-supported event loop.</p> </dd>
</dl> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
