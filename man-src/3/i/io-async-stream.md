---
title: "IO::Async::Stream(3)"
name: "io-async-stream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-stream/"
description: "\"IO::Async::Stream\" – event callbacks and write bufering for a stream filehandle"
---

<p>&quot;IO::Async::Stream&quot; – event callbacks and write bufering for a stream filehandle</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async::Stream;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $stream = IO::Async::Stream-&gt;new(
      read_handle  =&gt; \*STDIN,
      write_handle =&gt; \*STDOUT,
      on_read =&gt; sub {
         my ( $self, $buffref, $eof ) = @_;
         while( $$buffref =~ s/^(.*\n)// ) {
            print "Received a line $1";
         }
         if( $eof ) {
            print "EOF; last partial line is $$buffref\n";
         }
         return 0;
      }
   );
   $loop-&gt;add( $stream );
   $stream-&gt;write( "An initial line here\n" );</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Handle contains a filehandle that represents a byte-stream. It provides buffering for both incoming and outgoing data. It invokes the &quot;on_read&quot; handler when new data is read from the filehandle. Data may be written to the filehandle by calling the &quot;write&quot; method.</p>
<p>This class is suitable for any kind of filehandle that provides a possibly-bidirectional reliable byte stream, such as a pipe, TTY, or &quot;SOCK_STREAM&quot; socket (such as TCP or a byte-oriented UNIX local socket). For datagram or raw message-based sockets (such as UDP) see instead IO::Async::Socket.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>$ret = on_read \$buffer, $eof</h3>
<p>Invoked when more data is available in the internal receiving buffer.</p>
<p>The first argument is a reference to a plain perl string. The code should inspect and remove any data it likes, but is not required to remove all, or indeed any of the data. Any data remaining in the buffer will be preserved for the next call, the next time more data is received from the handle.</p>
<p>In this way, it is easy to implement code that reads records of some form when completed, but ignores partially-received records, until all the data is present. If the handler wishes to be immediately invoke a second time, to have another attempt at consuming more content, it should return 1. Otherwise, it should return 0, and the handler will next be invoked when more data has arrived from the underlying read handle and appended to the buffer. This makes it easy to implement code that handles multiple incoming records at the same time. Alternatively, if the handler function already attempts to consume as much as possible from the buffer, it will have no need to return 1 at all. See the examples at the end of this documentation for more detail.</p>
<p>The second argument is a scalar indicating whether the stream has reported an end-of-file (EOF) condition. A reference to the buffer is passed to the handler in the usual way, so it may inspect data contained in it. Once the handler returns a false value, it will not be called again, as the handle is now at EOF and no more data can arrive.</p>
<p>The &quot;on_read&quot; code may also dynamically replace itself with a new callback by returning a CODE reference instead of 0 or 1. The original callback or method that the object first started with may be restored by returning &quot;undef&quot;. Whenever the callback is changed in this way, the new code is called again; even if the read buffer is currently empty. See the examples at the end of this documentation for more detail.</p>
<p>The &quot;push_on_read&quot; method can be used to insert new, temporary handlers that take precedence over the global &quot;on_read&quot; handler. This event is only used if there are no further pending handlers created by &quot;push_on_read&quot;.</p> <h3>on_read_eof</h3>
<p>Optional. Invoked when the read handle indicates an end-of-file (EOF) condition. If there is any data in the buffer still to be processed, the &quot;on_read&quot; event will be invoked first, before this one.</p> <h3>on_write_eof</h3>
<p>Optional. Invoked when the write handle indicates an end-of-file (EOF) condition. Note that this condition can only be detected after a &quot;write&quot; syscall returns the &quot;EPIPE&quot; error. If there is no data pending to be written then it will not be detected yet.</p> <h3>on_read_error $errno</h3>
<p>Optional. Invoked when the &quot;sysread&quot; method on the read handle fails.</p> <h3>on_write_error $errno</h3>
<p>Optional. Invoked when the &quot;syswrite&quot; method on the write handle fails.</p>
<p>The &quot;on_read_error&quot; and &quot;on_write_error&quot; handlers are passed the value of $! at the time the error occurred. (The $! variable itself, by its nature, may have changed from the original error by the time this handler runs so it should always use the value passed in).</p>
<p>If an error occurs when the corresponding error callback is not supplied, and there is not a handler for it, then the &quot;close&quot; method is called instead.</p> <h3>on_read_high_watermark $length</h3> <h3>on_read_low_watermark $length</h3>
<p>Optional. Invoked when the read buffer grows larger than the high watermark or smaller than the low watermark respectively. These are edge-triggered events; they will only be triggered once per crossing, not continuously while the buffer remains above or below the given limit.</p>
<p>If these event handlers are not defined, the default behaviour is to disable read-ready notifications if the read buffer grows larger than the high watermark (so as to avoid it growing arbitrarily if nothing is consuming it), and re-enable notifications again once something has read enough to cause it to drop. If these events are overridden, the overriding code will have to perform this behaviour if required, by using</p>

