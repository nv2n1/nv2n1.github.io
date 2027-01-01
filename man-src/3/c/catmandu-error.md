---
title: "Catmandu::Error(3)"
name: "catmandu-error"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-error/"
description: "Catmandu::Error – Catmandu error hierarchy"
---

<p>Catmandu::Error – Catmandu error hierarchy</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Sane;
    sub be_naughty {
        Catmandu::BadArg-&gt;throw("very naughty") if shift;
    }
    try {
        be_naughty(1);
    } catch_case [
        'Catmandu::BadArg' =&gt; sub {
            say "sorry";
        }
    ];</code></pre><h2>CURRRENT ERROR HIERARCHY Throwable::Error Catmandu::Error Catmandu::BadVal Catmandu::BadArg Catmandu::BadFixArg Catmandu::NotImplemented Catmandu::NoSuchPackage Catmandu::NoSuchFixPackage Catmandu::FixParseError Catmandu::FixError Catmandu::HTTPError</h2> <h2>SEE ALSO</h2>
<p>Throwable</p>
