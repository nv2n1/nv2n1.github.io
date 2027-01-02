---
title: "Plucene::Index::SegmentTermDocs(3)"
name: "plucene-index-segmenttermdocs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-segmenttermdocs/"
description: "Plucene::Index::SegmentTermDocs – Segment term docs"
---

<p>Plucene::Index::SegmentTermDocs – Segment term docs</p> <h2>SYNOPSIS</h2>
<pre><code>        my $seg_term_docs = Plucene::Index::SegmentTermDocs
                -&gt;new(Plucene::Index::SegmentReader $seg_reader);
        
        $seg_term_docs-&gt;seek($term);
        $seg_term_docs-&gt;next;
        $seg_term_docs-&gt;read;
        $seg_term_docs-&gt;skip_to($target);</code></pre><h2>DESCRIPTION</h2>
<p>This is the segment term docs class.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $seg_term_docs = Plucene::Index::SegmentTermDocs
                -&gt;new(Plucene::Index::SegmentReader $seg_reader);
</pre>
<p>This will create a new Plucene::Index::SegmentTermDocs object with the passed segment reader.</p> <h3>parent / freq_stream / freq_count / deleted_docs / doc / freq</h3>
<p>Get / set these attributes.</p> <h3>seek</h3>
<pre>        $seg_term_docs-&gt;seek($term);
</pre> <h3>skipping_doc</h3>
<p>By default this does nothing. You may wish to override it to do something.</p> <h3>next</h3>
<pre>        $seg_term_docs-&gt;next;
</pre> <h3>read</h3>
<pre>        $seg_term_docs-&gt;read;
</pre> <h3>skip_to</h3>
<pre>        $seg_term_docs-&gt;skip_to($target);
</pre>
