---
title: "IO::Async::Channel(3)"
name: "io-async-channel"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-channel/"
description: "\"IO::Async::Channel\" – pass values into or out from an IO::Async::Routine"
---

<p>&quot;IO::Async::Channel&quot; – pass values into or out from an IO::Async::Routine</p> <h2>DESCRIPTION</h2>
<p>A &quot;IO::Async::Channel&quot; object allows Perl values to be passed into or out of an IO::Async::Routine. It is intended to be used primarily with a Routine object rather than independently. For more detail and examples on how to use this object see also the documentation for IO::Async::Routine.</p>
<p>A Channel object is shared between the main process of the program and the process running within the Routine. In the main process it will be used in asynchronous mode, and in the Routine process it will be used in synchronous mode. In asynchronous mode all methods return immediately and use IO::Async-style futures or callback functions. In synchronous within the Routine process the methods block until they are ready and may be used for flow-control within the routine. Alternatively, a Channel may be shared between two different Routine objects, and not used directly by the controlling program.</p>
<p>The channel itself represents a FIFO of Perl reference values. New values may be put into the channel by the &quot;send&quot; method in either mode. Values may be retrieved from it by the &quot;recv&quot; method. Values inserted into the Channel are snapshot by the &quot;send&quot; method. Any changes to referred variables will not be observed by the other end of the Channel after the &quot;send&quot; method returns.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>codec =&gt; STR</h3>
<p>Gives the name of the encoding method used to represent values over the channel.</p>
<p>This can be set to &quot;Storable&quot; to use the core Storable module. As this only supports references, to pass a single scalar value, &quot;send&quot; a SCALAR reference to it, and dereference the result of &quot;recv&quot;.</p>
<p>If the Sereal::Encoder and Sereal::Decoder modules are installed, this can be set to &quot;Sereal&quot; instead, and will use those to perform the encoding and decoding. This optional dependency may give higher performance than using &quot;Storable&quot;. If these modules are available, then this option is picked by default.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $channel = IO::Async::Channel-&gt;new;
</pre>
<p>Returns a new &quot;IO::Async::Channel&quot; object. This object reference itself should be shared by both sides of a fork()ed process. After fork() the two &quot;setup_*&quot; methods may be used to configure the object for operation on either end.</p>
<p>While this object does in fact inherit from IO::Async::Notifier, it should not be added to a Loop object directly; event management will be handled by its containing IO::Async::Routine object.</p> <h2>METHODS</h2>
<p>The following methods documented in &quot;await&quot; expressions return Future instances.</p> <h3>configure</h3>
<pre>   $channel-&gt;configure( %params );
</pre>
<p>Similar to the standard &quot;configure&quot; method on IO::Async::Notifier, this is used to change details of the Channel's operation.</p>
<dl> 
<dt>on_recv =&gt; CODE</dt> 
<dd>May only be set on an async mode channel. If present, will be invoked whenever a new value is received, rather than using the &quot;recv&quot; method.  <pre>   $on_recv-&gt;( $channel, $data );
    </pre> </dd> 
<dt>on_eof =&gt; CODE</dt> 
<dd>May only be set on an async mode channel. If present, will be invoked when the channel gets closed by the peer.  <pre>   $on_eof-&gt;( $channel );
    </pre> </dd>
</dl> <h3>send</h3>
<pre>   $channel-&gt;send( $data );
</pre>
<p>Pushes the data stored in the given Perl reference into the FIFO of the Channel, where it can be received by the other end. When called on a synchronous mode Channel this method may block if a write() call on the underlying filehandle blocks. When called on an asynchronous mode channel this method will not block.</p> <h3>send_encoded</h3>
<pre>   $channel-&gt;send_encoded( $record );
</pre>
<p>A variant of the &quot;send&quot; method; this method pushes the byte record given. This should be the result of a call to &quot;encode&quot;.</p> <h3>encode</h3>
<pre>   $record = $channel-&gt;encode( $data );
</pre>
<p>Takes a Perl reference and returns a serialised string that can be passed to &quot;send_encoded&quot;. The following two forms are equivalent</p>

<pre>   $channel-&gt;send( $data );
   $channel-&gt;send_encoded( $channel-&gt;encode( $data ) );
</pre>
<p>This is provided for the use-case where data needs to be serialised into a fixed string to &quot;snapshot it&quot; but not sent yet; the returned string can be saved and sent at a later time.</p>

<pre>   $record = IO::Async::Channel-&gt;encode( $data );
</pre>
<p>This can also be used as a class method, in case it is inconvenient to operate on a particular object instance, or when one does not exist yet. In this case it will encode using whatever is the default codec for &quot;IO::Async::Channel&quot;.</p> <h3>recv</h3>
<pre>   $data = $channel-&gt;recv;
</pre>
<p>When called on a synchronous mode Channel this method will block until a Perl reference value is available from the other end and then return it. If the Channel is closed this method will return &quot;undef&quot;. Since only references may be passed and all Perl references are true the truth of the result of this method can be used to detect that the channel is still open and has not yet been closed.</p>

<pre>   $data = await $channel-&gt;recv;
</pre>
<p>When called on an asynchronous mode Channel this method returns a future which will eventually yield the next Perl reference value that becomes available from the other end. If the Channel is closed, the future will fail with an &quot;eof&quot; failure.</p>

<pre>   $channel-&gt;recv( %args );
</pre>
<p>When not returning a future, takes the following named arguments:</p>
<dl> 
<dt>on_recv =&gt; CODE</dt> 
<dd>Called when a new Perl reference value is available. Will be passed the Channel object and the reference data.  <pre>   $on_recv-&gt;( $channel, $data );
    </pre> </dd> 
<dt>on_eof =&gt; CODE</dt> 
<dd>Called if the Channel was closed before a new value was ready. Will be passed the Channel object.  <pre>   $on_eof-&gt;( $channel );
    </pre> </dd>
</dl> <h3>close</h3>
<pre>   $channel-&gt;close;
</pre>
<p>Closes the channel. Causes a pending &quot;recv&quot; on the other end to return undef or the queued &quot;on_eof&quot; callbacks to be invoked.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
