---
title: "Future::IO(3)"
name: "future-io"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-io/"
description: "\"Future::IO\" – Future-returning IO methods"
---

<p>&quot;Future::IO&quot; – Future-returning IO methods</p> <h2>SYNOPSIS</h2>
<pre><code>   use Future::IO;
   my $delay = Future::IO-&gt;sleep( 5 );
   # $delay will become done in 5 seconds time
   my $input = Future::IO-&gt;sysread( \*STDIN, 4096 );
   # $input will yield some input from the STDIN IO handle</code></pre><h2>DESCRIPTION</h2>
<p>This package provides a few basic methods that behave similarly to the same-named core perl functions relating to IO operations, but yield their results asynchronously via Future instances.</p>
<p>This is provided primarily as a decoupling mechanism, to allow modules to be written that perform IO in an asynchronous manner to depend directly on this, while allowing asynchronous event systems to provide an implementation of these operations.</p> <h3>Default Implementation</h3>
<p>If the &quot;override_impl&quot; method is not invoked, a default implementation of these operations is provided. This implementation allows a single queue of &quot;sysread&quot; or &quot;syswrite&quot; calls on a single filehandle only, combined with &quot;sleep&quot; calls. It does not support &quot;waitpid&quot;.</p>
<p>It is provided for the simple cases where modules only need one filehandle (most likely a single network socket or hardware device handle), allowing such modules to work without needing a better event system.</p>
<p>If there are both read/write and &quot;sleep&quot; futures pending, the implementation will use select() to wait for either. This may be problematic on MSWin32, depending on what type of filehandle is involved.</p>
<p>If select() is not being used then the default implementation will temporarily set filehandles into blocking mode (by switching off the &quot;O_NONBLOCK&quot; flag) while performing IO on them.</p>
<p>For cases where multiple filehandles are required, or for doing more involved IO operations, a real implementation based on an actual event loop should be provided. The following are known to exist; CPAN may provide others:</p>
<ul> <li>Future::IO::Impl::Glib</li> <li>Future::IO::Impl::IOAsync</li> <li>Future::IO::Impl::UV</li>
</ul> <h3>Unit Testing</h3>
<p>The replaceable implementation is also useful for writing unit test scripts. If the implementation is set to an instance of some sort of test fixture or mocking object, a unit test can check that the appropriate IO operations happen as part of the test.</p>
<p>A testing module which does this is provided by Test::Future::IO.</p> <h2>METHODS</h2> <h3>accept</h3>
<pre>   $socketfh = await Future::IO-&gt;accept( $fh );
</pre>
<p><i>Since version 0.11.</i></p>
<p>Returns a Future that will become done when a new connection has been accepted on the given filehandle, which should represent a listen-mode socket. The returned future will yield the newly-accepted client socket filehandle.</p> <h3>alarm</h3>
<pre>   await Future::IO-&gt;alarm( $epoch );
</pre>
<p><i>Since version 0.08.</i></p>
<p>Returns a Future that will become done at a fixed point in the future, given as an epoch timestamp (such as returned by time()). This value may be fractional.</p> <h3>connect</h3>
<pre>   await Future::IO-&gt;connect( $fh, $name );
</pre>
<p><i>Since version 0.11.</i></p>
<p>Returns a Future that will become done when a connect() has succeeded on the given filehandle to the given sockname address.</p> <h3>sleep</h3>
<pre>   await Future::IO-&gt;sleep( $secs );
</pre>
<p>Returns a Future that will become done a fixed delay from now, given in seconds. This value may be fractional.</p> <h3>sysread</h3>
<pre>   $bytes = await Future::IO-&gt;sysread( $fh, $length );
</pre>
<p>Returns a Future that will become done when at least one byte can be read from the given filehandle. It may return up to $length bytes. On EOF, the returned future will yield an empty list (or &quot;undef&quot; in scalar context). On any error (other than &quot;EAGAIN&quot; / &quot;EWOULDBLOCK&quot; which are ignored), the future fails with a suitable error message.</p>
<p>Note specifically this may perform only a single sysread() call, and thus is not guaranteed to actually return the full length.</p> <h3>sysread_exactly</h3>
<pre>   $bytes = await Future::IO-&gt;sysread_exactly( $fh, $length );
</pre>
<p><i>Since version 0.03.</i></p>
<p>Returns a Future that will become done when exactly the given number of bytes have been read from the given filehandle. It returns exactly $length bytes. On EOF, the returned future will yield an empty list (or &quot;undef&quot; in scalar context), even if fewer bytes have already been obtained. These bytes will be lost. On any error (other than &quot;EAGAIN&quot; / &quot;EWOULDBLOCK&quot; which are ignored), the future fails with a suitable error message.</p>
<p>This may make more than one sysread() call.</p> <h3>sysread_until_eof</h3>
<pre>   $f = Future::IO-&gt;sysread_until_eof( $fh );
</pre>
<p><i>Since version 0.12.</i></p>
<p>Returns a Future that will become done when the given filehandle reaches the EOF condition. The returned future will yield all of the bytes read up until that point.</p> <h3>syswrite</h3>
<pre>   $written_len = await Future::IO-&gt;syswrite( $fh, $bytes );
</pre>
<p><i>Since version 0.04.</i></p>
<p>Returns a Future that will become done when at least one byte has been written to the given filehandle. It may write up to all of the bytes. On any error (other than &quot;EAGAIN&quot; / &quot;EWOULDBLOCK&quot; which are ignored) the future fails with a suitable error message.</p>
<p>Note specifically this may perform only a single syswrite() call, and thus is not guaranteed to actually return the full length.</p> <h3>syswrite_exactly</h3>
<pre>   $written_len = await Future::IO-&gt;syswrite_exactly( $fh, $bytes );
</pre>
<p><i>Since version 0.04.</i></p>
<p>Returns a Future that will become done when exactly the given bytes have been written to the given filehandle. On any error (other than &quot;EAGAIN&quot; / &quot;EWOULDBLOCK&quot; which are ignored) the future fails with a suitable error message.</p>
<p>This may make more than one syswrite() call.</p> <h3>waitpid</h3>
<pre>   $wstatus = await Future::IO-&gt;waitpid( $pid );
</pre>
<p><i>Since version 0.09.</i></p>
<p>Returns a Future that will become done when the given child process terminates. The future will yield the wait status of the child process. This can be inspected by the usual bitshifting operations as per $?:</p>

