---
title: "Catmandu::Fix::marc_in_json(3)"
name: "catmandu-fix-marc_in_json"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-marc_in_json/"
description: "Catmandu::Fix::marc_in_json – transform a Catmandu MARC record into MARC-in-JSON"
---

<p>Catmandu::Fix::marc_in_json – transform a Catmandu MARC record into MARC-in-JSON</p> <h2>SYNOPSIS</h2>
<pre><code>   # Transform a Catmandu MARC 'record' into a MARC-in-JSON record
   marc_in_json()
   # Reverse, transform a MARC-in-JSON record into a Catmandu MARC record
   marc_in_json(reverse:1)</code></pre><h2>DESCRIPTION</h2>
<p>Convert the MARC record into MARC-in-JSON format</p> <h2>METHODS</h2> <h3>marc_in_json( [OPT1:VAL, OPT2: VAL])</h3>
<p>Convert a Catmandu MARC record into the MARC-in-JSON format.</p> <h2>OPTIONS</h2> <h3>reverse: 0|1</h3>
<p>Convert a MARC-in-JSON record back into the Catmandu MARC format.</p> <h2>INLINE</h2>
<p>This Fix can be used inline in a Perl script:</p>

<pre>    use Catmandu::Fix::marc_in_json as =&gt; 'marc_in_json';
    my $data = { record =&gt; [...] };
    $data = marc_in_json($data);
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
