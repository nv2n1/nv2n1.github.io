---
title: "IO::Handle::Prototype(3)"
name: "io-handle-prototype"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-handle-prototype/"
description: "IO::Handle::Prototype – base class for callback based handles."
---

<p>IO::Handle::Prototype – base class for callback based handles.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $fh = IO::Handle::Prototype-&gt;new(
        getline =&gt; sub {
            my $fh = shift;
            ...
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>You probably want IO::Handle::Prototype::Fallback instead.</p>
