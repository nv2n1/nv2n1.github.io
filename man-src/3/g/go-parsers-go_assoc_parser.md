---
title: "GO::Parsers::go_assoc_parser(3)"
name: "go-parsers-go_assoc_parser"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-parsers-go_assoc_parser/"
description: "GO::Parsers::go_assoc_parser – do not use this class directly; use GO::Parser"
---

<pre>  GO::Parsers::go_assoc_parser     - syntax parsing of GO gene-association flat files
</pre>  <h2>DESCRIPTION</h2>
<p>do not use this class directly; use GO::Parser</p>
<p>This generates Stag/XML event streams from GO association files. Examples of these files can be found at http://www.geneontology.org, an example of lines from an association file:</p>

<pre>  SGD     S0004660        AAC1            GO:0005743      SGD:12031|PMID:2167309 TAS             C       ADP/ATP translocator    YMR056C gene    taxon:4932 20010118
  SGD     S0004660        AAC1            GO:0006854      SGD:12031|PMID:2167309 IDA             P       ADP/ATP translocator    YMR056C gene    taxon:4932 20010118
</pre>
<p>See &lt;http://www.geneontology.org/GO.annotation.shtml#file&gt;</p>
<p>See &lt;http://www.godatabase.org/dev/xml/dtd/go_assoc-parser-events.dtd&gt; For the DTD of the event stream that is generated</p>
<p>The following stag-schema describes the events that are generated in parsing an assoc file:</p>

<pre>  (assocs
   (dbset+
     (proddb &quot;s&quot;)
     (prod+
       (prodacc &quot;s&quot;)
       (prodsymbol &quot;s&quot;)
       (prodtype &quot;s&quot;)
       (prodtaxa &quot;i&quot;)
       (assoc+
         (assocdate &quot;i&quot;)
         (source_db &quot;s&quot;)
         (termacc &quot;s&quot;)
         (is_not &quot;i&quot;)
         (aspect &quot;s&quot;)
         (evidence+
           (evcode &quot;s&quot;)
           (ref &quot;s&quot;))))))
</pre>
