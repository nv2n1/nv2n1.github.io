---
title: "wdq(1)"
name: "wdq"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wdq/"
description: "wdq – command line access to Wikidata Query Service"
---

<p>wdq – command line access to Wikidata Query Service</p> <h2>SYNOPSIS</h2>
<p>Access Wikidata Query Service &lt;https://query.wikidata.org/&gt; via command line to perform SPARQL queries ("query" mode), lookup entities ("lookup"), or search items and properties ("search" or "psearch"):</p><pre><code>  wdq -g en solar system        # search 'solar system' in English
  wdq psearch -g es parte       # search property 'parte' in Spanish
  wdq P361 Q544                 # lookup properties and items
  wdq '?c wdt:P361 wd:Q544'     # query parts of the solar system</code></pre><p>See the manual for details or get help via "wdq help":</p><pre><code>  wdq help options              # list and explain command line options
  wdq help modes                # list and explain request modes
  wdq help output               # explain output control
  wdq help formats              # list and explain output formats
  wdq help ontology             # show Wikidata ontology in a nutshell
  wdq help prefixes             # list RDF prefixes allowed in queries
  wdq help version              # show version of wdq</code></pre><h2>DESCRIPTION</h2>
<p>The command line script &quot;wdq&quot;, included in CPAN module App::wdq, provides a tool to access Wikidata Query Service &lt;https://query.wikidata.org/&gt;. It supports formulation and execution of SPARQL SELECT queries &lt;http://www.w3.org/TR/sparql11-query/#select&gt; to extract selected information from Wikidata or other Wikibase instances.</p> <h2>INSTALLATION</h2>
<p>Perl should already installed at most operating systems. Otherwise get Perl! &lt;https://www.perl.org/get.html&gt;</p> <h3>FROM CPAN</h3>
<p>Install sources from CPAN including all dependencies:</p>

<pre>  cpanm App::wdq
</pre>
<p>First install cpanm &lt;https://github.com/miyagawa/cpanminus/#installation&gt; if missing. If installation of &quot;App::wdq&quot; fails try cpanm option &quot;--notest&quot; or install dependencies as packages as described below.</p> <h3>PREBUILD PACKAGES</h3>
<p>Install dependencies as prebuild packages for your operating system:</p>

<pre>  # Debian based systems e.g. Ubuntu (&gt;= 14.04)
  sudo apt-get install libhttp-tiny-perl librdf-query-perl
  # Windows/ActiveState
  ppm install HTTP-Tiny
  ppm install RDF-Query
</pre>
<p>Then install &quot;wdq&quot; from CPAN as described above or copy the script to some place in your $PATH:</p>

<pre>  wget https://github.com/nichtich/wdq/raw/master/script/wdq
  chmod +x wdq
</pre>
<p>The latter method will not install this documentation.</p> <h2>MODES</h2>
<p>Request mode &quot;query&quot; (default), &quot;lookup&quot;, &quot;serch&quot;, or &quot;psearch&quot; can explicitly be set via first argument or it's guessed from arguments.</p> <h3>query</h3>
<p>Read SPARQL query from STDIN, option &quot;--query|-q&quot;, or argument. Namespace definitions and &quot;SELECT&quot; clause are added if missing.</p>

<pre>  wdq '?c wdt:P361 wd:Q544'
  wdq '{ ?c wdt:P361 wd:Q544 }'                 # equivalent
  wdq 'SELECT * WHERE { ?c wdt:P361 wd:Q544 }'  # equivalent
  wdq &lt; queryfile
</pre> <h3>lookup</h3>
<p>Read Wikidata entity ids, URLs, or Wikimedia project URLs from STDIN or arguments. Result fields are &quot;label&quot;, &quot;description&quot;, and &quot;id&quot;:</p>

<pre>  wdq Q1
  wdq lookup Q1                                 # equivalent
  echo Q1 | wdq lookup                          # equivalent
  wdq http://de.wikipedia.org/wiki/Universum    # same result
</pre> <h3>search / psearch</h3>
<p>Search for items or properties. Result fields are &quot;label&quot;, &quot;id&quot;, &quot;description&quot;, and possibly matched &quot;alias&quot;. Search and result language is read from environment or option &quot;--language&quot;/&quot;-g&quot;:</p>

