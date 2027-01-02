---
title: "Plucene::Index::TermInfosWriter(3)"
name: "plucene-index-terminfoswriter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-terminfoswriter/"
description: "Plucene::Index::TermInfosWriter – write to the term infos file"
---

<p>Plucene::Index::TermInfosWriter – write to the term infos file</p> <h2>SYNOPSIS</h2>
<pre><code>        my $writer = Plucene::Index::TermInfosWriter-&gt;new(
                $dir_name, $segment, $field_infos);
        $writer-&gt;add(Plucene::Index::Term $term, 
                        Plucene::Index::TermInfo $term_info);
        $writer-&gt;write_term(Plucene::Index::Term $term);</code></pre><h2>DESCRIPTION</h2>
<p>This will allow for the writing and adding to a term infos file for a particular segment. It also writes the term infos index.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $writer = Plucene::Index::TermInfosWriter-&gt;new(
                $dir_name, $segment, $field_infos);
</pre>
<p>This will create a new Plucene::Index::TermInfosWriter object.</p> <h3>break_ref</h3>
<p>This will break a circular reference.</p> <h3>add</h3>
<pre>        $writer-&gt;add(Plucene::Index::Term $term, 
                        Plucene::Index::TermInfo $term_info);
</pre>
<p>This will add the term and term info to the term infos file.</p> <h3>write_term</h3>
<pre>        $writer-&gt;write_term(Plucene::Index::Term $term);
</pre>
<p>This will write the term to the term infos file.</p>
