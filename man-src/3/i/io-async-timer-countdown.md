---
title: "IO::Async::Timer::Countdown(3)"
name: "io-async-timer-countdown"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-timer-countdown/"
description: "\"IO::Async::Timer::Countdown\" – event callback after a fixed delay"
---

<p>&quot;IO::Async::Timer::Countdown&quot; – event callback after a fixed delay</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async::Timer::Countdown;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $timer = IO::Async::Timer::Countdown-&gt;new(
      delay =&gt; 10,
      on_expire =&gt; sub {
         print "Sorry, your time's up\n";
         $loop-&gt;stop;
      },
   );
   $timer-&gt;start;
   $loop-&gt;add( $timer );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Timer implements one-shot fixed delays. The object implements a countdown timer, which invokes its callback after the given period from when it was started. After it has expired the Timer may be started again, when it will wait the same period then invoke the callback again. A timer that is currently running may be stopped or reset.</p>
<p>For a &quot;Timer&quot; object that repeatedly runs a callback at regular intervals, see instead IO::Async::Timer::Periodic. For a &quot;Timer&quot; that invokes its callback at a fixed time in the future, see IO::Async::Timer::Absolute.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_expire</h3>
<p>Invoked when the timer expires.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>on_expire =&gt; CODE</h3>
<p>CODE reference for the &quot;on_expire&quot; event.</p> <h3>delay =&gt; NUM</h3>
<p>The delay in seconds after starting the timer until it expires. Cannot be changed if the timer is running. A timer with a zero delay expires &quot;immediately&quot;.</p> <h3>remove_on_expire =&gt; BOOL</h3>
<p>Optional. If true, remove this timer object from its parent notifier or containing loop when it expires. Defaults to false.</p>
<p>Once constructed, the timer object will need to be added to the &quot;Loop&quot; before it will work. It will also need to be started by the &quot;start&quot; method.</p> <h2>METHODS</h2> <h3>is_expired</h3>
<pre>   $expired = $timer-&gt;is_expired;
</pre>
<p>Returns true if the Timer has already expired.</p> <h3>reset</h3>
<pre>   $timer-&gt;reset;
</pre>
<p>If the timer is running, restart the countdown period from now. If the timer is not running, this method has no effect.</p> <h2>EXAMPLES</h2> <h3>Watchdog Timer</h3>
<p>Because the &quot;reset&quot; method restarts a running countdown timer back to its full period, it can be used to implement a watchdog timer. This is a timer which will not expire provided the method is called at least as often as it is configured. If the method fails to be called, the timer will eventually expire and run its callback.</p>
<p>For example, to expire an accepted connection after 30 seconds of inactivity:</p>

<pre>   ...
   on_accept =&gt; sub {
      my ( $newclient ) = @_;
      my $watchdog = IO::Async::Timer::Countdown-&gt;new(
         delay =&gt; 30,
         on_expire =&gt; sub {
            my $self = shift;
            my $stream = $self-&gt;parent;
            $stream-&gt;close;
         },
      );
      my $stream = IO::Async::Stream-&gt;new(
         handle =&gt; $newclient,
         on_read =&gt; sub {
            my ( $self, $buffref, $eof ) = @_;
            $watchdog-&gt;reset;
            ...
         },
         on_closed =&gt; sub {
            $watchdog-&gt;stop;
         },
      ) );
      $stream-&gt;add_child( $watchdog );
      $watchdog-&gt;start;
      $loop-&gt;add( $watchdog );
   }
</pre>
<p>Rather than setting up a lexical variable to store the Stream so that the Timer's &quot;on_expire&quot; closure can call &quot;close&quot; on it, the parent/child relationship between the two Notifier objects is used. At the time the Timer &quot;on_expire&quot; closure is invoked, it will have been added as a child notifier of the Stream; this means the Timer's &quot;parent&quot; method will return the Stream Notifier. This enables it to call &quot;close&quot; without needing to capture a lexical variable, which would create a cyclic reference.</p> <h3>Fixed-Delay Repeating Timer</h3>
<p>The &quot;on_expire&quot; event fires a fixed delay after the &quot;start&quot; method has begun the countdown. The &quot;start&quot; method can be invoked again at some point during the &quot;on_expire&quot; handling code, to create a timer that invokes its code regularly a fixed delay after the previous invocation has finished. This creates an arrangement similar to an IO::Async::Timer::Periodic, except that it will wait until the previous invocation has indicated it is finished, before starting the countdown for the next call.</p>

<pre>   my $timer = IO::Async::Timer::Countdown-&gt;new(
      delay =&gt; 60,
      on_expire =&gt; sub {
         my $self = shift;
         start_some_operation(
            on_complete =&gt; sub { $self-&gt;start },
         );
      },
   );
   $timer-&gt;start;
   $loop-&gt;add( $timer );
</pre>
<p>This example invokes the &quot;start_some_operation&quot; function 60 seconds after the previous iteration has indicated it has finished.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
