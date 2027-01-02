---
title: "Catmandu::Exporter::Breaker(3)"
name: "catmandu-exporter-breaker"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-breaker/"
description: "Catmandu::Exporter::Breaker – Package that exports OAI-PMH DC in a Breaker format"
---

<p>Catmandu::Exporter::Breaker – Package that exports OAI-PMH DC in a Breaker format</p> <h2>SYNOPSIS</h2>
<pre><code>    # Using the default breaker
    $ catmandu convert JSON to Breaker &lt; data.json
    # Using a OAI_DC breaker
    $ catmandu convert OAI --url http://biblio.ugent.be/oai to Breaker
    # Using a MARCXML breaker
    $ catmandu convert MARC to Breaker --handler marc
    # Using an XML breaker
    $ catmandu convert XML --path book to Breaker --handler xml &lt; t/book.xml &gt; data.breaker
    # Write a fields file containing all unique fields
    $ catmandu convert XML --path book to Breaker --handler xml --fields data.fields &lt; t/book.xml &gt; data.breaker
    # Find the usage statistics of fields in the XML file above
    $ catmandu breaker data.breaker
    # Convert the Breaker format by line into JSON
    $ catmandu convert Breaker &lt; data.breaker
    # Convert the Breaker format by line into JSON using the fields file
    $ catmandu convert Breaker --fields data.fields &lt; data.breaker</code></pre><h2>DESCRIPTION</h2>
<p>Inspired by the article &quot;Metadata Analysis at the Command-Line&quot; by Mark Phillips in &lt;http://journal.code4lib.org/articles/7818&gt; this exporter breaks a metadata records into the Breaker format which can be analyzed further by command line tools.</p> <h2>BREAKER FORMAT</h2>
<pre>   &lt;record-identifier&gt;&lt;tab&gt;&lt;metadata-field&gt;&lt;tab&gt;&lt;metadata-value&gt;
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Importer::Breaker</p>
