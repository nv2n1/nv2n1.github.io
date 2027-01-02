---
title: "Catmandu::AAT(3)"
name: "catmandu-aat"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-aat/"
description: "Catmandu::AAT – Retrieve items from the AAT"
---

<p>Catmandu::AAT – Retrieve items from the AAT</p> <h2>SYNOPSIS</h2>
<p>This module contains a store to lookup a Subject in the AAT &lt;https://www.getty.edu/research/tools/vocabularies/aat/&gt; using its SPARQL endpoint &lt;http://vocab.getty.edu/sparql&gt;.</p><p>Also included is a fix to match a term to a Subject and a fix to search for a term in the AAT.</p><pre><code>  lookup_in_store(objectName, AAT, lang:nl)
  aat_match(objectName, -lang:nl)
  aat_search(objectName, -lang:nl)</code></pre><h2>DESCRIPTION</h2> <h3>Catmandu::Store::AAT</h3>
<pre>  lookup_in_store(
    objectName,
    AAT,
    lang: nl
  )
</pre>
<p>The &quot;lang&quot; parameter is optional and defaults to <i>nl</i>. It sets the language of the returned <i>prefLabel</i>. If no <i>prefLabel</i> for the <i>Subject</i> in provided <i>lang</i> exists, nothing is returned.</p>
<p>The store takes the &quot;dc:identifier&quot; of a <i>Subject</i> from the AAT and returns the following data:</p>

<pre>  {
    'id'        =&gt; 'The dc:identifier of the Subject',
    'prefLabel' =&gt; 'The prefLabel in the provided language',
    'uri'       =&gt; 'The URI of the Subject'
  }
</pre> <h3>Catmandu::Fix::aat_match</h3>
<pre>  aat_match(
    path,
    -lang: nl
  )
</pre>
<p>A fix that performs a match between a term and a <i>prefLabel</i> of an AAT <i>Subject</i>.</p> <h3>Catmandu::Fix::aat_search</h3>
<pre>  aat_search(
    path,
    -lang: nl
  )
</pre>
<p>A fix that performs a search for a term in the AAT.</p> <h2>AUTHOR</h2>
<p>Pieter De Praetere &lt;pieter at packed.be &gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017- PACKED vzw</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Catmandu Catmandu::Store::AAT Catmandu::Fix::aat_search Catmandu::Fix::aat_match</p>
