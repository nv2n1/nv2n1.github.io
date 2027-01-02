---
title: "Plucene::Index::TermInfo(3)"
name: "plucene-index-terminfo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-terminfo/"
description: "Plucene::Index::TermInfo – Information on an index term"
---

<p>Plucene::Index::TermInfo – Information on an index term</p> <h2>SYNOPSIS</h2>
<pre><code>        my $term_info = Plucene::Index::TermInfo-&gt;new({
                        doc_freq     =&gt; $doc_freq,
                        freq_pointer =&gt; $freq_pointer,
                        prox_pointer =&gt; $prox_pointer,
        });</code></pre><h2>DESCRIPTION</h2>
<p>This class holds information about an index term.</p> <h2>METHODS</h2> <h3>doc_freq / freq_pointer / prox_pointer</h3>
<p>Get / set term info.</p> <h3>copy_in / clone</h3>
<pre>        $term_info1-&gt;copy_in($term_info2);
        my $term_info1 = $term_info2-&gt;clone;
</pre>
<p>These will make $term_info1 be the same as $term_info2.</p>
