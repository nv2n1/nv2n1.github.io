---
title: "Text::PDF::Array(3)"
name: "text-pdf-array"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-pdf-array/"
description: "Text::PDF::Array – Corresponds to a PDF array. Inherits from PDF::Objind"
---

<p>Text::PDF::Array – Corresponds to a PDF array. Inherits from PDF::Objind</p> <h2>INSTANCE VARIABLES</h2>
<p>This object is not an array but an associative array containing the array of elements. Thus, there are special instance variables for an array object, beginning with a space</p>
<dl> 
<dt>var</dt> 
<dd>Contains the actual array of elements</dd>
</dl> <h2>METHODS</h2> <h3>PDF::Array-&gt;new($parent, @vals)</h3>
<p>Creates an array with the given storage parent and an optional list of values to initialise the array with.</p> <h3>$a-&gt;outobjdeep($fh, $pdf)</h3>
<p>Outputs an array as a PDF array to the given filehandle.</p> <h3>$a-&gt;removeobj($elem)</h3>
<p>Removes all occurrences of an element from an array.</p> <h3>$a-&gt;elementsof</h3>
<p>Returns a list of all the elements in the array. Notice that this is not the array itself but the elements in the array.</p> <h3>$a-&gt;add_elements</h3>
<p>Appends the given elements to the array. An element is only added if it is defined.</p> <h3>$a-&gt;val</h3>
<p>Returns the value of the array, this is a reference to the actual array containing the elements.</p> <h3>$d-&gt;copy($inpdf, $res, $unique, $outpdf, %opts)</h3>
<p>Copies an object. See <b>Text::PDF::Objind::Copy()</b> for details</p>
