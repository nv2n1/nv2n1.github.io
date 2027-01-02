---
title: "timew-export(1)"
name: "timew-export"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-export/"
description: "timew-export – export tracked time in JSON"
---

<p>timew-export – export tracked time in JSON</p> <h2>SYNOPSIS</h2>
<pre><code>timew export [ &lt;id&gt;... | ([&lt;range&gt;] [&lt;tag&gt;...]) ]</code></pre><h2>DESCRIPTION</h2>
<p>Exports all the tracked time in JSON format.</p>
<p>Supply either a list of interval IDs, or a range and/or tag filter (see <b>timew-ranges</b>(7) and <b>timew-tags</b>(1)) to export only a subset of intervals.</p>
<p>The data is exported as a JSON array of interval objects, each containing the start time, end time, current id, tags, and annotation of the interval, if present.</p> <h2>EXAMPLES</h2>
<p><b>Export all intervals</b></p> <p>Calling the export command without any arguments exports all tracked intervals in JSON format:</p>
 <pre>$ timew export
[
{&quot;id&quot;:2,&quot;start&quot;:&quot;20231001T103000Z&quot;,&quot;end&quot;:&quot;20231001T120000Z&quot;,&quot;tags&quot;:[&quot;work&quot;],&quot;annotation&quot;:&quot;Project work&quot;},
{&quot;id&quot;:1,&quot;start&quot;:&quot;20231001T090000Z&quot;,&quot;end&quot;:&quot;20231001T100000Z&quot;,&quot;tags&quot;:[&quot;work&quot;],&quot;annotation&quot;:&quot;Morning meeting&quot;},
]</pre> <p>In this example, only two intervals are present in the database. The output is sorted by start time, with the oldest interval first.</p> <p><b>Export intervals filtered by range and tag</b></p>  <pre>$ timew export from 2016-01-01 for 3wks tag1
...</pre> <p><b>Export intervals by their ids</b></p>  <pre>$ timew export @1 @3 @7
...</pre>
