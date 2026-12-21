---

title: "alarm(2)"
name: "alarm"
section: "2"
letter: "a"
url: "/docs/linux/man/2-alarm/"
description: "alarm – set an alarm clock for delivery of a signal"
---

<p>alarm – set an alarm clock for delivery of a signal</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
unsigned int alarm(unsigned int seconds);</code></pre><h2>DESCRIPTION</h2>
<p><b>alarm</b>() arranges for a <b>SIGALRM</b> signal to be delivered to the calling process in <i>seconds</i> seconds.</p>
<p>If <i>seconds</i> is zero, any pending alarm is canceled.</p>
<p>In any event any previously set <b>alarm</b>() is canceled.</p> <h2>RETURN VALUE</h2>
<p><b>alarm</b>() returns the number of seconds remaining until any previously scheduled alarm was due to be delivered, or zero if there was no previously scheduled alarm.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>4.3BSD, SVr4, POSIX.1-1988.</p> <h2>NOTES</h2>
<p><b>alarm</b>() and <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2) share the same timer; calls to one will interfere with use of the other.</p>
<p>Alarms created by <b>alarm</b>() are preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) and are not inherited by children created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2).</p>
<p><b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3) may be implemented using <b>SIGALRM</b>; mixing calls to <b>alarm</b>() and <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3) is a bad idea.</p>
<p>Scheduling delays can, as ever, cause the execution of the process to be delayed by an arbitrary amount of time.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-pause/">pause</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2), <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
