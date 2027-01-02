---
title: "Coro::AnyEvent(3)"
name: "coro-anyevent"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-anyevent/"
description: "Coro::AnyEvent – integrate threads into AnyEvent"
---

<p>Coro::AnyEvent – integrate threads into AnyEvent</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro;
 use AnyEvent;
 # using both Coro and AnyEvent will automatically load Coro::AnyEvent
 # or load it manually for its utility functions:
 use Coro::AnyEvent;
 Coro::AnyEvent::sleep 5;     # block current thread for 5s
 Coro::AnyEvent::poll;        # poll for new events once
 Coro::AnyEvent::idle;        # block until process no longer busy
 Coro::AnyEvent::idle_upto 5; # same, but only up to 5 seconds
 Coro::AnyEvent::readable $fh, 60
    or die "fh didn't become readable within 60 seconds\n";</code></pre><h2>DESCRIPTION</h2>
<p>When one naively starts to use threads in Perl, one will quickly run into the problem that threads which block on a syscall (sleeping, reading from a socket etc.) will block all threads.</p>
<p>If one then uses an event loop, the problem is that the event loop has no knowledge of threads and will not run them before it polls for new events, again blocking the whole process.</p>
<p>This module integrates threads into any event loop supported by AnyEvent, combining event-based programming with coroutine-based programming in a natural way.</p>
<p>As of Coro 5.21 and newer, this module gets loaded automatically when AnyEvent initialises itself and Coro is used in the same process, thus there is no need to load it manually if you just want your threads to coexist with AnyEvent.</p>
<p>If you want to use any functions from this module, you of course still need to &quot;use Coro::AnyEvent&quot;, just as with other perl modules.</p>
<p>Also, this module autodetects the event loop used (by relying on AnyEvent) and will either automatically defer to the high-performance Coro::EV or Coro::Event modules, or will use a generic integration method that should work with any event loop supported by AnyEvent.</p> <h2>USAGE</h2> <h3>RUN AN EVENT LOOP - OR NOT?</h3>
<p>For performance reasons, it is recommended that the main program or something else run the event loop of the event model you use, i.e.</p>

<pre>   use Gtk2; # &lt;- the event model
   use AnyEvent;
   use Coro:
   # initialise stuff
   async { ... };
   # now run mainloop of Gtk2
   main Gtk2;
</pre>
<p>You can move the event loop into a thread as well, although this tends to get confusing:</p>

<pre>   use Gtk2;
   use AnyEvent;
   use Coro:
   async { main Gtk2 };
   # do other things...
   while () {
      use Coro::AnyEvent;
      Coro::AnyEvent::sleep 1;
      print &quot;ping...\n&quot;;
   }
</pre>
<p>You can also do nothing, in which case Coro::AnyEvent will invoke the event loop as needed, which is less efficient, but sometimes very convenient.</p>
<p>What you <i>MUST NOT EVER DO</i> is to block inside an event loop callback. The reason is that most event loops are not reentrant and this can cause a deadlock at best and corrupt memory at worst.</p>
<p>Coro will try to catch you when you block in the event loop (&quot;FATAL: $Coro::IDLE blocked itself&quot;), but this is just best effort and only works when you do not run your own event loop.</p>
<p>To avoid this problem, start a new thread (e.g. with &quot;Coro::async_pool&quot;) or use &quot;Coro::unblock_sub&quot; to run blocking tasks.</p> <h3>INVERSION OF CONTROL</h3>
<p>If you need to wait for a single event, the rouse functions will come in handy (see the Coro manpage for details):</p>

<pre>   # wait for single SIGINT
   {
      my $int_w = AnyEvent-&gt;signal (signal =&gt; &quot;INT&quot;, cb =&gt; Coro::rouse_cb);
      Coro::rouse_wait;
   }
</pre> <h3>EVENT MODULES OTHER THAN ANYEVENT</h3>
<p>Keep in mind that, as shipped, Coro and Coro::AnyEvent only work with AnyEvent, and only when AnyEvent is actually used (i.e. initialised), so this will not work:</p>

<pre>   # does not work: EV without AnyEvent is not recognised
   use EV;
   use Coro;
   EV::loop;
</pre>
<p>And neither does this, unless you actually <i>use</i> AnyEvent for something:</p>

<pre>   # does not work: AnyEvent must be initialised (e.g. by creating watchers)
   use EV;
   use AnyEvent;
   use Coro;
   EV::loop;
</pre>
<p>This does work, however, because you create a watcher (condvars work, too), thus forcing AnyEvent to initialise itself:</p>

<pre>   # does work: AnyEvent is actually used
   use EV;
   use AnyEvent;
   use Coro;
   my $timer = AE::timer 1, 1, sub { };
   EV::loop;
</pre>
<p>And if you want to use AnyEvent just to bridge between Coro and your event model of choice, you can simply force it to initialise itself, like this:</p>

<pre>   # does work: AnyEvent is initialised manually
   use POE;
   use AnyEvent;
   use Coro;
   AnyEvent::detect; # force AnyEvent to integrate Coro into POE
   POE::Kernel-&gt;run;
