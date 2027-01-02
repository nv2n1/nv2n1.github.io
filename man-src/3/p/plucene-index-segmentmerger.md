---
title: "Plucene::Index::SegmentMerger(3)"
name: "plucene-index-segmentmerger"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-segmentmerger/"
description: "Plucene::Index::SegmentMerger – the Segment merger"
---

<p>Plucene::Index::SegmentMerger – the Segment merger</p> <h2>SYNOPSIS</h2>
<pre><code>        my $merger = Plucene::Index::SegmentMerger-&gt;new();
        $merger-&gt;add(Plucene::Index::SegmentReader $reader);
        $merger-&gt;merge;</code></pre><h2>DESCRIPTION</h2>
<p>This is the segment merger class.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $merger = Plucene::Index::SegmentMerger-&gt;new();
</pre>
<p>This will create a new Plucene::Index::SegmentMerger object.</p> <h3>add</h3>
<pre>        $merger-&gt;add(Plucene::Index::SegmentReader $reader);
</pre> <h3>segment_reader</h3> <h3>merge</h3>
<pre>        $merger-&gt;merge;
</pre>
<p>Perform the merging. After the merge, there will be no readers left stored in the merger object.</p>
