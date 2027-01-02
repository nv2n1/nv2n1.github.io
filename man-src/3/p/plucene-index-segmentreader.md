---
title: "Plucene::Index::SegmentReader(3)"
name: "plucene-index-segmentreader"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-segmentreader/"
description: "Plucene::Index::SegmentReader – the Segment reader"
---

<p>Plucene::Index::SegmentReader – the Segment reader</p> <h2>SYNOPSIS</h2>
<pre><code>        my $seg_reader = 
          Plucene::Index::SegmentReader-&gt;new( Plucene::Index::SegmentInfo $si);
        my @files = $seg_reader-&gt;files;
        my @terms = $seg_reader-&gt;terms;
        my $doc = $seg_reader-&gt;document($id);
        my $doc_freq = $seg_reader-&gt;doc_freq($term);
        my $max_doc = $seg_reader-&gt;max_doc;
        my $norms = $seg_reader-&gt;norms($field, $offset);
        
        my Plucene::Index::SegmentTermDocs $docs 
                = $seg_reader-&gt;term_docs($term);
        
        my Plucene::Index::SegmentTermPositions $pos 
                = $seg_reader-&gt;term_positions($term);
                
        my Plucene::Store::InputStream $stream 
                = $seg_reader-&gt;norm_stream($field);
                
        if ($seg_reader-&gt;is_deleted($id)) {  .. }
        if ($seg_reader-&gt;has_deletions(Plucene::Index::SegmentInfo $si)) 
                {  ... }</code></pre><h2>DESCRIPTION</h2>
<p>The segment reader class.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $seg_reader = 
          Plucene::Index::SegmentReader-&gt;new( Plucene::Index::SegmentInfo $si);
</pre>
<p>This will create a new Plucene::Index::SegmentReader object.</p> <h3>has_deletions</h3>
<pre>        if ($seg_reader-&gt;has_deletions(Plucene::Index::SegmentInfo $si)) 
                {  ... }
</pre> <h3>files</h3>
<pre>        my @files = $seg_reader-&gt;files;
</pre> <h3>terms</h3>
<pre>        my @terms = $seg_reader-&gt;terms;
</pre> <h3>document</h3>
<pre>        my $doc = $seg_reader-&gt;document($id);
</pre> <h3>is_deleted</h3>
<pre>        if ($seg_reader-&gt;is_deleted($id)) {  .. }
</pre> <h3>term_docs</h3>
<pre>        my Plucene::Index::SegmentTermDocs $docs 
                = $seg_reader-&gt;term_docs($term);
</pre>
<p>This will return the Plucene::Index::SegmentTermDocs object for the given term.</p> <h3>term_positions</h3>
<pre>        my Plucene::Index::SegmentTermPositions $pos 
                = $seg_reader-&gt;term_positions($term);
</pre>
<p>This will return the Plucene::Index::SegmentTermPositions object for the given term.</p> <h3>doc_freq</h3>
<pre>        my $doc_freq = $seg_reader-&gt;doc_freq($term);
</pre>
<p>This returns the number of documents containing the passed term.</p> <h3>num_docs</h3>
<pre>        my $num_docs = $seg_reader-&gt;num_docs;
</pre>
<p>This is the number of documents, excluding deleted ones.</p> <h3>max_doc</h3>
<pre>        my $max_doc = $seg_reader-&gt;max_doc;
</pre> <h3>norms</h3>
<pre>        my $norms = $seg_reader-&gt;norms($field, $offset);
</pre>
<p>This returns the byte-encoded normalisation factor for the passed field. This is used by the search code to score documents.</p>
<p>Note we are not using the 'offset' and 'bytes' arguments per the Java. Instead, callers should use substr to put the result of &quot;norms&quot; into the appropriate place in a string.</p> <h3>norm_stream</h3>
<pre>        my Plucene::Store::InputStream $stream 
                = $seg_reader-&gt;norm_stream($field);
</pre>
<p>This will return the Plucene::Store::InputStream for the passed field.</p>
