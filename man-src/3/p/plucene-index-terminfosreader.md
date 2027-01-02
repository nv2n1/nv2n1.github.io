---
title: "Plucene::Index::TermInfosReader(3)"
name: "plucene-index-terminfosreader"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-terminfosreader/"
description: "Plucene::Index::TermInfosReader – read the term infos file"
---

<p>Plucene::Index::TermInfosReader – read the term infos file</p> <h2>SYNOPSIS</h2>
<pre><code>        my $reader = Plucene::Index::TermInfosReader-&gt;new(
                        $dir_name, $segment, $fis);
        my Plucene::Index::TermInfo $term_info = 
                $reader-&gt;get(Plucene::Index::Term $term);
                
        my Plucene::Index::SegmentTermEnum $enum = 
                $reader-&gt;terms(Plucene::Index::Term $term);</code></pre><h2>DESCRIPTION</h2>
<p>This reads a term infos file.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $reader = Plucene::Index::TermInfosReader-&gt;new(
                        $dir_name, $segment, $fis);
</pre>
<p>This will create a new Plucene::Index::TermInfosReader object with the passed directory name, segment name and field infos.</p> <h3>get</h3>
<pre>        my Plucene::Index::TermInfo $term_info = 
                $reader-&gt;get(Plucene::Index::Term $term);
</pre> <h3>get_int / get_position</h3>
<p>These are never called.</p> <h3>terms</h3>
<pre>        my Plucene::Index::SegmentTermEnum $enum = 
                $reader-&gt;terms(Plucene::Index::Term $term);
</pre>
<p>This will return the Plucene::Index::SegmentTermEnum for the passed-in Plucene::Index::Term.</p>
