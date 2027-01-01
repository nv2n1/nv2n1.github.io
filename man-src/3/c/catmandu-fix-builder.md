---
title: "Catmandu::Fix::Builder(3)"
name: "catmandu-fix-builder"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-builder/"
description: "Catmandu::Fix::Builder – Base role for Catmandu fixes"
---

<p>Catmandu::Fix::Builder – Base role for Catmandu fixes</p> <h2>DESCRIPTION</h2>
<p>This role expects a &quot;_build_fixer&quot; method that produces a coderef that transforms the data. Used in combination with Catmandu::Path implementations, data manipulations can be described in a relatively high-level way. Most fixes shipped with Catmandu work this way and can be used as a starting point to write your own fixes.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Catmandu::Fix::my_fix;
    use Catmandu::Sane;
    use Moo;
    with 'Catmandu::Fix::Builder';
    sub _build_fixer {
        sub {
            my ($data) = @_;
            $data-&gt;{foo} = 'bar';
            $data;
        }
    }</code></pre>
