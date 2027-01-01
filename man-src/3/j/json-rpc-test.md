---
title: "JSON::RPC::Test(3)"
name: "json-rpc-test"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-test/"
description: "JSON::RPC::Test – Simple Wrapper To Test Your JSON::RPC"
---

<p>JSON::RPC::Test – Simple Wrapper To Test Your JSON::RPC</p> <h2>SYNOPSIS</h2>
<pre><code>    use JSON::RPC::Test;
    test_rpc $dispatch, sub {
        ...
    };
    # or
    test_rpc
        dispatch =&gt; $dispatch,
        client   =&gt; sub {
            ...
        }
    ;</code></pre>
