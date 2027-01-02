---
title: "Plucene::Index::SegmentTermEnum(3)"
name: "plucene-index-segmenttermenum"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-segmenttermenum/"
description: "Plucene::Index::SegmentTermEnum – Segment term enum"
---

<p>Plucene::Index::SegmentTermEnum – Segment term enum</p> <h2>SYNOPSIS</h2>
<pre><code>        my $seg_term_enum = Plucene::Index::SegmentTermEnum
                -&gt;new(  Plucene::Store::InputStream $i, 
                        Plucene::Index::FieldInfos  $fi, 
                        $is_index);
        my $clone = $seg_term_info-&gt;clone;
        my Plucene::Index::Term $term = $seg_term_enum-&gt;read_term;
        $seg_term_info-&gt;seek($ptr, $position, $term, $term_info);
        $seg_term_enum-&gt;prev;
        $seg_term_enum-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>This is the segment term enum class.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $seg_term_enum = Plucene::Index::SegmentTermEnum
                -&gt;new(  Plucene::Store::InputStream $i, 
                        Plucene::Index::FieldInfos  $fi, 
                        $is_index);
</pre> <h3>term / term_info / index_pointer / size / position / doc_freq / freq_pointer / prox_pointer</h3>
<p>Get / set these attributes.</p> <h3>clone</h3>
<pre>        my $clone = $seg_term_info-&gt;clone;
</pre> <h3>seek</h3>
<pre>        $seg_term_info-&gt;seek($ptr, $position, $term, $term_info);
</pre> <h3>prev / next</h3>
<pre>        $seg_term_enum-&gt;prev;
        $seg_term_enum-&gt;next;
</pre> <h3>read_term</h3>
<pre>        my Plucene::Index::Term $term = $seg_term_enum-&gt;read_term;
</pre>
