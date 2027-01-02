---
title: "Catmandu::Fix::search_sru(3)"
name: "catmandu-fix-search_sru"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-search_sru/"
description: "Catmandu::Fix::search_sru – use the value as SRU query, and replace it by SRU search result"
---

<p>Catmandu::Fix::search_sru – use the value as SRU query, and replace it by SRU search result</p> <h2>SYNTAX</h2>
<pre> search_sru( &lt;path&gt;, &lt;url&gt; )
  
 search_sru( &lt;path&gt;, &lt;url&gt;, [recordschema:&lt;SCHEMA&gt;], [parser:&lt;PARSER&gt;], [limit:&lt;INTEGER&gt;], [total:&lt;INTEGER&gt;], [fixes:&lt;STRING|FILE&gt;] )
 # From the command line
 $ echo '{&quot;issn&quot;:&quot;1940-5758&quot;}' | catmandu convert JSON to YAML --fix 'search_sru(issn,&quot;http://services.dnb.de/sru/zdb&quot;)'
 $ echo '{&quot;issn&quot;:&quot;dnb.iss = 1164-5563&quot;}' | catmandu convert JSON to YAML --fix 'search_sru(issn, &quot;http://services.dnb.de/sru/zdb&quot;, recordschema:MARC21-xml, parser:marcxml, fixes:&quot;marc_map(245a,dc_title);remove_field(record)&quot;)'
</pre> <h2>PARAMETERS</h2> <h3>path</h3>
<p>The location in the perl hash where the query is stored.</p>
<p>See &quot;PATHS&quot; in Catmandu::Fix for more information about paths.</p> <h3>url</h3>
<p>Base URL of the SRU server.</p> <h3>recordschema</h3>
<p>SRU record schema. Use SRU Explain operation to look up available schema.</p>
<p>Default is 'oai_dc'.</p> <h3>parser</h3>
<p>Controls how records are parsed before importing.</p>
<p>Available parsers: 'marcxml', 'meta', 'mods', 'picaxml', 'raw', 'simple', 'struct'.</p>
<p>Default is 'simple'.</p> <h3>limit</h3>
<p>Maximum number of records to fetch per request.</p>
<p>Default is 10.</p> <h3>total</h3>
<p>Maximum number of records to fetch from a result set.</p> <h3>fixes</h3>
<p>Catmandu::Fix to transform the parsed records of the SRU response.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
<p>Catmandu::SRU</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski &quot;&lt;jorol at cpan.org&gt;&quot;</p>
