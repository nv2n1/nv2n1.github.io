---
title: "Catmandu::MultiIterator(3)"
name: "catmandu-multiiterator"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-multiiterator/"
description: "Catmandu::MultiIterator – chain multiple iterators together"
---

<p>Catmandu::MultiIterator – chain multiple iterators together</p> <h2>SYNOPSIS</h2>
<pre><code>    my $it = Catmandu::MultiIterator-&gt;new(
        Catmandu::Importer::Mock-&gt;new,
        Catmandu::Importer::Mock-&gt;new,
    );
    # return all the items of each importer in turn
    $it-&gt;each(sub {
        # ...
    });</code></pre><h2>METHODS</h2>
<p>All Catmandu::Iterable methods are available.</p>
