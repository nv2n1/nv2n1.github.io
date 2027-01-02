---
title: "Catmandu::Importer::Atom(3)"
name: "catmandu-importer-atom"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-atom/"
description: "Catmandu::Importer::Atom – Package that imports Atom feeds"
---

<p>Catmandu::Importer::Atom – Package that imports Atom feeds</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Importer::Atom;
    my $importer = Catmandu::Importer::Atom-&gt;new(url =&gt; "...");
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });</code></pre><h2>DATA MODEL</h2>
<p>Each parsed Atom entry is transformed into a hash ref:</p>

<pre>    {
        id         =&gt; '...' ,
        title      =&gt; '...' ,
        published  =&gt; '...' , 
        updated    =&gt; '...' ,
        summary    =&gt; '...' ,
        rights     =&gt; '...' ,
        content    =&gt; {
            mode =&gt; '...' ,
            type =&gt; '...' ,
            body =&gt; '...' ,
        } ,
        author     =&gt; {
            name  =&gt; '...' ,
            email =&gt; '...' ,
            uri   =&gt; '...' ,
            homepage =&gt; '...' ,
        } ,
        contributor =&gt; {
            name  =&gt; '...' ,
            email =&gt; '...' ,
            uri   =&gt; '...' ,
            homepage =&gt; '...' ,
        } ,
        category =&gt; [
            { term =&gt; '...' , label =&gt; '...' , scheme =&gt; '....' } ,
        ],
        link =&gt; [
            { rel =&gt; '...' , href =&gt; '...' , hreflang =&gt; '...' ,
              title =&gt; '...' , type =&gt; '...' , length =&gt; '...'} ,
        ],
        &lt;&lt;all other elements are added as name-value pairs&gt;&gt;
    }
</pre> <h2>METHODS</h2> <h3>new(url =&gt; URL,[entries =&gt; [qw(...)])</h3>
<p>Create a new Atom importer for the URL. Optionally provide a entries parameter with the feed items you want to import.</p> <h3>count</h3> <h3>each(&amp;callback)</h3> <h3>...</h3>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited. The Catmandu::Importer::Atom methods are not idempotent: Atom feeds can only be read once.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Iterable</p>
