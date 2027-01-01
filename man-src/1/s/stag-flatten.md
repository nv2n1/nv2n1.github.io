---
title: "stag-flatten(1)"
name: "stag-flatten"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-flatten/"
description: "stag-flatten – turns stag data into a flat table"
---

<p>stag-flatten – turns stag data into a flat table</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-flatten -c name -c person/name dept MyFile.xml</code></pre><h2>DESCRIPTION</h2>
<p>reads in a file in a stag format, and 'flattens' it to a tab-delimited table format. given this data:</p>

<pre>  (company
   (dept
    (name &quot;special-operations&quot;)
    (person
     (name &quot;james-bond&quot;))
    (person
     (name &quot;fred&quot;))))
</pre>
<p>the above command will return a two column table</p>

<pre>  special-operations      james-bond
  special-operations      fred
</pre>
<p>If there are multiple values for the columns within the node, then the cartesian product will be calculated</p> <h2>USAGE</h2>
<pre>  stag-flatten [-p PARSER] [-c COLS] [-c COLS] NODE &lt;file&gt;
</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt>-p|parser FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext <p>xml assumed as default</p> </dd> 
<dt>-c|column COL1,COL2,COL3,..</dt> 
<dd>the name of the columns/elements to write out <p>this can be specified either with multiple -c arguments, or with a comma-seperated (no spaces) list of column (terminal node) names after a single -c</p> </dd> 
<dt>-n|nest</dt> 
<dd>if set, then the output will be a compress repeating values into the same row; each cell in the table will be enclosed by {}, and will contain a comma-delimited set of values</dd>
</dl> <h2>SEE ALSO</h2>
<p>Data::Stag</p>
