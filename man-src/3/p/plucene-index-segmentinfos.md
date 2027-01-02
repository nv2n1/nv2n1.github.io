---
title: "Plucene::Index::SegmentInfos(3)"
name: "plucene-index-segmentinfos"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-segmentinfos/"
description: "Plucene::Index::SegmentInfos – A collection of SegmentInfo objects"
---

<p>Plucene::Index::SegmentInfos – A collection of SegmentInfo objects</p> <h2>SYNOPSIS</h2>
<pre><code>        my $segmentinfos = Plucene::Index::SegmentInfos-&gt;new;
        $segmentinfos-&gt;read($dir);
        $segmentinfos-&gt;write($dir);
        $segmentinfos-&gt;add_element(Plucene::Index::SegmentInfo $segment_info);
        my Plucene::Index::SegmentInfo @segment_info 
                = $segmentinfos-&gt;segments;</code></pre><h2>DESCRIPTION</h2>
<p>This is a collection of Plucene::Index::SegmentInfo objects</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $segmentinfos = Plucene::Index::SegmentInfos-&gt;new;
</pre>
<p>This will create a new (empty) Plucene::Index::SegmentInfos object.</p> <h3>read</h3>
<pre>        $segmentinfos-&gt;read($dir);
</pre>
<p>This will read the segments file from the passed directory.</p> <h3>write</h3>
<pre>        $segmentinfos-&gt;write($dir);
</pre>
<p>This will write the segments info file out.</p> <h3>add_element</h3>
<pre>        $segmentinfos-&gt;add_element(Plucene::Index::SegmentInfo $segment_info);
</pre>
<p>This will add the passed Plucene::Index::SegmentInfo object..</p> <h3>info</h3>
<pre>        my Plucene::Index::SegmentInfo $info 
                = $segmentinfos-&gt;info($segment_no);
</pre>
<p>This will return the Plucene::Index::SegmentInfo object at the passed segment number.</p> <h3>segments</h3>
<pre>        my Plucene::Index::SegmentInfo @segment_info 
                = $segmentinfos-&gt;segments;
</pre>
<p>This returns all the Plucene::Index::SegmentInfo onjects in this segment.</p>
