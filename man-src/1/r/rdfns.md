---
title: "rdfns(1)"
name: "rdfns"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdfns/"
description: "rdfns"
---

<pre><code>    # look up namespaces in several formats
    $ rdfns foaf.xmlns foaf.n3 dbpedia.sparql foaf.json
    # look up a prefixed URI
    $ rdfns rdfs:seeAlso
    # look up multiple URIs at a given version
    $ rdfns 20111102 foaf,owl.ttl
    # lookup preferred prefix
    $ rdfns http://www.w3.org/2003/01/geo/wgs84_pos#
    
    # create short name of an URL
    $ rdfns http://purl.org/dc/elements/1.1/title
    # map prefix to preferred prefix
    $ rdfns wgs.prefix
    # show all options and some examples
    $ rdfns --help
    # show version
    $ rdfns --version
    # list available dates
    $ rdfns --dates</code></pre><h2>FORMATS</h2>
<dl> 
<dt>ttl, n3, notation3</dt> 
<dd>RDF/Turtle or Notation3 syntax:  <pre>    @prefix foaf: &lt;http://xmlns.com/foaf/0.1/&gt; .
    </pre> </dd> 
<dt>sparql</dt> 
<dd>SPARQL syntax:  <pre>    PREFIX foaf: &lt;http://xmlns.com/foaf/0.1/&gt;
    </pre> </dd> 
<dt>txt</dt> 
<dd>Tabulator-separated:  <pre>    foaf http://xmlns.com/foaf/0.1/
    </pre> </dd> 
<dt>xmlns</dt> 
<dd>XML namespace declaration  <pre>    xmlns:foaf=&quot;http://xmlns.com/foaf/0.1/&quot;
    </pre> </dd> 
<dt>json</dt> 
<dd>JSON key-values, for instance for JSON-LD. Multiple entries are comma-separated.  <pre>    &quot;foaf&quot;: &quot;http://xmlns.com/foaf/0.1/&quot;
    </pre> </dd> 
<dt>beacon</dt> 
<dd>BEACON format syntax:  <pre>    #PREFIX: http://xmlns.com/foaf/0.1/
    </pre> </dd> 
<dt>prefix</dt> 
<dd>Maps a prefix to its preferred form, this is the shortest and first in alphabetical order. For instance &quot;rdfns wgs84.prefix&quot; returns prefix &quot;geo&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This script is internally implemented in App::rdfns, based on RDF::NS.</p>
