---
title: "JSON::RPC::Common::Procedure::Call::Version_1_0(3)"
name: "json-rpc-common-procedure-call-version_1_0"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-common-procedure-call-version_1_0/"
description: "JSON::RPC::Common::Procedure::Call::Version_1_0 – JSON-RPC 1.0 request"
---

<p>JSON::RPC::Common::Procedure::Call::Version_1_0 – JSON-RPC 1.0 request</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use JSON::RPC::Common::Procedure::Call;
        my $req = JSON::RPC::Common::Procedure::Call-&gt;inflate({
                # 1.0 doesn't specify the version
                id     =&gt; "oink",
                params =&gt; [ 1 .. 3 ],
        });</code></pre><h2>DESCRIPTION</h2>
<p>This class implements requests according to the JSON-RPC 1.0 spec: &lt;http://json-rpc.org/wiki/specification&gt;.</p>
<p>JSON-RPC 1.0 requests are considered notifications if the &quot;id&quot; is null.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
