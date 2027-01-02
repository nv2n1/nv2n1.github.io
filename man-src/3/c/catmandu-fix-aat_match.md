---
title: "Catmandu::Fix::aat_match(3)"
name: "catmandu-fix-aat_match"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-aat_match/"
description: "Catmandu::Fix::aat_match – Perform a direct match between a term and a Subject in the AAT"
---

<p>Catmandu::Fix::aat_match – Perform a direct match between a term and a Subject in the AAT</p> <h2>SYNOPSIS</h2>
<pre><code>  aat_match(
      path,
      -lang: nl
  )</code></pre><h2>DESCRIPTION</h2>
<p>Perform a direct match between a term and the SPARQL endpoint &lt;http://vocab.getty.edu/sparql&gt; of the AAT. This fix will attempt to find a <i>Subject</i> for which the <i>prefLabel</i> in <i>lang</i> (optional, default &quot;nl&quot;) equals the term. Will return a single item if one is found, or an empty hash if none was found.</p>
<p>Returns the following data:</p>

<pre>  {
    'id'        =&gt; 'The dc:identifier of the Subject',
    'prefLabel' =&gt; 'The prefLabel in the provided language',
    'uri'       =&gt; 'The URI of the Subject'
  }
</pre> <h3>PARAMETERS</h3>
<p><i>Required parameters</i></p>
<dl> 
<dt>&quot;path&quot;</dt> 
<dd>Path to the term.</dd>
</dl>
<p><i>Optional parameters</i></p>
<dl> 
<dt>&quot;lang&quot;</dt> 
<dd>Language of both the <i>prefLabel</i> that is matched and the <i>prefLabel</i> that is returned.</dd>
</dl> <h2>AUTHOR</h2>
<p>Pieter De Praetere &lt;pieter at packed.be &gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017- PACKED vzw</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Catmandu Catmandu::AAT Catmandu::Store::AAT Catmandu::Fix::aat_search</p>
