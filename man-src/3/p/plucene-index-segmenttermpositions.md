---
title: "Plucene::Index::SegmentTermPositions(3)"
name: "plucene-index-segmenttermpositions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-segmenttermpositions/"
description: "Plucene::Index::SegmentTermPositions – Segment term positions"
---

<p>Plucene::Index::SegmentTermPositions – Segment term positions</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Index::SegmentTermDocs
        $seg_term_pos-&gt;skipping_doc;
        my $next = $seg_term_pos-&gt;next_position;</code></pre><h2>DESCRIPTION</h2>
<p>This is the segment term positions class.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $seg_term_pos = Plucene::Index::SegmentTermPositions
                -&gt;new(Plucene::Index::SegmentReader $seg_reader);
</pre> <h3>close</h3>
<pre>        $seg_term_pos-&gt;close;
</pre> <h3>next_position</h3>
<pre>        my $next = $seg_term_pos-&gt;next_position;
</pre> <h3>skipping_doc</h3>
<pre>        $seg_term_pos-&gt;skipping_doc;
</pre> <h3>read</h3>
<p>This should not be called</p>
