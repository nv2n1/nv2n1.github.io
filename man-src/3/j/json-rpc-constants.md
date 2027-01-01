---
title: "JSON::RPC::Constants(3)"
name: "json-rpc-constants"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-constants/"
description: "JSON::RPC::Constants – Constants"
---

<p>JSON::RPC::Constants – Constants</p> <h2>SYNOPSIS</h2>
<pre><code>    use JSON::RPC::Constants qw(:all);
    # or, import one by one</code></pre><h2>DEBUG</h2>
<dl> 
<dt><b>JSONRPC_DEBUG</b></dt> 
<dd>Set to true if PERL_JSONRPC_DEBUG environmental variable is set to a value that evaluates to true. False otherwise. <p>This controls debug output of the module.</p> </dd>
</dl> <h2>JSON RPC VALUES</h2>
<p>These values are defined as per JSON RPC RFC.</p> <h3>RPC_PARSE_ERROR</h3> <h3>RPC_INVALID_REQUEST</h3> <h3>RPC_METHOD_NOT_FOUND</h3> <h3>RPC_INVALID_PARAMS</h3> <h3>RPC_INTERNAL_ERROR</h3>
