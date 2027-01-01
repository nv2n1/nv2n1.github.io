---
title: "PDF::API2::Basic::PDF::Array(3)"
name: "pdf-api2-basic-pdf-array"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-basic-pdf-array/"
description: "PDF::API2::Basic::PDF::Array – Low-level PDF array object"
---

<p>PDF::API2::Basic::PDF::Array – Low-level PDF array object</p> <h2>METHODS</h2> <h3>PDF::Array-&gt;new($parent, @values)</h3>
<p>Creates an array with the given storage parent and an optional list of values to initialise the array with.</p> <h3>$a-&gt;outobjdeep($fh, $pdf)</h3>
<p>Outputs an array as a PDF array to the given filehandle.</p> <h3>$a-&gt;<b>elements()</b></h3>
<p>Returns the contents of the array.</p> <h3>$a-&gt;add_elements(@elements)</h3>
<p>Appends the given elements to the array. An element is only added if it is defined.</p> <h3>$a-&gt;remove_element($element)</h3>
<p>Removes all occurrences of an element from an array.</p> <h3>$a-&gt;<b>val()</b></h3>
<p>Returns a reference to the contents of the array.</p> <h3>$a-&gt;copy($pdf)</h3>
<p>Copies the array with deep-copy on elements which are not full PDF objects with respect to a particular $pdf output context</p>
