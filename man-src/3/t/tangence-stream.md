---
title: "Tangence::Stream(3)"
name: "tangence-stream"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-stream/"
description: "\"Tangence::Stream\" – base class for \"Tangence\" stream-handling mixins"
---

<p>&quot;Tangence::Stream&quot; – base class for &quot;Tangence&quot; stream-handling mixins</p> <h2>DESCRIPTION</h2>
<p>This module provides a base for Tangence::Client and Tangence::Server. It is not intended to be used directly by &quot;Tangence&quot; implementation code.</p>
<p>It provides the basic layer of message serialisation, deserialisation, and dispatching to methods that would handle the messages. Higher level classes are used to wrap this functionality, and provide implementations of methods to handle the messages received.</p>
<p>When a message is received, it will be passed to a method whose name depends on the code of message received. The name will be &quot;handle_request_&quot;, followed by the name of the message code, in uppercase; for example &quot;handle_request_CALL&quot;.</p> <h2>REQUIRED METHODS</h2>
<p>The following methods are required to be implemented by some class using this mixin.</p> <h3>tangence_write</h3>
<pre>   $stream-&gt;tangence_write( $data );
</pre>
<p>Write bytes of data to the connected peer. $data will be a plain perl string.</p> <h3>handle_request_$CODE</h3>
<pre>   $stream-&gt;handle_request_$CODE( $token, $message );
</pre>
<p>Invoked on receipt of a given message code. $token will be some opaque perl scalar value, and $message will be an instance of Tangence::Message.</p>
<p>The value of the token has no particular meaning, other than to be passed to the &quot;respond&quot; method.</p> <h2>PROVIDED METHODS</h2>
<p>The following methods are provided by this mixin.</p> <h3>tangence_closed</h3>
<pre>   $stream-&gt;tangence_closed;
</pre>
<p>Informs the object that the underlying connection has now been closed, and any attachments to &quot;Tangence::Object&quot; or &quot;Tangence::ObjectProxy&quot; instances should now be dropped.</p> <h3>tangence_readfrom</h3>
<pre>   $stream-&gt;tangence_readfrom( $buffer );
</pre>
<p>Informs the object that more data has been read from the underlying connection stream. Whole messages will be removed from the beginning of the $buffer, which should be passed as a direct scalar (because it will be modified). This method will invoke the required &quot;handle_request_*&quot; methods. Any bytes remaining that form the start of a partial message will be left in the buffer.</p> <h3>request</h3>
<pre>   $stream-&gt;request( %args );
</pre>
<p>Serialises a message object to pass to the &quot;tangence_write&quot; method, then enqueues a response handler to be invoked when a reply arrives. Takes the following named arguments:</p>
<dl> 
<dt>request =&gt; Tangence::Message</dt> 
<dd>The message body</dd> 
<dt>on_response =&gt; CODE</dt> 
<dd>CODE reference to the callback to be invoked when a response to the message is received. It will be passed the response message:  <pre>   $on_response-&gt;( $message );
    </pre> </dd>
</dl> <h3>request (non-void)</h3>
<pre>   $response = await $stream-&gt;request( request =&gt; $request );
</pre>
<p>When called in non-void context, this method returns a Future that will yield the response instead. In this case it should not be given an &quot;on_response&quot; callback.</p>
<p>In this form, a &quot;MSG_ERROR&quot; response will automatically turn into a failed Future; the subsequent &quot;then&quot; or &quot;on_done&quot; code will not have to handle this case.</p> <h3>respond</h3>
<pre>   $stream-&gt;respond( $token, $message );
</pre>
<p>Serialises a message object to be sent to the &quot;tangence_write&quot; method. The $token value that was passed to the &quot;handle_request_&quot; method ensures that it is sent at the correct position in the stream, to allow the peer to pair it with the corresponding request.</p> <h3>minor_version</h3>
<pre>   $ver = $stream-&gt;minor_version;
</pre>
<p>Returns the minor version negotiated by the &quot;MSG_INIT&quot; / &quot;MSG_INITED&quot; initial message handshake.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
