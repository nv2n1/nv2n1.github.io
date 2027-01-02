---
title: "Catalyst::Plugin::Session::Test::Store(3)"
name: "catalyst-plugin-session-test-store"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-session-test-store/"
description: "Catalyst::Plugin::Session::Test::Store – Reusable sanity for session storage engines."
---

<p>Catalyst::Plugin::Session::Test::Store – Reusable sanity for session storage engines.</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use Catalyst::Plugin::Session::Test::Store (
        backend =&gt; "FastMmap",
        config =&gt; {
            storage =&gt; "/tmp/foo",
        },
    );</code></pre>
