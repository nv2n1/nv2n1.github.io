---
title: "Catmandu::Fix::viaf_match(3)"
name: "catmandu-fix-viaf_match"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-viaf_match/"
description: "Catmandu::Fix::viaf_match – Perform a direct match between a name and a mainHeadingEl from VIAF"
---

<p>Catmandu::Fix::viaf_match – Perform a direct match between a name and a mainHeadingEl from VIAF</p> <h2>SYNOPSIS</h2>
<pre><code>  viaf_match(authorName, -lang:'nl-NL', -fallback_lang:'en-US')</code></pre><h2>DESCRIPTION</h2>
<p>Perform a direct match between a name and a <i>mainHeadingEl</i> and the <i>local.personalNames</i> of a <i>Person</i> in VIAF. The fix will return the <i>prefLabel</i> in the provided &quot;lang&quot;, or &quot;fallback_lang&quot; if one in &quot;lang&quot; does not exist. If &quot;fallback_lang&quot; also doesn't exist, the <i>prefLabel</i> will be empty.</p>
<p>Returns the following data:</p>

<pre>  {
    'dcterms:identifier' =&gt; 'The identifier',
    'guid'               =&gt; 'The VIAF URL',
    'schema:birthDate'   =&gt; 'Birth date, if provided',
    'schema:deathDate'   =&gt; 'Death date, if provided',
    'schema:description' =&gt; 'Description, if provided',
    'skos:prefLabel'     =&gt; 'prefLabel, in lang or fallback_lang'
  }
</pre> <h3>PARAMETERS</h3>
<p><i>Required parameters</i></p>
<dl> 
<dt>&quot;path&quot;</dt> 
<dd>Path to the name.</dd>
</dl>
<p><i>Optional parameters</i></p>
<dl> 
<dt>&quot;lang&quot;</dt> 
<dd>Language of the returned &quot;skos:prefLabel&quot;. Falls back to &quot;fallback_lang&quot; if none was found. Use IETF language tags &lt;https://en.wikipedia.org/wiki/IETF_language_tag&gt;.</dd> 
<dt>&quot;fallback_lang&quot;</dt> 
<dd>Fallback language.</dd>
</dl> <h2>AUTHOR</h2>
<p>Pieter De Praetere &lt;pieter at packed.be &gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017- PACKED vzw</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Catmandu Catmandu::VIAF Catmandu::Store::VIAF Catmandu::Fix::viaf_search</p>
