---
title: "PDF::API2::Basic::PDF::String(3)"
name: "pdf-api2-basic-pdf-string"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-basic-pdf-string/"
description: "PDF::API2::Basic::PDF::String – Low-level PDF string object"
---

<p>PDF::API2::Basic::PDF::String – Low-level PDF string object</p> <h2>METHODS</h2> <h3>PDF::API2::Basic::PDF::String-&gt;from_pdf($string)</h3>
<p>Creates a new string object (not a full object yet) from a given string. The string is parsed according to input criteria with escaping working.</p> <h3>PDF::API2::Basic::PDF::String-&gt;new($string)</h3>
<p>Creates a new string object (not a full object yet) from a given string. The string is parsed according to input criteria with escaping working.</p> <h3>$s-&gt;convert($str)</h3>
<p>Returns $str converted as per criteria for input from PDF file</p> <h3>$s-&gt;val</h3>
<p>Returns the value of this string (the string itself).</p> <h3>$-&gt;as_pdf</h3>
<p>Returns the string formatted for output as PDF for PDF File object $pdf.</p> <h3>$s-&gt;outobjdeep</h3>
<p>Outputs the string in PDF format, complete with necessary conversions</p>
