---
title: "APR::Pool(3)"
name: "apr-pool"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-pool/"
description: "APR::Pool – Perl API for APR pools"
---

<p>APR::Pool – Perl API for APR pools</p> <h2>Synopsis</h2>
<pre><code>  use APR::Pool ();
  
  my $sp = $r-&gt;pool-&gt;new;
  my $sp2 = APR::Pool-&gt;new;
  
  # $sp3 is a subpool of $sp,
  # which in turn is a subpool of $r-&gt;pool
  $sp3 = $sp-&gt;new;
  print '$r-&gt;pool is an ancestor of $sp3'
      if $r-&gt;pool-&gt;is_ancestor($sp3);
  # but sp2 is not a sub-pool of $r-&gt;pool
  print '$r-&gt;pool is not an ancestor of $sp2'
      unless $r-&gt;pool-&gt;is_ancestor($sp2);
  
  # $sp4 and $sp are the same pool (though you can't
  # compare the handle as variables)
  my $sp4 = $sp3-&gt;parent_get;
  
  # register a dummy cleanup function
  # that just prints the passed args
  $sp-&gt;cleanup_register(sub { print @{ $_[0] || [] } }, [1..3]);
  
  # tag the pool
  $sp-&gt;tag("My very best pool");
  
  # clear the pool
  $sp-&gt;clear();
  
  # destroy sub pool
  $sp2-&gt;destroy;</code></pre><h2>Description</h2>
<p>&quot;APR::Pool&quot; provides an access to APR pools, which are used for an easy memory management.</p>
<p>Different pools have different life scopes and therefore one doesn't need to free allocated memory explicitly, but instead it's done when the pool's life is getting to an end. For example a request pool is created at the beginning of a request and destroyed at the end of it, and all the memory allocated during the request processing using the request pool is freed at once at the end of the request.</p>
<p>Most of the time you will just pass various pool objects to the methods that require them. And you must understand the scoping of the pools, since if you pass a long lived server pool to a method that needs the memory only for a short scoped request, you are going to leak memory. A request pool should be used in such a case. And vice versa, if you need to allocate some memory for a scope longer than a single request, then a request pool is inappropriate, since when the request will be over, the memory will be freed and bad things may happen.</p>
<p>If you need to create a new pool, you can always do that via the new() method.</p> <h2>API</h2>
<p>&quot;APR::Pool&quot; provides the following functions and/or methods:</p> <h3>&quot;cleanup_register&quot;</h3>
<p>Register cleanup callback to run</p>

<pre>  $pool-&gt;cleanup_register($callback);
  $pool-&gt;cleanup_register($callback, $arg);
</pre>
<dl> 
<dt>obj: $pool ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool object to register the cleanup callback for</dd> 
<dt>arg1: $callback ( CODE ref or sub name )</dt> 
<dd>a cleanup callback CODE reference or just a name of the subroutine (fully qualified unless defined in the current package).</dd> 
<dt>opt arg2: $arg ( SCALAR )</dt> 
<dd>If this optional argument is passed, the $callback function will receive it as the first and only argument when executed. <p>To pass more than one argument, use an ARRAY or a HASH reference</p> </dd> 
<dt>ret: no return value</dt> 
 
<dt>excpt:</dt> 
<dd>If a registered callback dies or throws an exception $@ is stringified and passed to warn(). Usually, this results in printing it to the <i>error_log</i>. However, a $SIG{__WARN__} handler can be used to catch them.  <pre>  $pool-&gt;cleanup_register(sub {die &quot;message1\n&quot;});
  $pool-&gt;cleanup_register(sub {die &quot;message2\n&quot;});
  my @warnings;
  {
      local $SIG{__WARN__}=sub {push @warnings, @_};
      $pool-&gt;destroy;       # or simply undef $pool
  }
    </pre> <p>Both of the cleanups above are executed at the time &quot;$pool-&gt;destroy&quot; is called. @warnings contains &quot;message2\n&quot; and &quot;message1\n&quot; afterwards. &quot;$pool-&gt;destroy&quot; itself does not throw an exception. Any value of $@ is preserved.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>If there is more than one callback registered (when &quot;cleanup_register&quot; is called more than once on the same pool object), the last registered callback will be executed first (LIFO).</p>
<p>Examples:</p>
<p>No arguments, using anon sub as a cleanup callback:</p>

<pre>  $r-&gt;pool-&gt;cleanup_register(sub { warn &quot;running cleanup&quot; });
</pre>
<p>One or more arguments using a cleanup code reference:</p>

<pre>  $r-&gt;pool-&gt;cleanup_register(\&amp;cleanup, $r);
  $r-&gt;pool-&gt;cleanup_register(\&amp;cleanup, [$r, $foo]);
  sub cleanup {
      my @args = (@_ &amp;&amp; ref $_[0] eq ARRAY) ? @{ +shift } : shift;
      my $r = shift @args;
      warn &quot;cleaning up&quot;;
  }
