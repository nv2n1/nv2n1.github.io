---
title: "Coro::Signal(3)"
name: "coro-signal"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-signal/"
description: "Coro::Signal – thread signals (binary semaphores)"
---

<p>Coro::Signal – thread signals (binary semaphores)</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro;
 my $sig = new Coro::Signal;
 $sig-&gt;wait; # wait for signal
 # ... some other "thread"
 $sig-&gt;send;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements signals/binary semaphores/condition variables (basically all the same thing). You can wait for a signal to occur or send it, in which case it will wake up one waiter, or it can be broadcast, waking up all waiters.</p>
<p>It is recommended not to mix &quot;send&quot; and &quot;broadcast&quot; calls on the same &quot;Coro::Signal&quot; without some deep thinking: while it should work as documented, it can easily confuse you :-&gt;</p>
<p>You don't have to load &quot;Coro::Signal&quot; manually, it will be loaded automatically when you &quot;use Coro&quot; and call the &quot;new&quot; constructor.</p>
<dl> 
<dt>$sig = new Coro::Signal;</dt> 
<dd>Create a new signal.</dd> 
<dt>$sig-&gt;wait</dt> 
<dd>Wait for the signal to occur (via either &quot;send&quot; or &quot;broadcast&quot;). Returns immediately if the signal has been sent before.</dd> 
<dt>$sig-&gt;wait ($callback)</dt> 
<dd>If you pass a callback argument to &quot;wait&quot;, it will not wait, but immediately return. The callback will be called under the same conditions as &quot;wait&quot; without arguments would continue the thrad. <p>The callback might wake up any number of threads, but is <i>NOT</i> allowed to block (switch to other threads).</p> </dd> 
<dt>$sig-&gt;send</dt> 
<dd>Send the signal, waking up <i>one</i> waiting process or remember the signal if no process is waiting.</dd> 
<dt>$sig-&gt;broadcast</dt> 
<dd>Send the signal, waking up <i>all</i> waiting process. If no process is waiting the signal is lost.</dd> 
<dt>$sig-&gt;awaited</dt> 
<dd>Return true when the signal is being awaited by some process.</dd>
</dl> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
