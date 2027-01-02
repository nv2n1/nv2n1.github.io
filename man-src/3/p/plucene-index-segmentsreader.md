---
title: "Plucene::Index::SegmentsReader(3)"
name: "plucene-index-segmentsreader"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-segmentsreader/"
description: "Plucene::Index::SegmentsReader – reads the segments"
---

<p>Plucene::Index::SegmentsReader – reads the segments</p> <h2>SYNOPSIS</h2>
<pre><code>        my $segs_reader = Plucene::Index::SegmentsReader
                -&gt;new($dir, Plucene::Index::SegmentReader @readers);
        my $num_docs = $segs_reader-&gt;num_docs;
        my $doc = $segs_reader-&gt;document($id);
        my $norms = $seg_reader-&gt;norms($field);
        my $doc_freq = $segs_reader-&gt;doc_freq($term);
        my Plucene::Index::SegmentsTermEnum $term_enum 
                = $segs_reader-&gt;terms($term);
        my Plucene::Index::SegmentsTermDocs $term_docs 
                = $segs_reader-&gt;term_docs;
        my Plucene::Index::SegmentsTermPositions $term_positions 
                = $segs_reader-&gt;term_positions;
        
        if ($segs_reader-&gt;is_deleted($id)) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This is the segments reader class.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $segs_reader = Plucene::Index::SegmentsReader
                -&gt;new($dir, Plucene::Index::SegmentReader @readers);
</pre>
<p>This will create a new Plucene::Index::SegmentsReader object with the passed directory and Plucene::Index::SegmentReader objects.</p> <h3>num_docs</h3>
<pre>        my $num_docs = $segs_reader-&gt;num_docs;
</pre>
<p>This will return the number of documents in all the segments in the Reader.</p> <h3>document</h3>
<pre>        my $doc = $segs_reader-&gt;document($id);
</pre>
<p>This will return the document at the passed document id.</p> <h3>is_deleted</h3>
<pre>        if ($segs_reader-&gt;is_deleted($id)) { ... }
</pre> <h3>norms</h3>
<pre>        my $norms = $seg_reader-&gt;norms($field);
</pre>
<p>This returns the norms for the passed field.</p> <h3>terms</h3>
<pre>        my Plucene::Index::SegmentsTermEnum $term_enum 
                = $segs_reader-&gt;terms($term);
</pre>
<p>This will return the Plucene::Index::SegmentsTermEnum onject for the passed in term.</p> <h3>doc_freq</h3>
<pre>        my $doc_freq = $segs_reader-&gt;doc_freq($term);
</pre>
<p>This returns the number of documents containing the passed term.</p> <h3>term_docs</h3>
<pre>        my Plucene::Index::SegmentsTermDocs $term_docs 
                = $segs_reader-&gt;term_docs;
</pre>
<p>This will return the Plucene::Index::SegmentsTermDocs object.</p> <h3>term_positions</h3>
<pre>        my Plucene::Index::SegmentsTermPositions $term_positions 
                = $segs_reader-&gt;term_positions;
</pre>
<p>This will return the Plucene::Index::SegmentsTermPositions object.</p>