<pre>   $self-&gt;want_readready_for_read(...);
</pre> <h3>on_outgoing_empty</h3>
<p>Optional. Invoked when the writing data buffer becomes empty.</p> <h3>on_writeable_start</h3> <h3>on_writeable_stop</h3>
<p>Optional. These two events inform when the filehandle becomes writeable, and when it stops being writeable. &quot;on_writeable_start&quot; is invoked by the &quot;on_write_ready&quot; event if previously it was known to be not writeable. &quot;on_writeable_stop&quot; is invoked after a &quot;syswrite&quot; operation fails with &quot;EAGAIN&quot; or &quot;EWOULDBLOCK&quot;. These two events track the writeability state, and ensure that only state change cause events to be invoked. A stream starts off being presumed writeable, so the first of these events to be observed will be &quot;on_writeable_stop&quot;.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>read_handle =&gt; IO</h3>
<p>The IO handle to read from. Must implement &quot;fileno&quot; and &quot;sysread&quot; methods.</p> <h3>write_handle =&gt; IO</h3>
<p>The IO handle to write to. Must implement &quot;fileno&quot; and &quot;syswrite&quot; methods.</p> <h3>handle =&gt; IO</h3>
<p>Shortcut to specifying the same IO handle for both of the above.</p> <h3>on_read =&gt; CODE</h3> <h3>on_read_error =&gt; CODE</h3> <h3>on_outgoing_empty =&gt; CODE</h3> <h3>on_write_error =&gt; CODE</h3> <h3>on_writeable_start =&gt; CODE</h3> <h3>on_writeable_stop =&gt; CODE</h3>
<p>CODE references for event handlers.</p> <h3>autoflush =&gt; BOOL</h3>
<p>Optional. If true, the &quot;write&quot; method will attempt to write data to the operating system immediately, without waiting for the loop to indicate the filehandle is write-ready. This is useful, for example, on streams that should contain up-to-date logging or console information.</p>
<p>It currently defaults to false for any file handle, but future versions of IO::Async may enable this by default on STDOUT and STDERR.</p> <h3>read_len =&gt; INT</h3>
<p>Optional. Sets the buffer size for &quot;read&quot; calls. Defaults to 8 KiBytes.</p> <h3>read_all =&gt; BOOL</h3>
<p>Optional. If true, attempt to read as much data from the kernel as possible when the handle becomes readable. By default this is turned off, meaning at most one fixed-size buffer is read. If there is still more data in the kernel's buffer, the handle will still be readable, and will be read from again.</p>
<p>This behaviour allows multiple streams and sockets to be multiplexed simultaneously, meaning that a large bulk transfer on one cannot starve other filehandles of processing time. Turning this option on may improve bulk data transfer rate, at the risk of delaying or stalling processing on other filehandles.</p> <h3>write_len =&gt; INT</h3>
<p>Optional. Sets the buffer size for &quot;write&quot; calls. Defaults to 8 KiBytes.</p> <h3>write_all =&gt; BOOL</h3>
<p>Optional. Analogous to the &quot;read_all&quot; option, but for writing. When &quot;autoflush&quot; is enabled, this option only affects deferred writing if the initial attempt failed due to buffer space.</p> <h3>read_high_watermark =&gt; INT</h3> <h3>read_low_watermark =&gt; INT</h3>
<p>Optional. If defined, gives a way to implement flow control or other behaviours that depend on the size of Stream's read buffer.</p>
<p>If after more data is read from the underlying filehandle the read buffer is now larger than the high watermark, the &quot;on_read_high_watermark&quot; event is triggered (which, by default, will disable read-ready notifications and pause reading from the filehandle).</p>
<p>If after data is consumed by an &quot;on_read&quot; handler the read buffer is now smaller than the low watermark, the &quot;on_read_low_watermark&quot; event is triggered (which, by default, will re-enable read-ready notifications and resume reading from the filehandle). For to be possible, the read handler would have to be one added by the &quot;push_on_read&quot; method or one of the Future-returning &quot;read_*&quot; methods.</p>
<p>By default these options are not defined, so this behaviour will not happen. &quot;read_low_watermark&quot; may not be set to a larger value than &quot;read_high_watermark&quot;, but it may be set to a smaller value, creating a hysteresis region. If either option is defined then both must be.</p>
<p>If these options are used with the default event handlers, be careful not to cause deadlocks by having a high watermark sufficiently low that a single &quot;on_read&quot; invocation might not consider it finished yet.</p> <h3>reader =&gt; STRING|CODE</h3> <h3>writer =&gt; STRING|CODE</h3>
<p>Optional. If defined, gives the name of a method or a CODE reference to use to implement the actual reading from or writing to the filehandle. These will be invoked as</p>