<pre>  wdq search -g sv Pippi Laangstrump
</pre>
<p>Default output format in search mode is &quot;text&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--query|-q QUERY</dt> 
<dd>Query or query file (&quot;-&quot; for STDIN as default)</dd> 
<dt>--format|-f FORMAT|TEMPLATE</dt> 
<dd>Output format or string template. Call &quot;wdq help formats&quot; for details.</dd> 
<dt>--export EXPORTER</dt> 
<dd>Use a Catmandu exporter as output format.</dd> 
<dt>--no-header|-H</dt> 
<dd>Exclude header in CSV output or other exporter.</dd> 
<dt>--enumerate|-e</dt> 
<dd>Enumerate results by adding a counter variable &quot;n&quot;</dd> 
<dt>--limit INTEGER</dt> 
<dd>Add or override a LIMIT clause to limitate the number of results. Single-digit options such as &quot;-1&quot; can also be used to also set a limit.</dd> 
<dt>--ids|-i</dt> 
<dd>Abbreviate Wikidata identifier URIs as strings.</dd> 
<dt>--language|-g</dt> 
<dd>Language to query labels and descriptions in. Set to the locale by default. This option is currentl only used on lookup mode.</dd> 
<dt>--count|-c VARS</dt> 
<dd>Prepend SPARQL QUERY to count distinct values</dd> 
<dt>--label|-l VARS</dt> 
 
<dt>--description|-d VARS</dt> 
 
<dt>--text|-t VARS</dt> 
<dd>Add label, description, or both. Adds &quot;label&quot;/&quot;description&quot; for variable &quot;id&quot; or &quot;xLabel&quot;/&quot;xDescription&quot; for any &quot;x&quot;.</dd> 
<dt>--ignore</dt> 
<dd>Ignore empty results instead of issuing warning and exit code.</dd> 
<dt>--color|-C</dt> 
<dd>By default output is colored if writing to a terminal. Disable this with &quot;--no-color&quot;, &quot;--monochrome&quot;, or &quot;-M&quot;. Force color with &quot;--color&quot; or &quot;-C&quot;.</dd> 
<dt>--api URL</dt> 
<dd>SPARQL endpoint. Default value: &quot;https://query.wikidata.org/bigdata/namespace/wdq/sparql&quot;</dd> 
<dt>--no-mediawiki|-m</dt> 
<dd>Don't query MediaWiki API to map URLs to Wikidata items.</dd> 
<dt>--no-execute|-n</dt> 
<dd>Don't execute SPARQL queries but show them in expanded form. Useful to validate and pretty-print queries. MediaWiki API requests may be</dd> 
<dt>-N</dt> 
<dd>Don't execute any queries. Same as &quot;--no-mediawiki --no-execute&quot;.</dd> 
<dt>--help|-h|-?</dt> 
<dd>Show usage help</dd> 
<dt>--ontology</dt> 
<dd>Show information about the Wikidata Ontology</dd> 
<dt>--no-default-prefixes</dt> 
<dd>Don't add default namespace prefixes to the SPARQL query</dd> 
<dt>--man</dt> 
<dd>Show detailled manual</dd> 
<dt>--version|-V</dt> 
<dd>Show version if this script</dd>
</dl> <h2>OUTPUT</h2>
<p>Output can be controlled with options &quot;--format&quot;/&quot;-f&quot;, &quot;--export&quot;, &quot;--header&quot;/&quot;--no-header&quot;/&quot;-H&quot;, and &quot;--color&quot;/&quot;--no-color&quot;/&quot;-C&quot;.</p> <h3>Formats</h3>
<p>Option &quot;--format&quot;/&quot;-f&quot; sets an output format or string template:</p>
<dl> 
<dt>&quot;simple&quot; (default in query and lookup mode)</dt> 
<dd>Flat JSON without language tags</dd> 
<dt>&quot;text&quot; (default in search mode)</dt> 
<dd>Print &quot;label&quot;, &quot;alias&quot;, &quot;id&quot; and &quot;description&quot; or &quot;count&quot; when counting. Also sets option &quot;--ids&quot;.</dd> 
<dt>&quot;ldjson&quot;</dt> 
<dd>Line delimited Flat JSON</dd> 
<dt>&quot;csv&quot;</dt> 
<dd>SPARQL Query Results CSV Format. Suppress header with option &quot;--no-header&quot;/&quot;-H&quot;. Use Catmandu CSV exporter for more options</dd> 
<dt>&quot;tsv&quot;</dt> 
<dd>SPARQL Query Results TSV Format</dd> 
<dt>&quot;xml&quot;</dt> 
<dd>SPARQL Query Results XML Format</dd> 
<dt>&quot;json&quot;</dt> 
<dd>SPARQL Query Results JSON Format</dd> 
<dt>&quot;...&quot;</dt> 
<dd>String template. Call &quot;wdq help pretty&quot; for details</dd>
</dl> <h3>Pretty</h3>
<p>Option &quot;--format&quot; can be set to a string template with bracket expressions with optional template parameters (for instance &quot;{id|pre= (|post=)}&quot;).</p>
<dl> 
<dt>style</dt> 
<dd>Highlight &quot;n&quot; name, &quot;v&quot; value, &quot;i&quot; identifier, &quot;t&quot; title, or &quot;e&quot; error</dd> 
<dt>length</dt> 
<dd>Abbreviate long values</dd> 
<dt>align</dt> 
<dd>Use &quot;left&quot; or &quot;right&quot; to align short values to a given &quot;length&quot;</dd> 
<dt>pre/post</dt> 
<dd>Add string before/after value</dd>
</dl> <h3>Export</h3>
<p>Option &quot;--export&quot; sets a Catmandu exporter to create output with. Given the corresponding exporter modules installed, one can write results as &quot;YAML&quot;, Excel (&quot;XLS&quot;), and Markdown table (&quot;Table&quot;) among other formats:</p>

