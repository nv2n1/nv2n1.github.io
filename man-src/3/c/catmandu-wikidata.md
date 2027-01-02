---
title: "Catmandu::Wikidata(3)"
name: "catmandu-wikidata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-wikidata/"
description: "Catmandu::Wikidata – Import from Wikidata for processing with Catmandu"
---

<p>Catmandu::Wikidata – Import from Wikidata for processing with Catmandu</p> <h2>VERSION</h2>
<p>version 0.06</p> <h2>SYNOPSIS</h2>
<pre><code>    catmandu convert Wikidata --items Q42,P19 to JSON --pretty 1
    echo Q42 | catmandu convert Wikidata to JSON --pretty 1
    catmandu convert Wikidata --site enwiki --title "Emma Goldman" to JSON --pretty 1
    catmandu convert Wkidata --title dewiki:Metadaten to JSON --pretty 1
    catmandu convert Wikidata --title "Emma Goldman" \
        --fix "wd_language('en')" to JSON --pretty 1</code></pre><h2>DESCRIPTION</h2>
<p><b>Catmandu::Wikidata</b> provides modules to process data from &lt;http://www.wikidata.org/&gt; within the Catmandu framework. In particular it facilitates access to Wikidata entity record via Catmandu::Importer::Wikidata, the simplification of these records via fixes (wd_language($language), wd_simple(), wd_simple_strings(), and wd_simple_claims()). Other Catmandu modules can be used to further process the records, for instance to load them into a database.</p> <h2>MODULES</h2>
<dl> 
<dt>Catmandu::Importer::Wikidata</dt> 
<dd>Imports entities from &lt;http://www.wikidata.org/&gt;.</dd> 
<dt>Catmandu::Fix::wd_language</dt> 
<dd>Limit string values in a Wikidata entity record to a selected language.</dd> 
<dt>Catmandu::Fix::wd_simple_strings</dt> 
<dd>Simplifies labels, descriptions, and aliases of Wikidata entity record.</dd> 
<dt>Catmandu::Fix::wd_simple_claims</dt> 
<dd>Simplifies claims of a Wikidata entity record.</dd> 
<dt>Catmandu::Fix::wd_simple</dt> 
<dd>Applies Catmandu::Fix::wd_simple_strings and Catmandu::Fix::wd_simple_claims. Further simplifies sitelinks and optionally applies Catmandu::Fix::wd_language.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Background information on Catmandu can be found at &lt;http://librecat.org/&gt;.</p>
<p>Background information on Wikidata can be found at &lt;http://www.wikidata.org/wiki/Wikidata:Introduction&gt;.</p> <h2>AUTHOR</h2>
<p>Jakob Voß</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Jakob Voß.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