<pre>   $stream-&gt;reader( $read_handle, $buffer, $len );
   $stream-&gt;writer( $write_handle, $buffer, $len );
</pre>
<p>Each is expected to modify the passed buffer; &quot;reader&quot; by appending to it, &quot;writer&quot; by removing a prefix from it. Each is expected to return a true value on success, zero on EOF, or &quot;undef&quot; with $! set for errors. If not provided, they will be substituted by implenentations using &quot;sysread&quot; and &quot;syswrite&quot; on the underlying handle, respectively.</p> <h3>close_on_read_eof =&gt; BOOL</h3>
<p>Optional. Usually true, but if set to a false value then the stream will not be &quot;close&quot;d when an EOF condition occurs on read. This is normally not useful as at that point the underlying stream filehandle is no longer useable, but it may be useful for reading regular files, or interacting with TTY devices.</p> <h3>encoding =&gt; STRING</h3>
<p>If supplied, sets the name of encoding of the underlying stream. If an encoding is set, then the &quot;write&quot; method will expect to receive Unicode strings and encodes them into bytes, and incoming bytes will be decoded into Unicode strings for the &quot;on_read&quot; event.</p>
<p>If an encoding is not supplied then &quot;write&quot; and &quot;on_read&quot; will work in byte strings.</p>
<p><i>IMPORTANT NOTE:</i> in order to handle reads of UTF-8 content or other multibyte encodings, the code implementing the &quot;on_read&quot; event uses a feature of Encode; the &quot;STOP_AT_PARTIAL&quot; flag. While this flag has existed for a while and is used by the &quot;:encoding&quot; PerlIO layer itself for similar purposes, the flag is not officially documented by the &quot;Encode&quot; module. In principle this undocumented feature could be subject to change, in practice I believe it to be reasonably stable.</p>
<p>This note applies only to the &quot;on_read&quot; event; data written using the &quot;write&quot; method does not rely on any undocumented features of &quot;Encode&quot;.</p>
<p>If a read handle is given, it is required that either an &quot;on_read&quot; callback reference is configured, or that the object provides an &quot;on_read&quot; method. It is optional whether either is true for &quot;on_outgoing_empty&quot;; if neither is supplied then no action will be taken when the writing buffer becomes empty.</p>
<p>An &quot;on_read&quot; handler may be supplied even if no read handle is yet given, to be used when a read handle is eventually provided by the &quot;set_handles&quot; method.</p>
<p>This condition is checked at the time the object is added to a Loop; it is allowed to create a &quot;IO::Async::Stream&quot; object with a read handle but without a &quot;on_read&quot; handler, provided that one is later given using &quot;configure&quot; before the stream is added to its containing Loop, either directly or by being a child of another Notifier already in a Loop, or added to one.</p> <h2>METHODS</h2>
<p>The following methods documented in &quot;await&quot; expressions return Future instances.</p> <h3>want_readready_for_read</h3> <h3>want_readready_for_write</h3>
<pre>   $stream-&gt;want_readready_for_read( $set );
   $stream-&gt;want_readready_for_write( $set );
