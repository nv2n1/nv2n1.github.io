---
title: "Plucene::Index::SegmentInfo(3)"
name: "plucene-index-segmentinfo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-segmentinfo/"
description: "Plucene::Index::SegmentInfo – Information on a Segment"
---

<p>Plucene::Index::SegmentInfo – Information on a Segment</p> <h2>SYNOPSIS</h2>
<pre><code>        my $segment_info = Plucene::Index::SegmentInfo-&gt;new;
        # get
        my $name = $segment_info-&gt;name;
        my $doc_count = $segment_info-&gt;doc_count;
        my $dir = $segment_info-&gt;dir;
        # set
        $segment_info-&gt;name($new_name);
        $segment_info-&gt;doc_count($new_doc_count);
        $segment_info-&gt;dir($new_dir);</code></pre><h2>DESCRIPTION</h2>
<p>This class holds information on a segment.</p>
<p>The index database is composed of 'segments' each stored in a separate file. When you add documents to the index, new segments may be created. You can compact the database and reduce the number of segments by optimizing it.</p> <h2>METHODS</h2> <h3>name / doc_count / dir</h3>
<p>Get / set these attributes.</p>
