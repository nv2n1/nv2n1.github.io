---
title: "Text::PDF::Name(3)"
name: "text-pdf-name"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-pdf-name/"
description: "Text::PDF::Name – Inherits from Text::PDF::String and stores PDF names (things beginning with /)"
---

<p>Text::PDF::Name – Inherits from Text::PDF::String and stores PDF names (things beginning with /)</p> <h2>METHODS</h2> <h3>Text::PDF::Name-&gt;from_pdf($string)</h3>
<p>Creates a new string object (not a full object yet) from a given string. The string is parsed according to input criteria with escaping working, particular to Names.</p> <h3>$n-&gt;convert ($str, $pdf)</h3>
<p>Converts a name into a string by removing the / and converting any hex munging unless $pdf is supplied and its version is less than 1.2.</p> <h3>$s-&gt;as_pdf ($pdf)</h3>
<p>Returns a name formatted as PDF. $pdf is optional but should be the PDF File object for which the name is intended if supplied.</p> <h3>Text::PDF::Name-&gt;string_to_name ($str, $pdf)</h3>
<p>Suitably encode the string $str for output in the File object $pdf (the exact format may depend on the version of $pdf). Prinicipally, encode certain characters in hex if the version is greater than 1.1.</p> <h3>Text::PDF::Name-&gt;name_to_string ($str, $pdf)</h3>
<p>Suitably decode the string $str as read from the File object $pdf (the exact decoding may depend on the version of $pdf). Principally, undo the hex encoding for PDF versions &gt; 1.1.</p>
