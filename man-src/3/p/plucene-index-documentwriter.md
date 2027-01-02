---
title: "Plucene::Index::DocumentWriter(3)"
name: "plucene-index-documentwriter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-documentwriter/"
description: "Plucene::Index::DocumentWriter – the document writer"
---

<p>Plucene::Index::DocumentWriter – the document writer</p> <h2>SYNOPSIS</h2>
<pre><code>        my $writer = Plucene::Index::DocumentWriter
                -&gt;new($directory, $analyser, $max_field_length);
        $writer-&gt;add_document($segment, $doc);</code></pre><h2>DESCRIPTION</h2>
<p>This is the document writer class.</p> <h3>METHODS</h3> <h3>new</h3>
<pre>        my $writer = Plucene::Index::DocumentWriter
                -&gt;new($directory, $analyser, $max_field_length);
</pre>
<p>This will create a new Plucene::Index::DocumentWriter object with the passed in arguments.</p> <h3>add_document</h3>
<pre>        $writer-&gt;add_document($segment, $doc);
</pre>
