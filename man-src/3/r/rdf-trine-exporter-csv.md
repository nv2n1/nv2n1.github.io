---
title: "RDF::Trine::Exporter::CSV(3)"
name: "rdf-trine-exporter-csv"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-exporter-csv/"
description: "RDF::Trine::Exporter::CSV – Export RDF data to CSV"
---

<p>RDF::Trine::Exporter::CSV – Export RDF data to CSV</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Exporter::CSV version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Exporter::CSV;</code></pre><h2>DESCRIPTION</h2>
<p>The RDF::Trine::Exporter::CSV class provides an API for serializing RDF data to CSV strings and files.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( sep_char =&gt; $sep_char, quote =&gt; $bool )&quot;</dt> 
<dd>Returns a new RDF::Trine::Exporter::CSV object. If $sep_char is provided, it is used as the separator character in CSV serialization, otherwise a comma (&quot;,&quot;) is used.</dd> 
<dt>&quot;serialize_iterator_to_file ( $file, $iterator )&quot;</dt> 
<dd>Serializes the bindings objects produced by $iterator, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_iterator_to_string ( $iterator )&quot;</dt> 
<dd>Serializes the bindings objects produced by $iterator, returning the result as a string.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
