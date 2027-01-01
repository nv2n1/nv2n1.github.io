---
title: "Font::TTF::Segarr(3)"
name: "font-ttf-segarr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-segarr/"
description: "Font::TTF::Segarr – Segmented array"
---

<p>Font::TTF::Segarr – Segmented array</p> <h2>DESCRIPTION</h2>
<p>Holds data either directly or indirectly as a series of arrays. This class looks after the set of arrays and masks the individual sub-arrays, thus saving a class, we hope.</p> <h2>INSTANCE VARIABLES</h2>
<p>All instance variables do not start with a space.</p>
<p>The segmented array is simply an array of segments</p>
<p>Each segment is a more complex affair:</p>
<dl> 
<dt>START</dt> 
<dd>In terms of the array, the address for the 0th element in this segment.</dd> 
<dt>LEN</dt> 
<dd>Number of elements in this segment</dd> 
<dt>VAL</dt> 
<dd>The array which contains the elements</dd>
</dl> <h2>METHODS</h2> <h3>Font::TTF::Segarr-&gt;new($size)</h3>
<p>Creates a new segmented array with a given data size</p> <h3>$s-&gt;fastadd_segment($start, $is_sparse, @dat)</h3>
<p>Creates a new segment and adds it to the array assuming no overlap between the new segment and any others in the array. $is_sparse indicates whether the passed in array contains &quot;undef&quot;s or not. If false no checking is done (which is faster, but riskier). If equal to 2 then 0 is considered undef as well.</p>
<p>Returns the number of segments inserted.</p> <h3>$s-&gt;add_segment($start, $overwrite, @dat)</h3>
<p>Creates a new segment and adds it to the array allowing for possible overlaps between the new segment and the existing ones. In the case of overlaps, elements from the new segment are deleted unless $overwrite is set in which case the elements already there are over-written.</p>
<p>This method also checks the data coming in to see if it is sparse (i.e. contains undef values). Gaps cause new segments to be created or not to over-write existing values.</p> <h3>$s-&gt;tidy</h3>
<p>Merges any immediately adjacent segments</p> <h3>$s-&gt;at($addr, [$len])</h3>
<p>Looks up the data held at the given address by locating the appropriate segment etc. If $len &gt; 1 then returns an array of values, spaces being filled with undef.</p> <h3>$s-&gt;remove($addr, [$len])</h3>
<p>Removes the item or items from addr returning them as an array or the first value in a scalar context. This is very like &quot;at&quot;, including padding with undef, but it deletes stuff as it goes.</p> <h3>$s-&gt;copy</h3>
<p>Deep copies this array</p> <h3>$s-&gt;copy_seg($seg)</h3>
<p>Creates a deep copy of a segment</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
