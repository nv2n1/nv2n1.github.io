---
title: "PDF::Builder::Basic::PDF::Array(3)"
name: "pdf-builder-basic-pdf-array"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-basic-pdf-array/"
description: "PDF::Builder::Basic::PDF::Array – Corresponds to a PDF array"
---

<p>PDF::Builder::Basic::PDF::Array – Corresponds to a PDF array</p>
<p>Inherits from PDF::Builder::Basic::PDF::Objind</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    PDF::Array-&gt;new($parent, @values)
</pre>

<p>Creates an array with the given storage parent and an optional list of values to initialise the array with.</p> <h3>outobjdeep</h3>
<pre>    $a-&gt;outobjdeep($fh, $pdf)
</pre>

<p>Outputs an array as a PDF array to the given filehandle. It's unusual to need to call this method from user code.</p> <h3>elements</h3>
<pre>    $a-&gt;elements()
</pre>

<p>Returns the contents of the array.</p> <h3>add_elements</h3>
<pre>    $a-&gt;add_elements(@elements)
</pre>

<p>Appends the given elements to the array. An element is only added if it is defined.</p> <h3>remove_element</h3>
<pre>    $a-&gt;remove_element($element)
</pre>

<p>Removes all occurrences of an element from an array.</p> <h3>val</h3>
<pre>    $a-&gt;val()
</pre>

<p>Returns a reference to the contents of the array.</p> <h3>copy</h3>
<pre>    $a-&gt;copy($pdf)
</pre>

<p>Copies the array with deep-copy on elements which are not full PDF objects with respect to a particular $pdf output context.</p>
