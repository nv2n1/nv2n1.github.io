---
title: "PDF::API2::Basic::PDF::Name(3)"
name: "pdf-api2-basic-pdf-name"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-basic-pdf-name/"
description: "PDF::API2::Basic::PDF::Name – Low-level PDF name object"
---

<p>PDF::API2::Basic::PDF::Name – Low-level PDF name object</p> <h2>METHODS</h2> <h3>PDF::API2::Basic::PDF::Name-&gt;from_pdf($string)</h3>
<p>Creates a new string object (not a full object yet) from a given string. The string is parsed according to input criteria with escaping working, particular to Names.</p> <h3>$n-&gt;convert ($string, $pdf)</h3>
<p>Converts a name into a string by removing the / and converting any hex munging.</p> <h3>$s-&gt;as_pdf ($pdf)</h3>
<p>Returns a name formatted as PDF. $pdf is optional but should be the PDF File object for which the name is intended if supplied.</p> <h3>PDF::API2::Basic::PDF::Name-&gt;string_to_name ($string, $pdf)</h3>
<p>Suitably encode the string $string for output in the File object $pdf (the exact format may depend on the version of $pdf).</p> <h3>PDF::API2::Basic::PDF::Name-&gt;name_to_string ($string, $pdf)</h3>
<p>Suitably decode the string $string as read from the File object $pdf (the exact decoding may depend on the version of $pdf). Principally, undo the hex encoding for PDF versions &gt; 1.1.</p>
