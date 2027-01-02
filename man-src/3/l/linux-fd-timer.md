---
title: "Linux::FD::Timer(3)"
name: "linux-fd-timer"
section: "3"
letter: "l"
url: "/docs/linux/man/3-linux-fd-timer/"
description: "Linux::FD::Timer – Timer filehandles for Linux"
---

<p>Linux::FD::Timer – Timer filehandles for Linux</p> <h2>VERSION</h2>
<p>version 0.017</p> <h2>SYNOPSIS</h2>
<pre><code> use Linux::FD::Timer;
 my $fh = Linux::FD::Timer-&gt;new('monotonic', @flags);
 $fh-&gt;set_timeout(10, 10);
 while (1) {
     #do something..
     $fh-&gt;wait; #until the 10 seconds have passed.
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module creates and operates on a timer that delivers timer expiration notifications via a file descriptor. It provides an alternative to the use of Time::HiRes' setitimer or POSIX::RT::Timer, with the advantage that the file descriptor may easily be monitored by mechanisms such as select, poll, and epoll.</p> <h2>METHODS</h2> <h3>new($clockid)</h3>
<p>This creates a new timer object, and returns a file handle that refers to that timer. The clockid argument specifies the clock that is used to mark the progress of the timer, and must be either 'realtime' or 'monotonic'. &quot;realtime&quot; is a settable system-wide clock. &quot;monotonic&quot; is a non-settable clock that is not affected by discontinuous changes in the system clock (e.g., manual changes to system time). The current value of each of these clocks can be retrieved using POSIX::RT::Clock. @flags is an optional list of flags, currently limited to 'non-blocking' (requires Linux 2.6.27).</p> <h3><b>get_timeout()</b></h3>
<p>Get the timeout value. In list context, it also returns the interval value. Note that this value is always relative to the current time.</p> <h3>set_timeout(value, $interval = 0, $abs_time = 0)</h3>
<p>Set the timer and interval values. If $abstime is true, they are absolute values, otherwise they are relative to the current time. Returns the old value like &quot;get_time&quot; does.</p> <h3>receive</h3>
<p>If the timer has already expired one or more times since its settings were last modified using <b>settime()</b>, or since the last successful wait, then receive returns an unsigned 64-bit integer containing the number of expirations that have occurred. If not it either returns undef or it blocks (if the handle is blocking).</p> <h3>clocks</h3>
<p>This returns a list of all known clocks usable in a timerfd. Do note that some clocks may require superuser privileges.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;leont@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
