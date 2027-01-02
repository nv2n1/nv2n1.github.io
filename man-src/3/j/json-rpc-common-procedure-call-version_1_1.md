---
title: "JSON::RPC::Common::Procedure::Call::Version_1_1(3)"
name: "json-rpc-common-procedure-call-version_1_1"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-common-procedure-call-version_1_1/"
description: "JSON::RPC::Common::Procedure::Call::Version_1_1 – JSON-RPC 1.1 Procedure Call"
---

<p>JSON::RPC::Common::Procedure::Call::Version_1_1 – JSON-RPC 1.1 Procedure Call</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        use JSON::RPC::Common::Procedure::Call;
        my $req = JSON::RPC::Common::Procedure::Call-&gt;inflate({
                version =&gt; "1.1",
                id      =&gt; "oink",
                params  =&gt; { foo =&gt; "bar" },
        });</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JSON-RPC 1.1 Procedure Calls according to the 1.1 working draft: &lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html&gt;.</p>
<p>JSON RPC 1.1 requests are never notifications, and accept either hash references or array references as parameters.</p>
<p>Note that the alternative JSON RPC 1.1 proposition is also be supported: &lt;http://groups.google.com/group/json-rpc/web/json-rpc-1-1-alt&gt;. &quot;kwparams&quot; is accepted as an alias to &quot;params&quot;, but &quot;params&quot; will also accept hash references. However, to simplify things, &quot;params&quot; and &quot;kwparams&quot; are mutually exclusive, since Perl doesn't have strong support for named params.</p>
<p>The alternative spec does not offer notifications (it is a TODO item), so currently &quot;is_notification&quot; always returns false.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
