---
title: "JSON::RPC::Common::Procedure::Call(3)"
name: "json-rpc-common-procedure-call"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-common-procedure-call/"
description: "JSON::RPC::Common::Procedure::Call – JSON RPC Procedure Call base class."
---

<p>JSON::RPC::Common::Procedure::Call – JSON RPC Procedure Call base class.</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use JSON::RPC::Common::Procedure::Call;
        my $req = JSON::RPC::Common::Procedure::Call-&gt;inflate({ ... });
        warn "HALLO JSONRPC VERSION " . $req-&gt;version;</code></pre><h2>DESCRIPTION</h2>
<p>A JSON-RPC Procedure Call (ed: *rolls eys*, what was wrong with &quot;request&quot;?) is either a notification or a method invocation in JSON-PRC.</p>
<p>See &lt;http://json-rpc.org/wiki/specification&gt; for more details.</p> <h2>ATTRIBUTES</h2>
<p>All attributes are read only unless otherwise specified.</p>
<dl> 
<dt>version</dt> 
 
<dt>id</dt> 
<dd>The request ID. <p>Used to correlate a request to a response.</p> </dd> 
<dt>method</dt> 
<dd>The name of the method to invoke.</dd> 
<dt>params</dt> 
<dd>Returns a reference to the parameters hash or array.</dd> 
<dt>return_class</dt> 
 
<dt>error_class</dt> 
<dd>The classes to instantiate the response objects. <p>These vary per subclass.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>inflate</dt> 
<dd>A factory constructor. Delegates to &quot;new&quot; on a subclass based on the protocol version. <p>This is the recommended constructor.</p> </dd> 
<dt>deflate</dt> 
<dd>Flatten to JSON data</dd> 
<dt>new</dt> 
<dd>The actual constructor. <p>Not intended for normal use on this class, you should use a subclass most of the time.</p> <p>Calling &quot;JSON::RPC::Common::Procedure::Call-&gt;new&quot; will construct a call with an undefined version, which cannot be deflated (and thus sent over the wire). This is still useful for testing your own code's RPC hanlding, so this is not allowed.</p> </dd> 
<dt>params_list</dt> 
<dd>Dereferences &quot;params&quot; regardless of representation. <p>Returns a list of positionals or a key/value list.</p> </dd> 
<dt>return_result $result</dt> 
 
<dt>return_error %error_params</dt> 
<dd>Create a new JSON::RPC::Common::Procedure::Return with or without an error.</dd> 
<dt>is_notification</dt> 
<dd>Whether this request is a notification (a method that does not need a response).</dd> 
<dt>is_service</dt> 
<dd>Whether this request is a JSON-RPC 1.1 service method (e.g. &quot;system.describe&quot;). <p>This method is always false for 1.0 and 2.0.</p> </dd> 
<dt>call $obj</dt> 
<dd>A convenience method to invoke the call on $obj and create a new return with the return value.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
