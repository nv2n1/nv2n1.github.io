---
title: "PDF::Builder::Basic::PDF::String(3)"
name: "pdf-builder-basic-pdf-string"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-basic-pdf-string/"
description: "PDF::Builder::Basic::PDF::String – PDF String type objects"
---

<p>PDF::Builder::Basic::PDF::String – PDF String type objects</p>
<p>Superclass for simple objects that are basically stringlike (Number, Name, etc.)</p>
<p>Inherits from PDF::Builder::Basic::PDF::Objind</p> <h2>METHODS</h2> <h3>from_pdf</h3>
<pre>    PDF::Builder::Basic::PDF::String-&gt;from_pdf($string)
</pre>

<p>Creates a new string object (not a full object yet) from a given string. The string is parsed according to input criteria with escaping working.</p> <h3>new</h3>
<pre>    PDF::Builder::Basic::PDF::String-&gt;new($string)
</pre>

<p>Creates a new string object (not a full object yet) from a given string. The string is parsed according to input criteria with escaping working.</p> <h3>convert</h3>
<pre>    $s-&gt;convert($str)
</pre>

<p>Returns $str converted as per criteria for input from PDF file</p> <h3>val</h3>
<pre>    $s-&gt;val()
</pre>

<p>Returns the value of this string (the string itself).</p> <h3>as_pdf</h3>
<pre>    $s-&gt;as_pdf()
</pre>

<p>Returns the string formatted for output as PDF for PDF File object $pdf.</p> <h3>outobjdeep</h3>
<pre>    $s-&gt;outobjdeep($fh, $pdf)
</pre>

<p>Outputs the string in PDF format, complete with necessary conversions.</p>