<pre>   if( my $termsig = ($wstatus &amp; 0x7f) ) {
      say &quot;Terminated with signal $termsig&quot;;
   }
   else {
      my $exitcode = ($wstatus &gt;&gt; 8);
      say &quot;Terminated with exit code $exitcode&quot;;
   }
</pre> <h3>override_impl</h3>
<pre>   Future::IO-&gt;override_impl( $impl );
</pre>
<p>Sets a new implementation for &quot;Future::IO&quot;, replacing the minimal default internal implementation. This can either be a package name or an object instance reference, but must provide the methods named above.</p>
<p>This method is intended to be called by event loops and other similar places, to provide a better integration. Another way, which doesn't involve directly depending on &quot;Future::IO&quot; or loading it, is to use the $IMPL variable; see below.</p>
<p>Can only be called once, and only if the default implementation is not in use, therefore a module that wishes to override this ought to invoke it as soon as possible on program startup, before any of the main &quot;Future::IO&quot; methods may have been called.</p> <h3>load_impl</h3>
<pre>   Future::IO-&gt;load_impl( @names );
</pre>
<p><i>Since version 0.16.</i></p>
<p>Given a list of possible implementation module names, iterates through them attempting to load each one until a suitable module is found. Any errors encountered while loading each are ignored. If no module is found to be suitable, an exception is thrown that likely aborts the program.</p>
<p>@names should contain a list of Perl module names (which likely live in the &quot;Future::IO::Impl::*&quot; prefix). If any name does not contain a &quot;::&quot; separator, it will have that prefix applied to it. This allows a conveniently short list; e.g.</p>

<pre>   Future::IO-&gt;load_impl( qw( UV Glib IOAsync ) );
</pre>
<p>This method is intended to be called once, at startup, by the main containing program. Since it sets the implementation, it would generally be considered inappropriate to invoke this method from some additional module that might be loaded by a containing program.</p> <h3>HAVE_MULTIPLE_FILEHANDLES</h3>
<pre>   $has = Future::IO-&gt;HAVE_MULTIPLE_FILEHANDLES;
</pre>
<p><i>Since version 0.11.</i></p>
<p>Returns true if the underlying IO implementation actually supports multiple filehandles. Most real support modules will return true here, but this returns false for the internal minimal implementation.</p> <h3>await</h3>
<pre>   $f = $f-&gt;await;
</pre>
<p><i>Since version 0.07.</i></p>
<p>Blocks until this future is ready (either by success or failure). Does not throw an exception if failed.</p> <h2>THE $IMPL VARIABLE</h2>
<p><i>Since version 0.02.</i></p>
<p>As an alternative to setting an implementation by using override_impl, a package variable is also available that allows modules such as event systems to opportunistically provide an implementation without needing to depend on the module, or loading it &quot;require&quot;. Simply directly set that package variable to the name of an implementing package or an object instance.</p>
<p>Additionally, implementors may use a name within the &quot;Future::IO::Impl::&quot; namespace, suffixed by the name of their event system.</p>
<p>For example, something like the following code arrangement is recommended.</p>

<pre>   package Future::IO::Impl::BananaLoop;
   {
      no warnings 'once';
      ( $Future::IO::IMPL //= __PACKAGE__ ) eq __PACKAGE__ or
         warn &quot;Unable to set Future::IO implementation to &quot; . __PACKAGE__ .
            &quot; as it is already $Future::IO::IMPL\n&quot;;
   }
   sub sleep
   {
      ...
   }
   sub sysread
   {
      ...
   }
   sub syswrite
   {
      ...
   }
   sub waitpid
   {
      ...
   }
</pre>
<p>Optionally, you can also implement &quot;sysread_exactly&quot; and &quot;syswrite_exactly&quot;:</p>

<pre>   sub sysread_exactly
   {
      ...
   }
   sub syswrite_exactly
   {
      ...
   }
</pre>
<p>If not, they will be emulated by &quot;Future::IO&quot; itself, making multiple calls to the non-&quot;_exactly&quot; versions.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
