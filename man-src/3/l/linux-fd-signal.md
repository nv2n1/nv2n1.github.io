---
title: "Linux::FD::Signal(3)"
name: "linux-fd-signal"
section: "3"
letter: "l"
url: "/docs/linux/man/3-linux-fd-signal/"
description: "Linux::FD::Signal – Signal filehandles for Linux"
---

<p>Linux::FD::Signal – Signal filehandles for Linux</p> <h2>VERSION</h2>
<p>version 0.017</p> <h2>SYNOPSIS</h2>
<pre><code> use Linux::FD::Signal;
 
 my $fh = Linux::FD::Signal-&gt;new($sigset, @flags);</code></pre><h2>DESCRIPTION</h2>
<p>This module creates a filehandle that can be used to accept signals targetted at the caller, similar but not identical to Signal::Pipe. It provides an alternative to conventional signal handlers or &quot;sigwaitinfo&quot;, with the advantage that the file descriptor may easily be monitored by mechanisms such as &quot;select&quot;, &quot;poll&quot;, and &quot;epoll&quot;.</p> <h2>METHODS</h2> <h3>new($sigmask)</h3>
<p>The $sigmask argument specifies the set of signals that the caller wishes to accept via the file descriptor. This should either be a signal name(without the &quot;SIG&quot; prefix) or a POSIX::SigSet object. Normally, the set of signals to be received via the file descriptor should be blocked to prevent the signals being handled according to their default dispositions. It is not possible to receive SIGKILL or SIGSTOP signals via a signalfd file descriptor; these signals are silently ignored if specified in $sigmask. @flags is an optional list of flags, currently limited to 'non-blocking' (requires Linux 2.6.27).</p> <h3>set_mask($sigmask)</h3>
<p>Sets the signal mask to a new value. Its argument works exactly the same as &quot;new&quot;'s</p> <h3><b>receive()</b></h3>
<p>If one or more of the signals specified in mask is pending for the process, then it returns the information of one signalfd_siginfo structures (see below) that describe the signals.</p>
<p>As a consequence of the receive, the signals are consumed, so that they are no longer pending for the process (i.e., will not be caught by signal handlers, and cannot be accepted using sigwaitinfo).</p>
<p>If none of the signals in mask is pending for the process, then the receive either blocks until one of the signals in mask is generated for the process, or fails with the error &quot;EAGAIN&quot; if the file descriptor has been made non-blocking.</p>
<p>The information is returned as a hashref with the following keys: &quot;signo&quot;, &quot;errno&quot;, &quot;code&quot;, &quot;pid&quot;, &quot;uid&quot;, &quot;fd&quot;, &quot;tid&quot;, &quot;band&quot;, &quot;overrun&quot;, &quot;trapno&quot;, &quot;status&quot;, &quot;int&quot;, &quot;ptr&quot;, &quot;utime&quot;, &quot;stime&quot;, &quot;address&quot;. All of these are returned as integers. Some of them are only useful in certain circumstances, others may not be useful from perl at all.</p> <h2>SEE ALSO</h2>
<p>Signal::Mask</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;leont@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
