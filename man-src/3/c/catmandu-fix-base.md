---
title: "Catmandu::Fix::Base(3)"
name: "catmandu-fix-base"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-base/"
description: "Catmandu::Fix::Base – Base role for all code emitting Catmandu fixes"
---

<p>Catmandu::Fix::Base – Base role for all code emitting Catmandu fixes</p> <h2>SYNOPSIS</h2>
<pre><code>    package Catmandu::Fix::my_fix;
    use Catmandu::Sane;
    use Moo;
    with 'Catmandu::Fix::Base';
    sub emit {
        my ($self, $fixer) = @_;
        ....FIXER GENERATING CODE....
    }</code></pre><h2>SEE ALSO</h2>
<p>For more information how to create fixes read the following two blog posts:</p>
<p>http://librecat.org/catmandu/2014/03/14/create-a-fixer.html http://librecat.org/catmandu/2014/03/26/creating-a-fixer-2.html</p>
