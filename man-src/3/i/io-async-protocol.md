---
title: "IO::Async::Protocol(3)"
name: "io-async-protocol"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-protocol/"
description: "\"IO::Async::Protocol\" – base class for transport-based protocols"
---

<p>&quot;IO::Async::Protocol&quot; – base class for transport-based protocols</p> <h2>DESCRIPTION</h2>
<p>This subclass of IO::Async:Notifier provides storage for a IO::Async::Handle object, to act as a transport for some protocol. It contains an instance of the transport object, which it adds as a child notifier, allowing a level of independence from the actual transport being used. For example, a stream may actually be an IO::Async::SSLStream to allow the protocol to be used over SSL.</p>
<p>This class is not intended to be used directly, instead, see one of the subclasses</p>
<dl> 
<dt>IO::Async::Protocol::Stream - base class for stream-based protocols</dt> 

</dl> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_closed</h3>
<p>Optional. Invoked when the transport handle becomes closed.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>transport =&gt; IO::Async::Handle</h3>
<p>The IO::Async::Handle to delegate communications to.</p> <h3>on_closed =&gt; CODE</h3>
<p>CODE reference for the &quot;on_closed&quot; event.</p>
<p>When a new &quot;transport&quot; object is given, it will be configured by calling the &quot;setup_transport&quot; method, then added as a child notifier. If a different transport object was already configured, this will first be removed and deconfigured using the &quot;teardown_transport&quot;.</p> <h2>METHODS</h2> <h3>transport</h3>
<pre>   $transport = $protocol-&gt;transport;
</pre>
<p>Returns the stored transport object</p> <h3>connect</h3>
<pre>   $protocol-&gt;connect( %args );
</pre>
<p>Sets up a connection to a peer, and configures the underlying &quot;transport&quot; for the Protocol.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>socktype =&gt; STRING or INT</dt> 
<dd>Required. Identifies the socket type, and the type of continuation that will be used. If this value is &quot;stream&quot; or &quot;SOCK_STREAM&quot; then &quot;on_stream&quot; continuation will be used; otherwise &quot;on_socket&quot; will be used.</dd> 
<dt>on_connected =&gt; CODE</dt> 
<dd>Optional. If supplied, will be invoked once the connection has been established.  <pre>   $on_connected-&gt;( $protocol );
    </pre> </dd> 
<dt>transport =&gt; IO::Async::Handle</dt> 
<dd>Optional. If this is provided, it will immediately be configured as the transport (by calling &quot;configure&quot;), and the &quot;on_connected&quot; callback will be invoked. This is provided as a convenient shortcut.</dd>
</dl>
<p>Other arguments will be passed to the underlying IO::Async::Loop &quot;connect&quot; call.</p> <h2>TRANSPORT DELEGATION</h2>
<p>The following methods are delegated to the transport object</p>

<pre>   close
</pre> <h2>SUBCLASS METHODS</h2>
<p>&quot;IO::Async::Protocol&quot; is a base class provided so that specific subclasses of it provide more specific behaviour. The base class provides a number of methods that subclasses may wish to override.</p>
<p>If a subclass implements any of these, be sure to invoke the superclass method at some point within the code.</p> <h3>setup_transport</h3>
<pre>   $protocol-&gt;setup_transport( $transport );
</pre>
<p>Called by &quot;configure&quot; when a new &quot;transport&quot; object is given, this method should perform whatever setup is required to wire the new transport object into the protocol object; typically by setting up event handlers.</p> <h3>teardown_transport</h3>
<pre>   $protocol-&gt;teardown_transport( $transport );
</pre>
<p>The reverse of &quot;setup_transport&quot;; called by &quot;configure&quot; when a previously set-up transport object is about to be replaced.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
