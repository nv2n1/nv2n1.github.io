---
title: "Linux::FD::Event(3)"
name: "linux-fd-event"
section: "3"
letter: "l"
url: "/docs/linux/man/3-linux-fd-event/"
description: "Linux::FD::Event – Event filehandles for Linux"
---

<p>Linux::FD::Event – Event filehandles for Linux</p> <h2>VERSION</h2>
<p>version 0.017</p> <h2>SYNOPSIS</h2>
<pre><code> use Linux::FD::Event;
 
 my $foo = Linux::FD::Event-&gt;new(42);
 if (fork) {
     say $foo-&gt;get while sleep 1
 }
 else {
     $foo-&gt;add($_) while &lt;&gt;;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This creates an eventfd object that can be used as an event wait/notify mechanism by userspace applications, and by the kernel to notify userspace applications of events. The object contains an unsigned 64-bit integer counter that is maintained by the kernel. It has two modes, default and semaphore, that differ only in &quot;get&quot; behavior as described below.</p> <h2>METHODS</h2> <h3>new($initial_value, @flags)</h3>
<p>This creates a new eventfd filehandler. The counter is initialized with the value specified in the argument $initial_value. @flags is an optional list of flags, currently limited to 'non-blocking' (requires Linux 2.6.27), and 'semaphore' (requires Linux 2.6.30).</p> <h3><b>get()</b></h3>
<p>If the eventfd counter has a non-zero value, and 'semaphore' is not set, then a &quot;get&quot; returns 64 bit unsigned integer containing that value, and the counter's value is reset to zero. If 'semaphore' is set, it decrements the counter by one and returns one. In either case, if the counter is zero at the time of the &quot;get&quot;, then the call either blocks until the counter becomes non-zero, or fails with the error EAGAIN if the file handle has been made non-blocking.</p> <h3>add($value)</h3>
<p>A &quot;add&quot; call adds the 64 bit unsigned integer value $value to the counter. The maximum value that may be stored in the counter is the largest unsigned 64-bit value minus 1 (i.e., 0xfffffffffffffffe). If the addition would cause the counter's value to exceed the maximum, then the &quot;add&quot; either blocks until a &quot;get&quot; is performed on the file descriptor, or fails with the error EAGAIN if the file descriptor has been made non-blocking. A &quot;add&quot; will fail with the error EINVAL if an attempt is made to write the value 0xffffffffffffffff.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;leont@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