</pre> <h2>FUNCTIONS</h2>
<p>Coro::AnyEvent also offers a few functions that might be useful.</p>
<dl> 
<dt>Coro::AnyEvent::poll</dt> 
<dd>This call will block the current thread until the event loop has polled for potential new events and instructs the event loop to poll for new events once, without blocking. <p>Note that this call will not actually execute the poll, nor will it wait until there are some events, just block until the event loop has polled for new events, so other threads will have a chance to run.</p> <p>This is useful when you have a thread that does some computations, but you still want to poll for new events from time to time. Simply call &quot;poll&quot; from time to time:</p>  <pre>   my $long_calc = async {
      for (1..10000) {
         Coro::AnyEvent::poll;
         # do some stuff, make sure it takes at least 0.001s or so
      }
   }
    </pre> <p>Although you should also consider &quot;idle&quot; or &quot;idle_upto&quot; in such cases.</p> </dd> 
<dt>Coro::AnyEvent::sleep $seconds</dt> 
<dd>This blocks the current thread for at least the given number of seconds.</dd> 
<dt>Coro::AnyEvent::idle</dt> 
<dd>This call is similar to &quot;poll&quot; in that it will also poll for events. Unlike &quot;poll&quot;, it will only resume the thread once there are no events to handle anymore, i.e. when the process is otherwise idle. <p>This is good for background threads that shouldn't use CPU time when foreground jobs are ready to run.</p> </dd> 
<dt>Coro::AnyEvent::idle_upto $seconds</dt> 
<dd>Like &quot;idle&quot;, but with a maximum waiting time. <p>If your process is busy handling events, calling &quot;idle&quot; can mean that your thread will never be resumed. To avoid this, you can use &quot;idle_upto&quot; and specify a timeout, after which your thread will be resumed even if the process is completely busy.</p> </dd> 
<dt>Coro::AnyEvent::readable $fh_or_fileno[, $timeout]</dt> 
 
<dt>Coro::AnyEvent::writable $fh_or_fileno[, $timeout]</dt> 
<dd>Blocks the current thread until the given file handle (or file descriptor) becomes readable (or writable), or the given timeout has elapsed, whichever happens first. No timeout counts as infinite timeout. <p>Returns true when the file handle became ready, false when a timeout occurred.</p> <p>Note that these functions are quite inefficient as compared to using a single watcher (they recreate watchers on every invocation) or compared to using Coro::Handle.</p> <p>Note also that they only work for sources that have reasonable non-blocking behaviour (e.g. not files).</p> <p>Example: wait until STDIN becomes readable, then quit the program.</p>  <pre>   use Coro::AnyEvent;
   print &quot;press enter to quit...\n&quot;;
   Coro::AnyEvent::readable *STDIN;
   exit 0;
    </pre> </dd>
</dl> <h2>IMPLEMENTATION DETAILS</h2>
<p>Unfortunately, few event loops (basically only EV and Event) support the kind of integration required for smooth operations well, and consequently, AnyEvent cannot completely offer the functionality required by this module, so we need to improvise.</p>
<p>Here is what this module does when it has to work with other event loops:</p>
<ul> <li>run ready threads before blocking the process <p>Each time a thread is put into the ready queue (and there are no other threads in the ready queue), a timer with an &quot;after&quot; value of 0 is registered with AnyEvent.</p> <p>This creates something similar to an <i>idle</i> watcher, i.e. a watcher that keeps the event loop from blocking but still polls for new events. (Unfortunately, some badly designed event loops (e.g. Event::Lib) don't support a timeout of 0 and will always block for a bit).</p> <p>The callback for that timer will &quot;cede&quot; to other threads of the same or higher priority for as long as such threads exists. This has the effect of running all threads that have work to do until all threads block to wait for external events.</p> <p>If no threads of equal or higher priority are ready, it will cede to any thread, but only once. This has the effect of running lower-priority threads as well, but it will not keep higher priority threads from receiving new events.</p> <p>The priority used is simply the priority of the thread that runs the event loop, usually the main program, which usually has a priority of 0. Note that Coro::AnyEvent does <i>not</i> run an event loop for you, so unless the main program runs one, there will simply be no event loop to &quot;cede&quot; to (event handling will still work, somewhat inefficiently, but any thread will have a higher priority than event handling in that case).</p> </li> <li>provide a suitable idle callback. <p>In addition to hooking into &quot;ready&quot;, this module will also provide a $Coro::idle handler that runs the event loop. It is best not to take advantage of this too often, as this is rather inefficient, but it should work perfectly fine.</p> </li> <li>provide overrides for AnyEvent's condvars <p>This module installs overrides for AnyEvent's condvars. That is, when the module is loaded it will provide its own condition variables. This makes them coroutine-safe, i.e. you can safely block on them from within a coroutine.</p> </li> <li>lead to data corruption or worse <p>As &quot;unblock_sub&quot; cannot be used by this module (as it is the module that implements it, basically), you must not call into the event loop recursively from any coroutine. This is not usually a difficult restriction to live with, just use condvars, &quot;unblock_sub&quot; or other means of inter-coroutine-communications.</p> <p>If you use a module that supports AnyEvent (or uses the same event loop as AnyEvent, making it implicitly compatible), and it offers callbacks of any kind, then you must not block in them, either (or use e.g. &quot;unblock_sub&quot;), see the description of &quot;unblock_sub&quot; in the Coro module.</p> <p>This also means that you should load the module as early as possible, as only condvars created after this module has been loaded will work correctly.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>AnyEvent, to see which event loops are supported, Coro::EV and Coro::Event for more efficient and more correct solutions (they will be used automatically if applicable).</p> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