</pre>
<p>Mutators for the &quot;want_readready&quot; property on IO::Async::Handle, which control whether the &quot;read&quot; or &quot;write&quot; behaviour should be continued once the filehandle becomes ready for read.</p>
<p>Normally, &quot;want_readready_for_read&quot; is always true (though the read watermark behaviour can modify it), and &quot;want_readready_for_write&quot; is not used. However, if a custom &quot;writer&quot; function is provided, it may find this useful for being invoked again if it cannot proceed with a write operation until the filehandle becomes readable (such as during transport negotiation or SSL key management, for example).</p> <h3>want_writeready_for_read</h3> <h3>want_writeready_for_write</h3>
<pre>   $stream-&gt;want_writeready_for_write( $set );
   $stream-&gt;want_writeready_for_read( $set );
</pre>
<p>Mutators for the &quot;want_writeready&quot; property on IO::Async::Handle, which control whether the &quot;write&quot; or &quot;read&quot; behaviour should be continued once the filehandle becomes ready for write.</p>
<p>Normally, &quot;want_writeready_for_write&quot; is managed by the &quot;write&quot; method and associated flushing, and &quot;want_writeready_for_read&quot; is not used. However, if a custom &quot;reader&quot; function is provided, it may find this useful for being invoked again if it cannot proceed with a read operation until the filehandle becomes writable (such as during transport negotiation or SSL key management, for example).</p> <h3>close</h3>
<pre>   $stream-&gt;close;
</pre>
<p>A synonym for &quot;close_when_empty&quot;. This should not be used when the deferred wait behaviour is required, as the behaviour of &quot;close&quot; may change in a future version of IO::Async. Instead, call &quot;close_when_empty&quot; directly.</p> <h3>close_when_empty</h3>
<pre>   $stream-&gt;close_when_empty;
</pre>
<p>If the write buffer is empty, this method calls &quot;close&quot; on the underlying IO handles, and removes the stream from its containing loop. If the write buffer still contains data, then this is deferred until the buffer is empty. This is intended for &quot;write-then-close&quot; one-shot streams.</p>

<pre>   $stream-&gt;write( &quot;Here is my final data\n&quot; );
   $stream-&gt;close_when_empty;
</pre>
<p>Because of this deferred nature, it may not be suitable for error handling. See instead the &quot;close_now&quot; method.</p> <h3>close_now</h3>
<pre>   $stream-&gt;close_now;
</pre>
<p>This method immediately closes the underlying IO handles and removes the stream from the containing loop. It will not wait to flush the remaining data in the write buffer.</p> <h3>is_read_eof</h3> <h3>is_write_eof</h3>
<pre>   $eof = $stream-&gt;is_read_eof;
   $eof = $stream-&gt;is_write_eof;
</pre>
<p>Returns true after an EOF condition is reported on either the read or the write handle, respectively.</p> <h3>write</h3>
<pre>   $stream-&gt;write( $data, %params );
</pre>
<p>This method adds data to the outgoing data queue, or writes it immediately, according to the &quot;autoflush&quot; parameter.</p>
<p>If the &quot;autoflush&quot; option is set, this method will try immediately to write the data to the underlying filehandle. If this completes successfully then it will have been written by the time this method returns. If it fails to write completely, then the data is queued as if &quot;autoflush&quot; were not set, and will be flushed as normal.</p>
<p>$data can either be a plain string, a Future, or a CODE reference. If it is a plain string it is written immediately. If it is not, its value will be used to generate more $data values, eventually leading to strings to be written.</p>
<p>If $data is a &quot;Future&quot;, the Stream will wait until it is ready, and take the single value it yields.</p>
<p>If $data is a CODE reference, it will be repeatedly invoked to generate new values. Each time the filehandle is ready to write more data to it, the function is invoked. Once the function has finished generating data it should return undef. The function is passed the Stream object as its first argument.</p>
<p>It is allowed that &quot;Future&quot;s yield CODE references, or CODE references return &quot;Future&quot;s, as well as plain strings.</p>
<p>For example, to stream the contents of an existing opened filehandle:</p>

