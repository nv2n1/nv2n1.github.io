---
title: "PDF::Builder::Basic::PDF::Name(3)"
name: "pdf-builder-basic-pdf-name"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-basic-pdf-name/"
description: "PDF::Builder::Basic::PDF::Name – Stores PDF names (things beginning with /)"
---

<p>PDF::Builder::Basic::PDF::Name – Stores PDF names (things beginning with /)</p>
<p>Inherits from PDF::Builder::Basic::PDF::String</p> <h2>METHODS</h2> <h3>from_pdf</h3>
<pre>    $n = PDF::Builder::Basic::PDF::Name-&gt;from_pdf($string)
</pre>

<p>Creates a new string object (not a full object yet) from a given string. The string is parsed according to input criteria with escaping working, particular to Names.</p> <h3>convert</h3>
<pre>    $n-&gt;convert($string, $pdf)
</pre>

<p>Converts a name into a string by removing the / and converting any hex munging.</p> <h3>as_pdf</h3>
<pre>    $s-&gt;as_pdf($pdf)
</pre>

<p>Returns a name formatted as PDF. $pdf is optional but should be the PDF File object for which the name is intended if supplied.</p> <h3>string_to_name</h3>
<pre>    PDF::Builder::Basic::PDF::Name-&gt;string_to_name($string, $pdf)
</pre>

<p>Suitably encode the string $string for output in the File object $pdf (the exact format may depend on the version of $pdf).</p> <h3>name_to_string</h3>
<pre>    PDF::Builder::Basic::PDF::Name-&gt;name_to_string($string, $pdf)
</pre>

<p>Suitably decode the string $string as read from the File object $pdf (the exact decoding may depend on the version of $pdf). Principally, undo the hex encoding for PDF versions &gt; 1.1.</p>
