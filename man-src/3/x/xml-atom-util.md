---
title: "XML::Atom::Util(3)"
name: "xml-atom-util"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-atom-util/"
description: "XML::Atom::Util – Utility functions"
---

<p>XML::Atom::Util – Utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Atom::Util qw( iso2dt );
    my $dt = iso2dt($entry-&gt;issued);</code></pre><h2>USAGE</h2> <h3>iso2dt($iso)</h3>
<p>Transforms the ISO-8601 date <i></i><i>$iso</i><i></i> into a <i>DateTime</i> object and returns the <i>DateTime</i> object.</p> <h3>encode_xml($str)</h3>
<p>Encodes characters with special meaning in XML into entities and returns the encoded string.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Please see the <i>XML::Atom</i> manpage for author, copyright, and license information.</p>
