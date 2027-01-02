---
title: "IO::Async::Test(3)"
name: "io-async-test"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-test/"
description: "\"IO::Async::Test\" – utility functions for use in test scripts"
---

<p>&quot;IO::Async::Test&quot; – utility functions for use in test scripts</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test2::V0;
   use Future::AsyncAwait;
   use IO::Async::Test;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   testing_loop( $loop );
   my $result;
   $loop-&gt;do_something( 
      some =&gt; args,
      on_done =&gt; sub {
         $result = the_outcome;
      }
   );
   wait_for { defined $result };
   is( $result, what_we_expected, 'The event happened' );
   ...
   my $buffer = "";
   my $handle = IO::Handle-&gt; ...
   wait_for_stream { length $buffer &gt;= 10 } $handle =&gt; $buffer;
   is( substr( $buffer, 0, 10, "" ), "0123456789", 'Buffer was correct' );
   my $result = await wait_for_future( $stream-&gt;read_until( "\n" ) );
   done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides utility functions that may be useful when writing test scripts for code which uses IO::Async (as well as being used in the IO::Async test scripts themselves).</p>
<p>Test scripts are often synchronous by nature; they are a linear sequence of actions to perform, interspersed with assertions which check for given conditions. This goes against the very nature of IO::Async which, being an asynchronisation framework, does not provide a linear stepped way of working.</p>
<p>In order to write a test, the &quot;wait_for&quot; function provides a way of synchronising the code, so that a given condition is known to hold, which would typically signify that some event has occurred, the outcome of which can now be tested using the usual testing primitives.</p>
<p>Because the primary purpose of IO::Async is to provide IO operations on filehandles, a great many tests will likely be based around connected pipes or socket handles. The &quot;wait_for_stream&quot; function provides a convenient way to wait for some content to be written through such a connected stream.</p> <h2>FUNCTIONS</h2> <h3>testing_loop</h3>
<pre>   testing_loop( $loop );
</pre>
<p>Set the IO::Async::Loop object which the &quot;wait_for&quot; function will loop on.</p> <h3>wait_for</h3>
<pre>   wait_for { COND } OPTS;
</pre>
<p>Repeatedly call the &quot;loop_once&quot; method on the underlying loop (given to the &quot;testing_loop&quot; function), until the given condition function callback returns true.</p>
<p>To guard against stalled scripts, if the loop indicates a timeout for (a default of) 10 consequentive seconds, then an error is thrown.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>timeout =&gt; NUM</dt> 
<dd>The time in seconds to wait before giving up the test as being stalled. Defaults to 10 seconds.</dd>
</dl> <h3>wait_for_stream</h3>
<pre>   wait_for_stream { COND } $handle, $buffer;
</pre>
<p>As &quot;wait_for&quot;, but will also watch the given IO handle for readability, and whenever it is readable will read bytes in from it into the given buffer. The buffer is NOT initialised when the function is entered, in case data remains from a previous call.</p>
<p>$buffer can also be a CODE reference, in which case it will be invoked being passed data read from the handle, whenever it is readable.</p> <h3>wait_for_future</h3>
<pre>   $future = wait_for_future $future;
</pre>
<p><i>Since version 0.68.</i></p>
<p>A handy wrapper around using &quot;wait_for&quot; to wait for a Future to become ready. The future instance itself is returned, allowing neater code.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
