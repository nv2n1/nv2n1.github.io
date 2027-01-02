---
title: "Coro::Specific(3)"
name: "coro-specific"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-specific/"
description: "Coro::Specific – manage coroutine-specific variables."
---

<p>Coro::Specific – manage coroutine-specific variables.</p> <h2>SYNOPSIS</h2>
<pre><code> use Coro::Specific;
 my $ref = new Coro::Specific;
 $$ref = 5;
 print $$ref;</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used to create variables (or better: references to them) that are specific to the currently executing coroutine. This module does not automatically load the Coro module (so the overhead will be small when no coroutines are used).</p>
<p>A much faster method is to store extra keys into %$Coro::current - all you have to do is to make sure that the key is unique (e.g. by prefixing it with your module name). You can even store data there before loading the Coro module - when Coro is loaded, the keys stored in %$Coro::current are automatically attached to the coro thread executing the main program.</p>
<p>You don't have to load &quot;Coro::Specific&quot; manually, it will be loaded automatically when you &quot;use Coro&quot; and call the &quot;new&quot; constructor.</p>
<dl> 
<dt>new</dt> 
<dd>Create a new coroutine-specific scalar and return a reference to it. The scalar is guaranteed to be &quot;undef&quot;. Once such a scalar has been allocated you cannot deallocate it (yet), so allocate only when you must.</dd>
</dl> <h2>BUGS</h2>
<p>The actual coroutine specific values do not automatically get destroyed when the Coro::Specific object gets destroyed.</p> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
