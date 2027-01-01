---
title: "Catmandu::Fix::code(3)"
name: "catmandu-fix-code"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-code/"
description: "Catmandu::Fix::code – run arbitrary code as fix"
---

<p>Catmandu::Fix::code – run arbitrary code as fix</p> <h2>SYNOPSIS</h2>
<pre><code>    my $fix = Catmandu::Fix::code-&gt;new( sub {
        my ($data) = @_;
        # ...do something
        return $data;
    });</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix::perlcode, Catmandu::Fix::cmd</p>
