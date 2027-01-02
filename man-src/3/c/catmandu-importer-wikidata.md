---
title: "Catmandu::Importer::Wikidata(3)"
name: "catmandu-importer-wikidata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-wikidata/"
description: "Catmandu::Importer::Wikidata – Import from Wikidata"
---

<p>Catmandu::Importer::Wikidata – Import from Wikidata</p> <h2>VERSION</h2>
<p>version 0.06</p> <h2>SYNOPSIS</h2>
<pre><code>    catmandu convert Wikidata --ids Q1,P227
    catmandu convert Wikidata --site dewiki --title Wahnsinn
    echo Q1 | catmandu convert Wikidata
    echo Wahnsinn | catmandu convert Wikidata --site dewiki
    echo dewiki:Wahnsinn | catmandu convert Wikidata
    echo Q1 | catmandu convert Wikidata --fix 'retain_field("labels")'</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Importer queries Wikidata for entities, given by their Wikidata identifier (&quot;Q...&quot;, &quot;P...&quot;) or by a title in some know Wikidata site, such as the English Wikipedia (&quot;enwiki&quot;). The entities are either specified as options (&quot;ids&quot;, &quot;site&quot;, and/pr &quot;title&quot;) or as line-separated input values. By default, the raw JSON structure of each Wikidata entity is returned one by one. Entities not found are returned with the &quot;missing&quot; property set to 1 like this:</p>

<pre>    { &quot;id&quot;: &quot;Q7&quot;, &quot;missing&quot;: &quot;1&quot; }
</pre>
<p>To further process the JSON structure Catmandu::Wikidata contains several Catmandu fixes, e.g. to only retain a selected language.</p> <h2>CONFIGURATION</h2>
<p>This importer extends Catmandu::Importer::getJSON, so it can be configured with options &quot;agent&quot;, &quot;timeout&quot;, &quot;headers&quot;, &quot;proxy&quot;, and &quot;dry&quot;. Additional options include:</p>
<dl> 
<dt>api</dt> 
<dd>Wikidata API base URL. Default is &quot;http://www.wikidata.org/w/api.php&quot;.</dd> 
<dt>ids</dt> 
<dd>A list of Wikidata entitiy/property ids, such as &quot;Q42&quot; and &quot;P19&quot;. Use comma, vertical bar, or space as separator. Read from input stream if no ids, nor titles are specified.</dd> 
<dt>site</dt> 
<dd>Wiki site key for referring to Wikidata entities by title. Default is &quot;enwiki&quot; for English Wikipedia. A list of supported site keys can be queried as part of &lt;https://www.wikidata.org/w/api.php?action=paraminfo&amp;modules=wbgetentities&gt; (unless &lt;https://bugzilla.wikimedia.org/show_bug.cgi?id=58200&gt; is fixed).</dd> 
<dt>title</dt> 
<dd>Title of a page for referring to Wikidata entities. A title is only unique within a selected &quot;site&quot;. One can also prepend the site key to a title separated by colon, e.g. &quot;enwiki:anarchy&quot; for the entity that is titled &quot;anarchy&quot; in the English Wikipedia. Read from input stream if no titles, nor ids are specified.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jakob Voß</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Jakob Voß.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