<pre>   open my $fileh, &quot;&lt;&quot;, $path or die &quot;Cannot open $path - $!&quot;;
   $stream-&gt;write( sub {
      my ( $stream ) = @_;
      sysread $fileh, my $buffer, 8192 or return;
      return $buffer;
   } );
</pre>
<p>Takes the following optional named parameters in %params:</p>
<dl> 
<dt>write_len =&gt; INT</dt> 
<dd>Overrides the &quot;write_len&quot; parameter for the data written by this call.</dd> 
<dt>on_write =&gt; CODE</dt> 
<dd>A CODE reference which will be invoked after every successful &quot;syswrite&quot; operation on the underlying filehandle. It will be passed the number of bytes that were written by this call, which may not be the entire length of the buffer - if it takes more than one &quot;syscall&quot; operation to empty the buffer then this callback will be invoked multiple times.  <pre>   $on_write-&gt;( $stream, $len );
    </pre> </dd> 
<dt>on_flush =&gt; CODE</dt> 
<dd>A CODE reference which will be invoked once the data queued by this &quot;write&quot; call has been flushed. This will be invoked even if the buffer itself is not yet empty; if more data has been queued since the call.  <pre>   $on_flush-&gt;( $stream );
    </pre> </dd> 
<dt>on_error =&gt; CODE</dt> 
<dd>A CODE reference which will be invoked if a &quot;syswrite&quot; error happens while performing this write. Invoked as for the &quot;Stream&quot;'s &quot;on_write_error&quot; event.  <pre>   $on_error-&gt;( $stream, $errno );
    </pre> </dd>
</dl>
<p>If the object is not yet a member of a loop and doesn't yet have a &quot;write_handle&quot;, then calls to the &quot;write&quot; method will simply queue the data and return. It will be flushed when the object is added to the loop.</p>
<p>If $data is a defined but empty string, the write is still queued, and the &quot;on_flush&quot; continuation will be invoked, if supplied. This can be used to obtain a marker, to invoke some code once the output queue has been flushed up to this point.</p> <h3>write (scalar)</h3>
<pre>   await $stream-&gt;write( ... );
</pre>
<p>If called in non-void context, this method returns a Future which will complete (with no value) when the write operation has been flushed. This may be used as an alternative to, or combined with, the &quot;on_flush&quot; callback.</p> <h3>push_on_read</h3>
<pre>   $stream-&gt;push_on_read( $on_read );
</pre>
<p>Pushes a new temporary &quot;on_read&quot; handler to the end of the queue. This queue, if non-empty, is used to provide &quot;on_read&quot; event handling code in preference to using the object's main event handler or method. New handlers can be supplied at any time, and they will be used in first-in first-out (FIFO) order.</p>
<p>As with the main &quot;on_read&quot; event handler, each can return a (defined) boolean to indicate if they wish to be invoked again or not, another &quot;CODE&quot; reference to replace themself with, or &quot;undef&quot; to indicate it is now complete and should be removed. When a temporary handler returns &quot;undef&quot; it is shifted from the queue and the next one, if present, is invoked instead. If there are no more then the object's main handler is invoked instead.</p> <h2>FUTURE-RETURNING READ METHODS</h2>
<p>The following methods all return a Future which will become ready when enough data has been read by the Stream into its buffer. At this point, the data is removed from the buffer and given to the &quot;Future&quot; object to complete it.</p>

