---
title: "Catmandu::Fix::marc_xml(3)"
name: "catmandu-fix-marc_xml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-marc_xml/"
description: "Catmandu::Fix::marc_xml – transform a Catmandu MARC record into MARCXML"
---

<p>Catmandu::Fix::marc_xml – transform a Catmandu MARC record into MARCXML</p> <h2>SYNOPSIS</h2>
<pre><code>   # Transforms the 'record' key into a MARCXML string
   marc_xml('record')
   # Transforms the XML in the 'record' key into MARC accessible data
   marc_xml('record',reverse:1)</code></pre><h2>DESCRIPTION</h2>
<p>Convert MARC data into a MARCXML string</p> <h2>METHODS</h2> <h3>marc_xml(PATH,[reverse:1])</h3>
<p>Transform the MARC record found at PATH to MARC XML. If an &quot;reverse&quot; option is given, then XML found at &quot;PATH&quot; will be transformed into an internal MARC format. The MARC representation needs to be stored in the &quot;record&quot; key to be used with other Catmandu::MARC fixes.</p> <h2>INLINE</h2>
<p>This Fix can be used inline in a Perl script:</p>

<pre>    use Catmandu::Fix::marc_xml as =&gt; 'marc_xml';
    my $data = { record =&gt; [...] };
    $data = marc_xml($data);
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
