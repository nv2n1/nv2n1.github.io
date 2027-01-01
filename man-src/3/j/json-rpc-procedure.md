---
title: "JSON::RPC::Procedure(3)"
name: "json-rpc-procedure"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-procedure/"
description: "JSON::RPC::Procedure – A JSON::RPC Procedure"
---

<p>JSON::RPC::Procedure – A JSON::RPC Procedure</p> <h2>SYNOPSIS</h2>
<pre><code>    use JSON::RPC::Procedure;
    my $procedure = JSON::RPC::Procedure-&gt;new(
        id =&gt; ...,
        method =&gt; ...
        params =&gt; ...
        jsonrpc =&gt; ...
        has_id =&gt; ... (a flag that signals that a procedure appears to be a notification when not set)
    );</code></pre><h2>DESCRIPTION</h2>
<p>A container for JSON RPC procedure information</p>