<pre>   my $string = await $stream-&gt;read_...
</pre>
<p>Unlike the &quot;on_read&quot; event handlers, these methods don't allow for access to &quot;partial&quot; results; they only provide the final result once it is ready.</p>
<p>If a &quot;Future&quot; is cancelled before it completes it is removed from the read queue without consuming any data; i.e. each &quot;Future&quot; atomically either completes or is cancelled.</p>
<p>Since it is possible to use a readable &quot;Stream&quot; entirely using these &quot;Future&quot;-returning methods instead of the &quot;on_read&quot; event, it may be useful to configure a trivial return-false event handler to keep it from consuming any input, and to allow it to be added to a &quot;Loop&quot; in the first place.</p>

<pre>   my $stream = IO::Async::Stream-&gt;new( on_read =&gt; sub { 0 }, ... );
   $loop-&gt;add( $stream );
   my $f = $stream-&gt;read_...
</pre>
<p>If a read EOF or error condition happens while there are read &quot;Future&quot;s pending, they are all completed. In the case of a read EOF, they are done with &quot;undef&quot;; in the case of a read error they are failed using the $! error value as the failure.</p>

<pre>   $f-&gt;fail( $message, sysread =&gt; $! )
</pre>
<p>If a read EOF condition happens to the currently-processing read &quot;Future&quot;, it will return a partial result. The calling code can detect this by the fact that the returned data is not complete according to the specification (too short in &quot;read_exactly&quot;'s case, or lacking the ending pattern in &quot;read_until&quot;'s case). Additionally, each &quot;Future&quot; will yield the $eof value in its results.</p>

<pre>   my ( $string, $eof ) = await ...;
</pre> <h3>read_atmost</h3> <h3>read_exactly</h3>
<pre>   ( $string, $eof ) = await $stream-&gt;read_atmost( $len );
   ( $string, $eof ) = await $stream-&gt;read_exactly( $len );
</pre>
<p>Completes the &quot;Future&quot; when the read buffer contains $len or more characters of input. &quot;read_atmost&quot; will also complete after the first invocation of &quot;on_read&quot;, even if fewer characters are available, whereas &quot;read_exactly&quot; will wait until at least $len are available.</p> <h3>read_until</h3>
<pre>   ( $string, $eof ) = await $stream-&gt;read_until( $end );
</pre>
<p>Completes the &quot;Future&quot; when the read buffer contains a match for $end, which may either be a plain string or a compiled &quot;Regexp&quot; reference. Yields the prefix of the buffer up to and including this match.</p> <h3>read_until_eof</h3>
<pre>   ( $string, $eof ) = await $stream-&gt;read_until_eof;
</pre>
<p>Completes the &quot;Future&quot; when the stream is eventually closed at EOF, and yields all of the data that was available.</p> <h2>UTILITY CONSTRUCTORS</h2> <h3>new_for_stdin</h3> <h3>new_for_stdout</h3> <h3>new_for_stdio</h3>
<pre>   $stream = IO::Async::Stream-&gt;new_for_stdin;
   $stream = IO::Async::Stream-&gt;new_for_stdout;
   $stream = IO::Async::Stream-&gt;new_for_stdio;
</pre>
<p>Return a &quot;IO::Async::Stream&quot; object preconfigured with the correct &quot;read_handle&quot;, &quot;write_handle&quot; or both.</p> <h3>connect</h3>
<pre>   $future = $stream-&gt;connect( %args );
</pre>
<p>A convenient wrapper for calling the &quot;connect&quot; method on the underlying IO::Async::Loop object, passing the &quot;socktype&quot; hint as &quot;stream&quot; if not otherwise supplied.</p> <h2>DEBUGGING FLAGS</h2>
<p>The following flags in &quot;IO_ASYNC_DEBUG_FLAGS&quot; enable extra logging:</p>
<dl> 
<dt>&quot;Sr&quot;</dt> 
<dd>Log byte buffers as data is read from a Stream</dd> 
<dt>&quot;Sw&quot;</dt> 
<dd>Log byte buffers as data is written to a Stream</dd>
</dl> <h2>EXAMPLES</h2> <h3>A line-based &quot;on_read&quot; method</h3>
<p>The following &quot;on_read&quot; method accepts incoming &quot;\n&quot;-terminated lines and prints them to the program's &quot;STDOUT&quot; stream.</p>

