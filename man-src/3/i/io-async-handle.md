---
title: "IO::Async::Handle(3)"
name: "io-async-handle"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-handle/"
description: "\"IO::Async::Handle\" – event callbacks for a non-blocking file descriptor"
---

<p>&quot;IO::Async::Handle&quot; – event callbacks for a non-blocking file descriptor</p> <h2>SYNOPSIS</h2>
<p>This class is likely not to be used directly, because subclasses of it exist to handle more specific cases. Here is an example of how it would be used to watch a listening socket for new connections. In real code, it is likely that the "Loop-&gt;listen" method would be used instead.</p><pre><code>   use IO::Socket::INET;
   use IO::Async::Handle;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $socket = IO::Socket::INET-&gt;new( LocalPort =&gt; 1234, Listen =&gt; 1 );
   my $handle = IO::Async::Handle-&gt;new(
      handle =&gt; $socket,
      on_read_ready  =&gt; sub {
         my $new_client = $socket-&gt;accept; 
         ...
      },
   );
   $loop-&gt;add( $handle );</code></pre><p>For most other uses with sockets, pipes or other filehandles that carry a byte stream, the IO::Async::Stream class is likely to be more suitable. For non-stream sockets, see IO::Async::Socket.</p><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Notifier allows non-blocking IO on filehandles. It provides event handlers for when the filehandle is read- or write-ready.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_read_ready</h3>
<p>Invoked when the read handle becomes ready for reading.</p> <h3>on_write_ready</h3>
<p>Invoked when the write handle becomes ready for writing.</p> <h3>on_closed</h3>
<p>Optional. Invoked when the handle becomes closed.</p>
<p>This handler is invoked before the filehandles are closed and the Handle removed from its containing Loop. The &quot;loop&quot; will still return the containing Loop object.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>read_handle =&gt; IO</h3> <h3>write_handle =&gt; IO</h3>
<p>The reading and writing IO handles. Each must implement the &quot;fileno&quot; method. Primarily used for passing &quot;STDIN&quot; / &quot;STDOUT&quot;; see the SYNOPSIS section of IO::Async::Stream for an example.</p> <h3>handle =&gt; IO</h3>
<p>The IO handle for both reading and writing; instead of passing each separately as above. Must implement &quot;fileno&quot; method in way that &quot;IO::Handle&quot; does.</p> <h3>read_fileno =&gt; INT</h3> <h3>write_fileno =&gt; INT</h3>
<p>File descriptor numbers for reading and writing. If these are given as an alternative to &quot;read_handle&quot; or &quot;write_handle&quot; then a new &quot;IO::Handle&quot; instance will be constructed around each.</p> <h3>on_read_ready =&gt; CODE</h3> <h3>on_write_ready =&gt; CODE</h3> <h3>on_closed =&gt; CODE</h3>
<p>CODE references for event handlers.</p> <h3>want_readready =&gt; BOOL</h3> <h3>want_writeready =&gt; BOOL</h3>
<p>If present, enable or disable read- or write-ready notification as per the &quot;want_readready&quot; and &quot;want_writeready&quot; methods.</p>
<p>It is required that a matching &quot;on_read_ready&quot; or &quot;on_write_ready&quot; are available for any handle that is provided; either passed as a callback CODE reference or as an overridden the method. I.e. if only a &quot;read_handle&quot; is given, then &quot;on_write_ready&quot; can be absent. If &quot;handle&quot; is used as a shortcut, then both read and write-ready callbacks or methods are required.</p>
<p>If no IO handles are provided at construction time, the object is still created but will not yet be fully-functional as a Handle. IO handles can be assigned later using the &quot;set_handle&quot; or &quot;set_handles&quot; methods, or by &quot;configure&quot;. This may be useful when constructing an object to represent a network connection, before the <a href="/docs/linux/man/2-connect/">connect</a>(2) has actually been performed yet.</p> <h2>METHODS</h2>
<p>The following methods documented in &quot;await&quot; expressions return Future instances.</p> <h3>set_handle</h3>
<pre>   $handle-&gt;set_handles( %params );
</pre>
<p>Sets new reading or writing filehandles. Equivalent to calling the &quot;configure&quot; method with the same parameters.</p> <h3>set_handle</h3>
<pre>   $handle-&gt;set_handle( $fh );
</pre>
<p>Shortcut for</p>

