---
title: "IO::Async::Loop::Select(3)"
name: "io-async-loop-select"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-loop-select/"
description: "\"IO::Async::Loop::Select\" – use IO::Async with \"select(2)\""
---

<p>&quot;IO::Async::Loop::Select&quot; – use IO::Async with &quot;<a href="/docs/linux/man/2-select/">select</a>(2)&quot;</p> <h2>SYNOPSIS</h2>
<p>Normally an instance of this class would not be directly constructed by a program. It may however, be useful for runinng IO::Async with an existing program already using a "select" call.</p><pre><code>   use IO::Async::Loop::Select;
   my $loop = IO::Async::Loop::Select-&gt;new;
   $loop-&gt;add( ... );
   while(1) {
      my ( $rvec, $wvec, $evec ) = ('') x 3;
      my $timeout;
      $loop-&gt;pre_select( \$rvec, \$wvec, \$evec, \$timeout );
      ...
      my $ret = select( $rvec, $wvec, $evec, $timeout );
      ...
      $loop-&gt;post_select( $rvec, $evec, $wvec );
   }</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Loop uses the <a href="/docs/linux/man/2-select/">select</a>(2) syscall to perform read-ready and write-ready tests.</p>
<p>To integrate with an existing &quot;select&quot;-based event loop, a pair of methods &quot;pre_select&quot; and &quot;post_select&quot; can be called immediately before and after a &quot;select&quot; call. The relevant bits in the read-ready, write-ready and exceptional-state bitvectors are set by the &quot;pre_select&quot; method, and tested by the &quot;post_select&quot; method to pick which event callbacks to invoke.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $loop = IO::Async::Loop::Select-&gt;new;
</pre>
<p>This function returns a new instance of a &quot;IO::Async::Loop::Select&quot; object. It takes no special arguments.</p> <h2>METHODS</h2> <h3>pre_select</h3>
<pre>   $loop-&gt;pre_select( \$readvec, \$writevec, \$exceptvec, \$timeout );
</pre>
<p>This method prepares the bitvectors for a &quot;select&quot; call, setting the bits that the Loop is interested in. It will also adjust the $timeout value if appropriate, reducing it if the next event timeout the Loop requires is sooner than the current value.</p>
<dl> 
<dt>\$readvec</dt> 
 
<dt>\$writevec</dt> 
 
<dt>\$exceptvec</dt> 
<dd>Scalar references to the reading, writing and exception bitvectors</dd> 
<dt>\$timeout</dt> 
<dd>Scalar reference to the timeout value</dd>
</dl> <h3>post_select</h3>
<pre>   $loop-&gt;post_select( $readvec, $writevec, $exceptvec );
</pre>
<p>This method checks the returned bitvectors from a &quot;select&quot; call, and calls any of the callbacks that are appropriate.</p>
<dl> 
<dt>$readvec</dt> 
 
<dt>$writevec</dt> 
 
<dt>$exceptvec</dt> 
<dd>Scalars containing the read-ready, write-ready and exception bitvectors</dd>
</dl> <h3>loop_once</h3>
<pre>   $count = $loop-&gt;loop_once( $timeout );
</pre>
<p>This method calls the &quot;pre_select&quot; method to prepare the bitvectors for a &quot;select&quot; syscall, performs it, then calls &quot;post_select&quot; to process the result. It returns the total number of callbacks invoked by the &quot;post_select&quot; method, or &quot;undef&quot; if the underlying <a href="/docs/linux/man/2-select/">select</a>(2) syscall returned an error.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>IO::Select - OO interface to select system call</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
