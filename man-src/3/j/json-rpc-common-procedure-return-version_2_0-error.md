---
title: "JSON::RPC::Common::Procedure::Return::Version_2_0::Error(3)"
name: "json-rpc-common-procedure-return-version_2_0-error"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-common-procedure-return-version_2_0-error/"
description: "JSON::RPC::Common::Procedure::Return::Version_2_0::Error – JSON-RPC 2.0 error class."
---

<p>JSON::RPC::Common::Procedure::Return::Version_2_0::Error – JSON-RPC 2.0 error class.</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        my $return_with_error = $call-&gt;return_error("foo");</code></pre><h2>DESCRIPTION</h2>
<p>This class implements 2.0 error objects.</p>
<p>&quot;code&quot; and &quot;message&quot; are mandatory.</p>
<p>See JSON::RPC::Common::Procedure::Return::Error.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
