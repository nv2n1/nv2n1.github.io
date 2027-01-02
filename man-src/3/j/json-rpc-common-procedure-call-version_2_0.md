---
title: "JSON::RPC::Common::Procedure::Call::Version_2_0(3)"
name: "json-rpc-common-procedure-call-version_2_0"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-common-procedure-call-version_2_0/"
description: "JSON::RPC::Common::Procedure::Call::Version_2_0 – JSON-RPC 2.0 Procedure Call"
---

<p>JSON::RPC::Common::Procedure::Call::Version_2_0 – JSON-RPC 2.0 Procedure Call</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use JSON::RPC::Common::Procedure::Call;
        my $req = JSON::RPC::Common::Procedure::Call-&gt;inflate({
                jsonrpc =&gt; "2.0",
                id      =&gt; "oink",
                params  =&gt; { foo =&gt; "bar" },
        });</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JSON-RPC Procedure Call objects according to the 2.0 specification proposal: &lt;http://groups.google.com/group/json-rpc/web/json-rpc-1-2-proposal&gt;.</p>
<p>JSON RPC 2.0 reinstate notifications, and allow the same format for parameters.</p>
<p>Requests are considered notifications only when the &quot;id&quot; field is missing, not when it's null.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
