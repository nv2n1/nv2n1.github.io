---
title: "SDL::Time(3)"
name: "sdl-time"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-time/"
description: "SDL::Time – An SDL Perl extension for managing timers"
---

<p>SDL::Time – An SDL Perl extension for managing timers</p> <h2>CATEGORY</h2>
<p>Core</p> <h2>SYNOPSIS</h2>
<pre><code> use warnings;
 use strict;
 
 use threads;
 use threads::shared;
 use SDL::Time;
 package foo;
 use SDL ':all';
 SDL::init(SDL_INIT_TIMER);
 my $tick :shared = 0;
 sub ticker { $tick++; warn $tick; return 100; }
 package main;
 my $id = SDL::Time::add_timer(100, 'foo::ticker');
 sleep(2);
 SDL::Time::remove_timer($id);</code></pre><h2>METHODS</h2> <h3>add_timer</h3>
<pre> my $id = SDL::Timer::add_timer( $ms_interval, $callback );
</pre>
<p>This runs in a separate thread and a cloned Perl thread. &quot;threads&quot; and &quot;threads::shared&quot; must be used to share any variables the timer uses.</p>
<p>The $callback function, specified with a string of the function's name, will be called after the milliseconds of $interval have elapsed. The actual delay may be longer than specified depending on the underlying OS. The callback function is passed the current timer interval as well as the $interval parameter and should return the next timer interval. If the return value from the callback is 0, the timer is cancelled; otherwise, the timer will continue to run.</p>
<p>The timer callback function may run in a different thread to your main program, so it shouldn't call any functions from within itself. You may call SDL::push_event, however.</p>
<p>&quot;SDL::Time::add_timer&quot; returns the identifier value of the generated timer or undef on error.</p>
<p><b>Note:</b> You must initialize (&quot;SDL::init&quot;) the timer subsystem to use this function.</p> <h3>remove_timer</h3>
<pre> SDL::Timer::remove_timer( $id );
</pre>
<p>The other way to cancel a timer is to use &quot;SDL::Time::remove_timer&quot; on the $id of a timer. This ID is the return value of the &quot;SDL::Time::add_timer&quot; function.</p>
<p>&quot;SDL::Time::remove_timer&quot; returns 0 on success or -1 on error.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
