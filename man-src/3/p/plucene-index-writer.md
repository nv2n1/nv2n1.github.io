---
title: "Plucene::Index::Writer(3)"
name: "plucene-index-writer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-writer/"
description: "Plucene::Index::Writer – write an index."
---

<p>Plucene::Index::Writer – write an index.</p> <h2>SYNOPSIS</h2>
<pre><code>        my $writer = Plucene::Index::Writer-&gt;new($path, $analyser, $create);
        $writer-&gt;add_document($doc);
        $writer-&gt;add_indexes(@dirs);
        $writer-&gt;optimize; # called before close
        
        my $doc_count = $writer-&gt;doc_count;
        my $mergefactor = $writer-&gt;mergefactor;
        $writer-&gt;set_mergefactor($value);</code></pre><h2>DESCRIPTION</h2>
<p>This is the writer class.</p>
<p>If an index will not have more documents added for a while and optimal search performance is desired, then the &quot;optimize&quot; method should be called before the index is closed.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $writer = Plucene::Index::Writer-&gt;new($path, $analyser, $create);
</pre>
<p>This will create a new Plucene::Index::Writer object.</p>
<p>The third argument to the constructor determines whether a new index is created, or whether an existing index is opened for the addition of new documents.</p> <h3>mergefactor / set_mergefactor</h3>
<pre>        my $mergefactor = $writer-&gt;mergefactor;
        $writer-&gt;set_mergefactor($value);
</pre>
<p>Get / set the mergefactor. It defaults to 5.</p> <h3>doc_count</h3>
<pre>        my $doc_count = $writer-&gt;doc_count;
</pre> <h3>add_document</h3>
<pre>        $writer-&gt;add_document($doc);
</pre>
<p>Adds a document to the index. After the document has been added, a merge takes place if there are more than $Plucene::Index::Writer::mergefactor segments in the index. This defaults to 10, but can be set to whatever value is optimal for your application.</p> <h3>optimize</h3>
<pre>        $writer-&gt;optimize;
</pre>
<p>Merges all segments together into a single segment, optimizing an index for search. This should be the last method called on an indexer, as it invalidates the writer object.</p> <h3>add_indexes</h3>
<pre>        $writer-&gt;add_indexes(@dirs);
</pre>
<p>Merges all segments from an array of indexes into this index.</p>
<p>This may be used to parallelize batch indexing. A large document collection can be broken into sub-collections. Each sub-collection can be indexed in parallel, on a different thread, process or machine. The complete index can then be created by merging sub-collection indexes with this method.</p>
<p>After this completes, the index is optimized.</p>
