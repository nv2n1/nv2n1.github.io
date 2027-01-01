---
title: "Catmandu::Importer::Multi(3)"
name: "catmandu-importer-multi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-multi/"
description: "Catmandu::Importer::Multi – Chain multiple importers together"
---

<p>Catmandu::Importer::Multi – Chain multiple importers together</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Importer::Multi;
    my $importer = Catmandu::Importer::Multi-&gt;new(importers =&gt; [
        Catmandu::Importer::Mock-&gt;new,
        Catmandu::Importer::Mock-&gt;new,
    ]);
    my $importer = Catmandu::Importer::Multi-&gt;new(
        'importer1',
        'importer2',
    );
    # return all the items of each importer in turn
    $importer-&gt;each(sub {
        # ...
    });</code></pre><h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p>
