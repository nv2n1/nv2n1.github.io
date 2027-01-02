---
title: "Plucene::Index::Reader(3)"
name: "plucene-index-reader"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-reader/"
description: "Plucene::Index::Reader – Abstract class for accessing an index"
---

<p>Plucene::Index::Reader – Abstract class for accessing an index</p> <h2>DESCRIPTION</h2>
<p>IndexReader is an abstract class, providing an interface for accessing an index. Search of an index is done entirely through this abstract interface, so that any subclass which implements it is searchable.</p>
<p>Concrete subclasses of IndexReader are usually constructed with a call to the static method &quot;open&quot;.</p>
<p>For efficiency, in this API documents are often referred to via document numbers, non-negative integers which each name a unique document in the index. These document numbers are ephemeral--they may change as documents are added to and deleted from an index. Clients should thus not rely on a given document having the same number between sessions.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $reader = Plucene::Index::Reader-&gt;new($dir_name);
</pre>
<p>This will create a new Plucene::Index::Reader with the passed in directory.</p> <h3>open</h3>
<pre>        # If there is only one segment
        my Plucene::Index::SegmentReader $seg_read = $reader-&gt;open;
        # If there are many segments
        my Plucene::Index::SegmentsReader $seg_read = $reader-&gt;open;
</pre>
<p>Returns an IndexReader reading the index in the given Directory.</p> <h3>last_modified</h3>
<pre>        my $last_modified = Plucene::Index::Reader-&gt;last_modified($directory);
</pre> <h3>index_exists</h3>
<pre>        if (Plucene::Index::Reader-&gt;index_exists($directory)){ ... }
</pre> <h3>is_locked</h3>
<pre>        if (Plucene::Index::Reader-&gt;is_locked($directory)){ ... }
</pre> <h3>delete</h3>
<pre>        $reader-&gt;delete($doc);
</pre> <h3>delete_term</h3>
<pre>        $reader-&gt;delete_term($term);
</pre>
<p>This will delete all the documents which contain the passed term.</p> <h3>close</h3>
<pre>        $reader-&gt;close;
</pre> <h3>unlock</h3>
<pre>        $reader-&gt;unlock($directory);
</pre> <h3>num_docs / max_doc / document / is_deleted / norms / terms / doc_freq / term_docs / term_positions / _do_delete / _do_close</h3>
<p>These must be defined in a subclass</p>
