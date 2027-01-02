---
title: "Catmandu::Fix::marc_decode_dollar_subfields(3)"
name: "catmandu-fix-marc_decode_dollar_subfields"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-marc_decode_dollar_subfields/"
description: "Catmandu::Fix::marc_decode_dollar_subfields – decode double encoded dollar subfields"
---

<p>Catmandu::Fix::marc_decode_dollar_subfields – decode double encoded dollar subfields</p> <h2>SYNOPSIS</h2>
<pre><code>    marc_decode_dollar_subfields()</code></pre><h2>DESCRIPTION</h2>
<p>In some environments MARC subfields can contain data values that can be interpreted as subfields itself. E.g. when the 245-$a subfield contains the data:</p>

<pre>   My Title $h subsubfield
</pre>
<p>then the $h = subsubfield will not be accessible with normal MARC processing tools. Use the '<b>marc_decode_dollar_subfields()</b>' fix to re-evaluate all the MARC subfields for these hidden data.</p> <h2>METHODS</h2> <h3><b>marc_decode_dollar_subfields()</b></h3>
<p>Decode double encoded dollar subfields into real MARC subfields.</p> <h2>INLINE</h2>
<p>This Fix can be used inline in a Perl script:</p>

<pre>    use Catmandu::Fix::marc_decode_dollar_subfields as =&gt; 'marc_decode_dollar_subfields';
    my $data = { record =&gt; [...] };
    $data = marc_decode_dollar_subfields($data);
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