</pre>
<p>No arguments, using a function name as a cleanup callback:</p>

<pre>  $r-&gt;pool-&gt;cleanup_register('foo');
</pre> <h3>&quot;clear&quot;</h3>
<p>Clear all memory in the pool and run all the registered cleanups. This also destroys all sub-pools.</p>

<pre>  $pool-&gt;clear();
</pre>
<dl> 
<dt>obj: $pool ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool to clear</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method differs from destroy() in that it is not freeing the previously allocated, but allows the pool to re-use it for the future memory allocations.</p> <h3>&quot;DESTROY&quot;</h3>
<p>&quot;DESTROY&quot; is an alias to &quot;destroy&quot;. It's there so that custom &quot;APR::Pool&quot; objects will get properly cleaned up, when the pool object goes out of scope. If you ever want to destroy an &quot;APR::Pool&quot; object before it goes out of scope, use &quot;destroy&quot;.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;destroy&quot;</h3>
<p>Destroy the pool.</p>

<pre>  $pool-&gt;destroy();
</pre>
<dl> 
<dt>obj: $pool ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool to destroy</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method takes a similar action to clear() and then frees all the memory.</p> <h3>&quot;is_ancestor&quot;</h3>
<p>Determine if pool a is an ancestor of pool b</p>

<pre>  $ret = $pool_a-&gt;is_ancestor($pool_b);
</pre>
<dl> 
<dt>obj: $pool_a ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool to search</dd> 
<dt>arg1: $pool_b ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool to search for</dd> 
<dt>ret: $ret ( integer )</dt> 
<dd>True if $pool_a is an ancestor of $pool_b.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example create a sub-pool of a given pool and check that the pool is an ancestor of that sub-pool:</p>

<pre>  use APR::Pool ();
  my $pp = $r-&gt;pool;
  my $sp = $pp-&gt;new();
  $pp-&gt;is_ancestor($sp) or die &quot;Don't mess with genes!&quot;;
</pre> <h3>&quot;new&quot;</h3>
<p>Create a new sub-pool</p>

<pre>  my $pool_child = $pool_parent-&gt;new;
  my $pool_child = APR::Pool-&gt;new;
</pre>
<dl> 
<dt>obj: $pool_parent ( &quot;APR::Pool object&quot; )</dt> 
<dd>The parent pool. <p>If you don't have a parent pool to create the sub-pool from, you can use this object method as a class method, in which case the sub-pool will be created from the global pool:</p>  <pre>  my $pool_child = APR::Pool-&gt;new;
    </pre> </dd> 
<dt>ret: $pool_child ( &quot;APR::Pool object&quot; )</dt> 
<dd>The child sub-pool</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;parent_get&quot;</h3>
<p>Get the parent pool</p>

<pre>  $parent_pool = $child_pool-&gt;parent_get();
</pre>
<dl> 
<dt>obj: $child_pool ( &quot;APR::Pool object&quot; )</dt> 
<dd>the child pool</dd> 
<dt>ret: $parent_pool ( &quot;APR::Pool object&quot; )</dt> 
<dd>the parent pool. &quot;undef&quot; if there is no parent pool (which is the case for the top-most global pool).</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Example: Calculate how big is the pool's ancestry:</p>

<pre>  use APR::Pool ();
  sub ancestry_count {
      my $child = shift;
      my $gen = 0;
      while (my $parent = $child-&gt;parent_get) {
          $gen++;
          $child = $parent;
      }
      return $gen;
  }
</pre> <h3>&quot;tag&quot;</h3>
<p>Tag a pool (give it a name)</p>

<pre>  $pool-&gt;tag($tag);
</pre>
<dl> 
<dt>obj: $pool ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool to tag</dd> 
<dt>arg1: $tag ( string )</dt> 
<dd>The tag (some unique string)</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Each pool can be tagged with a unique label. This can prove useful when doing low level apr_pool C tracing (when apr is compiled with &quot;-DAPR_POOL_DEBUG&quot;). It allows you to <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) for the tag you have set, to single out the traces relevant to you.</p>
<p>Though there is no way to get read the tag value, since APR doesn't provide such an accessor method.</p> <h2>Unsupported API</h2>
<p>&quot;APR::Pool&quot; also provides auto-generated Perl interface for a few other methods which aren't tested at the moment and therefore their API is a subject to change. These methods will be finalized later as a need arises. If you want to rely on any of the following methods please contact the the mod_perl development mailing list so we can help each other take the steps necessary to shift the method to an officially supported API.</p> <h3>&quot;cleanup_for_exec&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>
<p>Preparing for <b>exec()</b> --- close files, etc., but *don't* flush I/O buffers, *don't* wait for subprocesses, and *don't* free any memory. Run all of the child_cleanups, so that any unnecessary files are closed because we are about to exec a new program</p>
<dl> 
<dt>ret: no return value</dt> 
 
<dt>since: subject to change</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
