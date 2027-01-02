---
title: "JSON::RPC::Common::Marshal::Text(3)"
name: "json-rpc-common-marshal-text"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-common-marshal-text/"
description: "JSON::RPC::Common::Marshal::Text – JSON text marshalling for JSON::RPC::Common."
---

<p>JSON::RPC::Common::Marshal::Text – JSON text marshalling for JSON::RPC::Common.</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use JSON::RPC::Common::Marshal::Text;
        my $m = JSON::RPC::Common::Marshal::Text-&gt;new;
        my $return_obj = $m-&gt;json_to_return($json_text);</code></pre><h2>DESCRIPTION</h2>
<p>This object serializes JSON::RPC::Common::Procedure::Call and JSON::RPC::Common::Procedure::Return objects into JSON text using the JSON module.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>json</dt> 
<dd>The JSON object to use. A default one will be created if not specified.</dd> 
<dt>call_class</dt> 
 
<dt>return_class</dt> 
<dd>The classes to call &quot;inflate&quot; on. <p>Defaults to JSON::RPC::Common::Procedure::Call and JSON::RPC::Common::Procedure::Return.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>call_to_json</dt> 
 
<dt>json_to_call</dt> 
 
<dt>return_to_json</dt> 
 
<dt>json_to_return</dt> 
<dd>These methods do the conversion from objects to json and vice versa.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
