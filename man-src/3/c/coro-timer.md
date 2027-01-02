---
title: "Coro::Timer(3)"
name: "coro-timer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-timer/"
description: "Coro::Timer – timers and timeouts, independent of any event loop"
---

<p>Coro::Timer – timers and timeouts, independent of any event loop</p> <h2>SYNOPSIS</h2>
<pre><code> # This package is mostly obsoleted by Coro::AnyEvent.
 use Coro::Timer qw(timeout);
 # nothing exported by default</code></pre><h2>DESCRIPTION</h2>
<p>This package has been mostly obsoleted by Coro::AnyEvent, the only really useful function left in here is &quot;timeout&quot;.</p>
<dl> 
<dt>$flag = timeout $seconds</dt> 
<dd>This function will wake up the current coroutine after $seconds seconds and sets $flag to true (it is false initially). If $flag goes out of scope earlier then nothing happens. <p>This is used by Coro itself to implement the &quot;timed_down&quot;, &quot;timed_wait&quot; etc. primitives. It is used like this:</p>  <pre>   sub timed_wait {
      my $timeout = Coro::Timer::timeout 60;
      while (condition false) {
         Coro::schedule; # wait until woken up or timeout
         return 0 if $timeout; # timed out
      }
      return 1; # condition satisfied
   }
    </pre> </dd>
</dl> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
