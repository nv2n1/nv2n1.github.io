---
title: "Coro::BDB(3)"
name: "coro-bdb"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro-bdb/"
description: "Coro::BDB – truly asynchronous bdb access"
---

<p>Coro::BDB – truly asynchronous bdb access</p> <h2>SYNOPSIS</h2>
<pre><code>   use Coro::BDB;
   use BDB;
   # can now use any of the bdb requests</code></pre><h2>DESCRIPTION</h2>
<p>This module is an AnyEvent user, you need to make sure that you use and run a supported event loop.</p>
<p>This module implements a thin wrapper around the BDB module: Each BDB request that could block and doesn't get passed a callback will normally block all coroutines. after loading this module, this will no longer be the case (it provides a suitable sync prepare callback).</p>
<p>It will also register an AnyEvent watcher as soon as AnyEvent chooses an event loop.</p>
<p>The AnyEvent watcher can be disabled by executing undef $Coro::BDB::WATCHER. Please notify the author of when and why you think this was necessary.</p>
<p>This module does not export anything (unlike Coro::AIO), as BDB already supports leaving out the callback. (Unfortunately, it ties a C context to each coroutine executing such a callback, so in the future, it might export more efficient wrappers).</p> <h2>SEE ALSO</h2>
<p>BDB of course.</p> <h2>AUTHOR/SUPPORT/CONTACT</h2>
<pre>   Marc A. Lehmann &lt;schmorp@schmorp.de&gt;
   http://software.schmorp.de/pkg/Coro.html
</pre>
