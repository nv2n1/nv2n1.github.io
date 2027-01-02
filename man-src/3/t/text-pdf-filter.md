---
title: "Text::PDF::Filter(3)"
name: "text-pdf-filter"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-pdf-filter/"
description: "Text::PDF::ASCII85Decode – Ascii85 filter for PDF streams. Inherits from Text::PDF::Filter"
---

<p>PDF::Filter – Abstract superclass for PDF stream filters</p> <h2>SYNOPSIS</h2>
<pre><code>    $f = Text::PDF::Filter-&gt;new;
    $str = $f-&gt;outfilt($str, 1);
    print OUTFILE $str;
    
    while (read(INFILE, $dat, 4096))
    { $store .= $f-&gt;infilt($dat, 0); }
    $store .= $f-&gt;infilt("", 1);</code></pre><h2>DESCRIPTION</h2>
<p>A Filter object contains state information for the process of outputting and inputting data through the filter. The precise state information stored is up to the particular filter and may range from nothing to whole objects created and destroyed.</p>
<p>Each filter stores different state information for input and output and thus may handle one input filtering process and one output filtering process at the same time.</p> <h2>METHODS</h2> <h3>Text::PDF::Filter-&gt;new</h3>
<p>Creates a new filter object with empty state information ready for processing data both input and output.</p> <h3>$dat = $f-&gt;infilt($str, $isend)</h3>
<p>Filters from output to input the data. Notice that $isend == 0 implies that there is more data to come and so following it $f may contain state information (usually due to the break-off point of $str not being tidy). Subsequent calls will incorporate this stored state information.</p>
<p>$isend == 1 implies that there is no more data to follow. The final state of $f will be that the state information is empty. Error messages are most likely to occur here since if there is required state information to be stored following this data, then that would imply an error in the data.</p> <h3>$str = $f-&gt;outfilt($dat, $isend)</h3>
<p>Filter stored data ready for output. Parallels &quot;infilt&quot;.</p> <h2>NAME</h2>
<p>Text::PDF::ASCII85Decode - Ascii85 filter for PDF streams. Inherits from Text::PDF::Filter</p> <h2>NAME</h2>
<p>Text::PDF::RunLengthDecode - Run Length encoding filter for PDF streams. Inherits from Text::PDF::Filter</p> <h2>NAME</h2>
<p>Text::PDF::ASCIIHexDecode - Ascii Hex encoding (very inefficient) for PDF streams. Inherits from Text::PDF::Filter</p>
