---
title: "Catmandu::Fix::aat_search(3)"
name: "catmandu-fix-aat_search"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-aat_search/"
description: "Catmandu::Fix::aat_search – Perform a search for a term in the AAT"
---

<p>Catmandu::Fix::aat_search – Perform a search for a term in the AAT</p> <h2>SYNOPSIS</h2>
<pre><code>  aat_search(
      path,
      -lang: nl
  )</code></pre><h2>DESCRIPTION</h2>
<p>Perform a search for a term and the SPARQL endpoint &lt;http://vocab.getty.edu/sparql&gt; of the AAT. This fix will attempt to find a <i>Subject</i> that contains a <i>prefLabel</i>, <i>altLabel</i> or a <i>Subject ID</i> containing the searched for term. More details can be found here &lt;http://vocab.getty.edu/doc/#Full_Text_Search&gt; (&quot;luc:term&quot; is used).</p>
<p>Returns an array of results containing the following data:</p>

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
<dd>Language of both the <i>term</i> that is matched and the <i>prefLabel</i> that is returned.</dd>
</dl> <h2>AUTHOR</h2>
<p>Pieter De Praetere &lt;pieter at packed.be &gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017- PACKED vzw</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Catmandu Catmandu::AAT Catmandu::Store::AAT Catmandu::Fix::aat_search</p>
