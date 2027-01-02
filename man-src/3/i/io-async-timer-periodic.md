---
title: "IO::Async::Timer::Periodic(3)"
name: "io-async-timer-periodic"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-timer-periodic/"
description: "\"IO::Async::Timer::Periodic\" – event callback at regular intervals"
---

<p>&quot;IO::Async::Timer::Periodic&quot; – event callback at regular intervals</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async::Timer::Periodic;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $timer = IO::Async::Timer::Periodic-&gt;new(
      interval =&gt; 60,
      on_tick =&gt; sub {
         print "You've had a minute\n";
      },
   );
   $timer-&gt;start;
   $loop-&gt;add( $timer );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Timer implements repeating events at regular clock intervals. The timing may or may not be subject to how long it takes the callback to execute. Iterations may be rescheduled runs at fixed regular intervals beginning at the time the timer was started, or by a fixed delay after the previous code has finished executing.</p>
<p>For a &quot;Timer&quot; object that only runs a callback once, after a given delay, see instead IO::Async::Timer::Countdown. A Countdown timer can also be used to create repeating events that fire at a fixed delay after the previous event has finished processing. See als the examples in &quot;IO::Async::Timer::Countdown&quot;.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_tick</h3>
<p>Invoked on each interval of the timer.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>on_tick =&gt; CODE</h3>
<p>CODE reference for the &quot;on_tick&quot; event.</p> <h3>interval =&gt; NUM</h3>
<p>The interval in seconds between invocations of the callback or method. Cannot be changed if the timer is running.</p> <h3>first_interval =&gt; NUM</h3>
<p>Optional. If defined, the interval in seconds after calling the &quot;start&quot; method before the first invocation of the callback or method. Thereafter, the regular &quot;interval&quot; will be used. If not supplied, the first interval will be the same as the others.</p>
<p>Even if this value is zero, the first invocation will be made asynchronously, by the containing &quot;Loop&quot; object, and not synchronously by the &quot;start&quot; method itself.</p> <h3>reschedule =&gt; STRING</h3>
<p>Optional. Must be one of &quot;hard&quot;, &quot;skip&quot; or &quot;drift&quot;. Defines the algorithm used to reschedule the next invocation.</p>
<p>&quot;hard&quot; schedules each iteration at the fixed interval from the previous iteration's schedule time, ensuring a regular repeating event.</p>
<p>&quot;skip&quot; schedules similarly to &quot;hard&quot;, but skips over times that have already passed. This matters if the duration is particularly short and there's a possibility that times may be missed, or if the entire process is stopped and resumed by &quot;SIGSTOP&quot; or similar.</p>
<p>&quot;drift&quot; schedules each iteration at the fixed interval from the time that the previous iteration's event handler returns. This allows it to slowly drift over time and become desynchronised with other events of the same interval or multiples/fractions of it.</p>
<p>Once constructed, the timer object will need to be added to the &quot;Loop&quot; before it will work. It will also need to be started by the &quot;start&quot; method.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
