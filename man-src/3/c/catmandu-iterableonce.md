---
title: "Catmandu::IterableOnce(3)"
name: "catmandu-iterableonce"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-iterableonce/"
description: "Catmandu::IterableOnce – Role for iterable classes that can only iterate once"
---

<p>Catmandu::IterableOnce – Role for iterable classes that can only iterate once</p> <h2>SYNOPSIS</h2>
<pre><code>    package MySingleUseIterator;
    use Moo;
    with 'Catmandu::Iterable';
    with 'Catmandu::Iterableonce';
    sub  generator {
        # ...
    }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Iterable.</p>
