---
title: "IO::Async::Timer::Absolute(3)"
name: "io-async-timer-absolute"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-timer-absolute/"
description: "\"IO::Async::Timer::Absolute\" – event callback at a fixed future time"
---

<p>&quot;IO::Async::Timer::Absolute&quot; – event callback at a fixed future time</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async::Timer::Absolute;
   use POSIX qw( mktime );
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my @time = gmtime;
   my $timer = IO::Async::Timer::Absolute-&gt;new(
      time =&gt; mktime( 0, 0, 0, $time[3]+1, $time[4], $time[5] ),
      on_expire =&gt; sub {
         print "It's midnight\n";
         $loop-&gt;stop;
      },
   );
   $loop-&gt;add( $timer );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Timer implements one-shot events at a fixed time in the future. The object waits for a given timestamp, and invokes its callback at that point in the future.</p>
<p>For a &quot;Timer&quot; object that waits for a delay relative to the time it is started, see instead IO::Async::Timer::Countdown.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_expire</h3>
<p>Invoked when the timer expires.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>on_expire =&gt; CODE</h3>
<p>CODE reference for the &quot;on_expire&quot; event.</p> <h3>time =&gt; NUM</h3>
<p>The epoch time at which the timer will expire.</p>
<p>Once constructed, the timer object will need to be added to the &quot;Loop&quot; before it will work.</p>
<p>Unlike other timers, it does not make sense to &quot;start&quot; this object, because its expiry time is absolute, and not relative to the time it is started.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
