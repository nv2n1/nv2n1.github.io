---
title: "JSON::RPC::Common::TypeConstraints(3)"
name: "json-rpc-common-typeconstraints"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-common-typeconstraints/"
description: "JSON::RPC::Common::TypeConstraints – Type constraint library"
---

<p>JSON::RPC::Common::TypeConstraints – Type constraint library</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use JSON::RPC::Common::TypeConstraints qw(JSONValue);</code></pre><h2>DESCRIPTION</h2>
<p>See MooseX::Types</p> <h2>TYPES</h2>
<dl> 
<dt>JSONDefined</dt> 
<dd>&quot;Value|ArrayRef|HashRef&quot;</dd> 
<dt>JSONValue</dt> 
<dd>&quot;Undef|Value|ArrayRef|HashRef&quot;</dd> 
<dt>JSONContainer</dt> 
<dd>&quot;ArrayRef|HashRef&quot;</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