<pre>  wdq --export YAML                               # short form
  wdq --format ldjson | catmandu convert to YAML  # equivalent
</pre>
<p>Use Catmandu config file (&quot;catmandu.yml&quot;) to further configure export. See also tools such as jq &lt;http://stedolan.github.io/jq/&gt; and miller &lt;http://johnkerl.org/miller/&gt; for processing results.</p> <h2>EXAMPLES</h2>
<pre>  # search &quot;solar system&quot; in English (=&gt; Q544)
  wdq -g en solar system
  # search part-of property (=&gt; P361)
  wdq psearch -g en part
  # get all parts of the solar system
  wdq '?c wdt:P361 wd:Q544'
  # look up label and description
  wdq Q42 P9
  # look up German Wikipedia article and get label description in French
  wdq -g fr http://de.wikipedia.org/wiki/Argon
  # get all references used at an item
  wdq 'wd:Q1 ?prop [ prov:wasDerivedFrom ?ref ]'
  # get doctoral advisor graph (academic genealogy) as CSV
  wdq '?student wdt:P184 ?advisor' --ids --format csv
  # print expanded SPARQL query
  wdq -n '?c wdt:P361 wd:Q544'
  # execute query and return first 10 tab-separated values
  wdq -f tsv --limit 10 &lt; query
  # print result as Markdown Table (requires Catmandu::Exporter::Table)
  wdq --export Table &lt; query
  # count instances (P31) of books (Q571)
  wdq --count x '?x wdt:P31 wd:Q571'
  # list types (P279) of Exoplanets (Q44559) with label and description
  wdq '?id wdt:P279 wd:Q44559:' --text id --format text
</pre> <h2>WIKIDATA ONTOLOGY</h2>
<pre>  Entity (item/property)
   wd:Q* &lt;-- owl:sameAs --&gt; wd:Q*
         --&gt; rdfs:label, skos:altLabel, schema:description &quot;*&quot;@*
         --&gt; schema:dateModified, schema:version
         --&gt; wdt:P* &quot;*&quot;, URI, _:blank
         --&gt; p:P* Statement
  Item
   wd:Q* &lt;-- schema:about &lt;http://*.wikipedia.org/wiki/*&gt;
                            --&gt; schema:inLanguage, wikibase:badge
  Property
   wd:P* --&gt; wikibase:propertyType PropertyType
         --&gt; wkibase:directClaim        wdt:P*
         --&gt; wikibase:claim             p:P*
         --&gt; wikibase:statementProperty ps:P*
         --&gt; wikibase:statementValue    psv:P*
         --&gt; wikibase:qualifier         pq:P*
         --&gt; wikibase:qualifierValue    pqv:P*
         --&gt; wikibase:reference         pr:P*
         --&gt; wikibase:referenceValue    prv:P*
         --&gt; wikibase:novalue           wdno:P*
  PropertyType
   wikibase: String, Url, WikibaseItem, WikibaseProperty, CommonsMedia, Math,
             Monolingualtext, GlobeCoordinate, Quantity, Time, ExternalId
  Statement
   wds:* --&gt; wikibase:rank Rank
         --&gt; a wdno:P*
         --&gt; ps:P* &quot;*&quot;, URI, _:blank
         --&gt; psv:P* Value
         --&gt; pq:P* &quot;*&quot;, URI, _:blank
         --&gt; pqv:P* Value
         --&gt; prov:wasDerivedFrom Reference
  Reference
   wdref:* --&gt; pr:P* &quot;*&quot;, URI
           --&gt; prv:P* Value
  Rank
   wikibase: NormalRank, PreferredRank, DeprecatedRank, BestRank
  Value (GlobecoordinateValue/QuantityValue/TimeValue)
   wdv:* --&gt; wikibase: geoLatitude, geoLongitude, geoPrecision, geoGlobe URI
         --&gt; wikibase: timeValue, timePrecision, timeTimezone, timeCalendarModel
         --&gt; wikibase: quantityAmount, quantityUpperBound, quantityLowerBound,
                       quantityUnit URI
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright by Jakob Voss &quot;voss@gbv.de&quot;</p>
<p>Based on a PHP script by Marius Hoch &quot;hoo@online.de&quot; at &lt;https://github.com/mariushoch/asparagus&gt;.</p>
<p>Licensed under GPL 2.0+</p>