<pre>   $handle-&gt;configure( handle =&gt; $fh );
</pre> <h3>close</h3>
<pre>   $handle-&gt;close;
</pre>
<p>This method calls &quot;close&quot; on the underlying IO handles. This method will then remove the handle from its containing loop.</p> <h3>close_read</h3> <h3>close_write</h3>
<pre>   $handle-&gt;close_read;
   $handle-&gt;close_write;
</pre>
<p>Closes the underlying read or write handle, and deconfigures it from the object. Neither of these methods will invoke the &quot;on_closed&quot; event, nor remove the object from the Loop if there is still one open handle in the object. Only when both handles are closed, will &quot;on_closed&quot; be fired, and the object removed.</p> <h3>new_close_future</h3>
<pre>   await $handle-&gt;new_close_future;
</pre>
<p>Returns a new IO::Async::Future object which will become done when the handle is closed. Cancelling the $future will remove this notification ability but will not otherwise affect the $handle.</p> <h3>read_handle</h3> <h3>write_handle</h3>
<pre>   $handle = $handle-&gt;read_handle;
   $handle = $handle-&gt;write_handle;
</pre>
<p>These accessors return the underlying IO handles.</p> <h3>read_fileno</h3> <h3>write_fileno</h3>
<pre>   $fileno = $handle-&gt;read_fileno;
   $fileno = $handle-&gt;write_fileno;
</pre>
<p>These accessors return the file descriptor numbers of the underlying IO handles.</p> <h3>want_readready</h3> <h3>want_writeready</h3>
<pre>   $value = $handle-&gt;want_readready;
   $oldvalue = $handle-&gt;want_readready( $newvalue );
   $value = $handle-&gt;want_writeready;
   $oldvalue = $handle-&gt;want_writeready( $newvalue );
</pre>
<p>These are the accessor for the &quot;want_readready&quot; and &quot;want_writeready&quot; properties, which define whether the object is interested in knowing about read- or write-readiness on the underlying file handle.</p> <h3>socket</h3>
<pre>   $handle-&gt;socket( $ai );
</pre>
<p>Convenient shortcut to creating a socket handle, as given by an addrinfo structure, and setting it as the read and write handle for the object.</p>
<p>$ai may be either a &quot;HASH&quot; or &quot;ARRAY&quot; reference of the same form as given to IO::Async::OS's &quot;extract_addrinfo&quot; method.</p>
<p>This method returns nothing if it succeeds, or throws an exception if it fails.</p> <h3>bind</h3>
<pre>   $handle = await $handle-&gt;bind( %args );
</pre>
<p>Performs a &quot;getaddrinfo&quot; resolver operation with the &quot;passive&quot; flag set, and then attempts to bind a socket handle of any of the return values.</p> <h3>bind (1 argument)</h3>
<pre>   $handle = await $handle-&gt;bind( $ai );
</pre>
<p>When invoked with a single argument, this method is a convenient shortcut to creating a socket handle and bind()ing it to the address as given by an addrinfo structure, and setting it as the read and write handle for the object.</p>
<p>$ai may be either a &quot;HASH&quot; or &quot;ARRAY&quot; reference of the same form as given to IO::Async::OS's &quot;extract_addrinfo&quot; method.</p>
<p>The returned future returns the handle object itself for convenience.</p> <h3>connect</h3>
<pre>   $handle = await $handle-&gt;connect( %args );
</pre>
<p>A convenient wrapper for calling the &quot;connect&quot; method on the underlying IO::Async::Loop object.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>IO::Handle - Supply object methods for I/O handles</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
