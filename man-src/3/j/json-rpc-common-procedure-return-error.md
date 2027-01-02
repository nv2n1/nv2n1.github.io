---
title: "JSON::RPC::Common::Procedure::Return::Error(3)"
name: "json-rpc-common-procedure-return-error"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-common-procedure-return-error/"
description: "JSON::RPC::Common::Procedure::Return::Error – Base class for JSON-RPC errors"
---

<p>JSON::RPC::Common::Procedure::Return::Error – Base class for JSON-RPC errors</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use JSON::RPC::Common::Procedure::Return::Error;
        my $error = JSON::RPC::Common::Procedure::Return::Error-&gt;new(
                message =&gt; "foo",
                code =&gt; "bah",
        );
        # or construct a return with an error from a call:
        my $return = $call-&gt;return_error("foo");
        $return-&gt;error-&gt;message;</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for all version specific error implementations.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>code</dt> 
 
<dt>message</dt> 
 
<dt>data</dt> 
<dd>These are the three common JSON-RPC error fields. In JSON-RPC 1.1 &quot;data&quot; is known as &quot;error&quot;, and in 1.0 none of this is specced at all. <p>See the version specific subclasses for various behaviors.</p> <p>Code is an integer, and message is a string.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>new_dwim</dt> 
<dd>Convenience constructor used by &quot;return_error&quot; in JSON::RPC::Common::Procedure::Call. <p>Will return an object if that's the argument, and otherwise construct an error.</p> </dd> 
<dt>inflate</dt> 
<dd>Create an error object from JSON data (not text). <p>In order to maximize compatibility this inflation routine is very liberal in what it accepts.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