<pre>   sub on_read
   {
      my $self = shift;
      my ( $buffref, $eof ) = @_;
      while( $$buffref =~ s/^(.*\n)// ) {
         print &quot;Received a line: $1&quot;;
      }
      return 0;
   }
</pre>
<p>Because a reference to the buffer itself is passed, it is simple to use a &quot;s///&quot; regular expression on the scalar it points at, to both check if data is ready (i.e. a whole line), and to remove it from the buffer. Since it always removes as many complete lines as possible, it doesn't need invoking again when it has finished, so it can return a constant 0.</p> <h3>Reading binary data</h3>
<p>This &quot;on_read&quot; method accepts incoming records in 16-byte chunks, printing each one.</p>

<pre>   sub on_read
   {
      my ( $self, $buffref, $eof ) = @_;
      if( length $$buffref &gt;= 16 ) {
         my $record = substr( $$buffref, 0, 16, &quot;&quot; );
         print &quot;Received a 16-byte record: $record\n&quot;;
         return 1;
      }
      if( $eof and length $$buffref ) {
         print &quot;EOF: a partial record still exists\n&quot;;
      }
      return 0;
   }
</pre>
<p>This time, rather than a while() loop we have decided to have the handler just process one record, and use the &quot;return 1&quot; mechanism to ask that the handler be invoked again if there still remains data that might contain another record; only stopping with &quot;return 0&quot; when we know we can't find one.</p>
<p>The 4-argument form of substr() extracts the 16-byte record from the buffer and assigns it to the $record variable, if there was enough data in the buffer to extract it.</p>
<p>A lot of protocols use a fixed-size header, followed by a variable-sized body of data, whose size is given by one of the fields of the header. The following &quot;on_read&quot; method extracts messages in such a protocol.</p>

<pre>   sub on_read
   {
      my ( $self, $buffref, $eof ) = @_;
      return 0 unless length $$buffref &gt;= 8; # &quot;N n n&quot; consumes 8 bytes
      my ( $len, $x, $y ) = unpack &quot;N n n&quot;, $$buffref;
      return 0 unless length $$buffref &gt;= 8 + $len;
      substr( $$buffref, 0, 8, &quot;&quot; );
      my $data = substr( $$buffref, 0, $len, &quot;&quot; );
      print &quot;A record with values x=$x y=$y\n&quot;;
      return 1;
   }
</pre>
<p>In this example, the header is unpack()ed first, to extract the body length, and then the body is extracted. If the buffer does not have enough data yet for a complete message then 0 is returned, and the buffer is left unmodified for next time. Only when there are enough bytes in total does it use substr() to remove them.</p> <h3>Dynamic replacement of &quot;on_read&quot;</h3>
<p>Consider the following protocol (inspired by IMAP), which consists of &quot;\n&quot;-terminated lines that may have an optional data block attached. The presence of such a data block, as well as its size, is indicated by the line prefix.</p>

<pre>   sub on_read
   {
      my $self = shift;
      my ( $buffref, $eof ) = @_;
      if( $$buffref =~ s/^DATA (\d+):(.*)\n// ) {
         my $length = $1;
         my $line   = $2;
         return sub {
            my $self = shift;
            my ( $buffref, $eof ) = @_;
            return 0 unless length $$buffref &gt;= $length;
            # Take and remove the data from the buffer
            my $data = substr( $$buffref, 0, $length, &quot;&quot; );
            print &quot;Received a line $line with some data ($data)\n&quot;;
            return undef; # Restore the original method
         }
      }
      elsif( $$buffref =~ s/^LINE:(.*)\n// ) {
         my $line = $1;
         print &quot;Received a line $line with no data\n&quot;;
         return 1;
      }
      else {
         print STDERR &quot;Unrecognised input\n&quot;;
         # Handle it somehow
      }
   }
</pre>
<p>In the case where trailing data is supplied, a new temporary &quot;on_read&quot; callback is provided in a closure. This closure captures the $length variable so it knows how much data to expect. It also captures the $line variable so it can use it in the event report. When this method has finished reading the data, it reports the event, then restores the original method by returning &quot;undef&quot;.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>IO::Handle - Supply object methods for I/O handles</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
