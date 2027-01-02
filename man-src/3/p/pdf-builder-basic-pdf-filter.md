---
title: "PDF::Builder::Basic::PDF::Filter(3)"
name: "pdf-builder-basic-pdf-filter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-basic-pdf-filter/"
description: "PDF::Builder::Basic::PDF::Filter – Abstract superclass for PDF stream filters"
---

<p>PDF::Builder::Basic::PDF::Filter – Abstract superclass for PDF stream filters</p> <h2>SYNOPSIS</h2>
<pre><code>    $f = PDF::Builder::Basic::PDF::Filter-&gt;new();
    $str = $f-&gt;outfilt($str, 1);
    print OUTFILE $str;
    while (read(INFILE, $dat, 4096))
    { $store .= $f-&gt;infilt($dat, 0); }
    $store .= $f-&gt;infilt("", 1);</code></pre><h2>DESCRIPTION</h2>
<p>A Filter object contains state information for the process of outputting and inputting data through the filter. The precise state information stored is up to the particular filter and may range from nothing to whole objects created and destroyed.</p>
<p>Each filter stores different state information for input and output and thus may handle one input filtering process and one output filtering process at the same time.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    PDF::Builder::Basic::PDF::Filter-&gt;new()
</pre>

<p>Creates a new filter object with empty state information ready for processing data both input and output.</p> <h3>infilt</h3>
<pre>    $dat = $f-&gt;infilt($str, $isend)
</pre>

<p>Filters from output to input the data. Notice that &quot;$isend == 0&quot; implies that there is more data to come and so following it $f may contain state information (usually due to the break-off point of $str not being tidy). Subsequent calls will incorporate this stored state information.</p><p>&quot;$isend == 1&quot; implies that there is no more data to follow. The final state of $f will be that the state information is empty. Error messages are most likely to occur here since if there is required state information to be stored following this data, then that would imply an error in the data.</p> <h3>outfilt</h3>
<pre>    $str = $f-&gt;outfilt($dat, $isend)
</pre>

<p>Filter stored data ready for output. Parallels &quot;infilt&quot;.</p>
