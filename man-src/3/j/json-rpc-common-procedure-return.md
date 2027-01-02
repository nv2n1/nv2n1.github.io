---
title: "JSON::RPC::Common::Procedure::Return(3)"
name: "json-rpc-common-procedure-return"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-common-procedure-return/"
description: "JSON::RPC::Common::Procedure::Return – JSON-RPC procedure return class"
---

<p>JSON::RPC::Common::Procedure::Return – JSON-RPC procedure return class</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use JSON::RPC::Common::Procedure::Return;
        # create a return from a call, retaining the ID
        my $return = $call-&gt;return_result("foo");
        # inflate gets a version specific class
        my $return = JSON::RPC::Common::Procedure::Return-&gt;inflate(
                version =&gt; "2.0",
                result  =&gt; "foo",
                id      =&gt; $id,
        );
        # you can specify a return with an error, it's just an attribute
        my $return = JSON::RPC::Common::Procedure::Return-&gt;new(
                error =&gt; ...,
        );</code></pre><h2>DESCRIPTION</h2>
<p>This class abstracts JSON-RPC procedure returns (results).</p>
<p>Version specific implementation are provided as well.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>id</dt> 
<dd>The ID of the call this is a result for. <p>Results with no ID are typically error results for parse fails, when the call ID could never be determined.</p> </dd> 
<dt>result</dt> 
<dd>The JSON data that is the result of the call, if any.</dd> 
<dt>error</dt> 
<dd>The error, if any. This is a JSON::RPC::Common::Procedure::Return::Error object (or a version specific subclass).</dd> 
<dt>error_class</dt> 
<dd>The error class to use when instantiating errors.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>inflate</dt> 
 
<dt>deflate</dt> 
<dd>Go to and from JSON data.</dd> 
<dt>inflate_error</dt> 
 
<dt>deflate_error</dt> 
<dd>Helpers for managing the error sub object.</dd> 
<dt>set_error</dt> 
<dd>Calls &quot;create_error&quot; with it's arguments and sets the error to that. <p>E.g.</p>  <pre>        $res-&gt;set_error(&quot;foo&quot;);
        $res-&gt;error-&gt;message; # &quot;foo&quot;
    </pre> </dd> 
<dt>create_error</dt> 
<dd>Instantiate a new error of class error_class using &quot;new_dwim&quot; in JSON::RPC::Common::Procedure::Return::Error.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
