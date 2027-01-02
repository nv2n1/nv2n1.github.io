---
title: "Future::Mutex(3)"
name: "future-mutex"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-mutex/"
description: "\"Future::Mutex\" – mutual exclusion lock around code that returns Futures"
---

<p>&quot;Future::Mutex&quot; – mutual exclusion lock around code that returns Futures</p> <h2>SYNOPSIS</h2>
<pre><code>   use Future::Mutex;
   my $mutex = Future::Mutex-&gt;new;
   sub do_atomically
   {
      return $mutex-&gt;enter( sub {
         ...
         return $f;
      });
   }</code></pre><h2>DESCRIPTION</h2>
<p>Most Future-using code expects to run with some level of concurrency, using future instances to represent still-pending operations that will complete at some later time. There are occasions however, when this concurrency needs to be restricted - some operations that, once started, must not be interrupted until they are complete. Subsequent requests to perform the same operation while one is still outstanding must therefore be queued to wait until the first is finished. These situations call for a mutual-exclusion lock, or &quot;mutex&quot;.</p>
<p>A &quot;Future::Mutex&quot; instance provides one basic operation, which will execute a given block of code which returns a future, and itself returns a future to represent that. The mutex can be in one of two states; either unlocked or locked. While it is unlocked, requests to execute code are handled immediately. Once a block of code is invoked, the mutex is now considered to be locked, causing any subsequent requests to invoke code to be queued behind the first one, until it completes. Once the initial code indicates completion (by its returned future providing a result or failing), the next queued code is invoked.</p>
<p>An instance may also be a counting mutex if initialised with a count greater than one. In this case, it can keep multiple blocks outstanding up to that limit, with subsequent requests queued as before. This allows it to act as a concurrency-bounding limit around some operation that can run concurrently, but an application wishes to apply overall limits to stop it growing too much, such as communications with external services or executing other programs.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $mutex = Future::Mutex-&gt;new( count =&gt; $n );
</pre>
<p>Returns a new &quot;Future::Mutex&quot; instance. It is initially unlocked.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>count =&gt; INT</dt> 
<dd>Optional number to limit outstanding concurrency. Will default to 1 if not supplied.</dd>
</dl> <h2>METHODS</h2> <h3>enter</h3>
<pre>   $f = $mutex-&gt;enter( \&amp;code );
</pre>
<p>Returns a new &quot;Future&quot; that represents the eventual result of calling the code. If the mutex is currently unlocked, the code will be invoked immediately. If it is currently locked, the code will be queued waiting for the next time it becomes unlocked.</p>
<p>The code is invoked with no arguments, and is expected to return a &quot;Future&quot;. The eventual result of that future determines the result of the future that &quot;enter&quot; returned.</p> <h3>available</h3>
<pre>   $avail = $mutex-&gt;available;
</pre>
<p>Returns true if the mutex is currently unlocked, or false if it is locked.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
