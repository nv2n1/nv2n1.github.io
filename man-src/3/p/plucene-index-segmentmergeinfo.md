---
title: "Plucene::Index::SegmentMergeInfo(3)"
name: "plucene-index-segmentmergeinfo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-segmentmergeinfo/"
description: "Plucene::Index::SegmentMergeInfo – Segment Merge information"
---

<p>Plucene::Index::SegmentMergeInfo – Segment Merge information</p> <h2>SYNOPSIS</h2>
<pre><code>        my $seg_merge_info 
                = Plucene::Index::SegmentMergeInfo-&gt;new($b, $te, $r); 
        $seg_merge_info-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>This is the Plucene::Index::SegmentMergeInfo class.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $seg_merge_info = Plucene::Index::SegmentMergeInfo
                -&gt;new($base, Plucene::Index::TermEnum $te, $reader);
</pre>
<p>This will create a new Plucene::Index::SegmentMergerInfo object.</p> <h3>base / reader / term_enum / term / postings / doc_map</h3>
<p>Get / set these attributes.</p> <h3>next</h3>
<pre>        $seg_merge_info-&gt;next;
</pre> <h3>close</h3>
<pre>        $seg_merge_info-&gt;close;
</pre>
