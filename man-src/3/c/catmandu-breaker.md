---
title: "Catmandu::Breaker(3)"
name: "catmandu-breaker"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-breaker/"
description: "Catmandu::Breaker – Package that exports data in a Breaker format"
---

<p>Catmandu::Breaker – Package that exports data in a Breaker format</p> <h2>SYNOPSIS</h2>
<pre><code>  # From the command line
  # Using the default breaker
  $ catmandu convert JSON to Breaker &lt; data.json
  # Break a OAI-PMH harvest
  $ catmandu convert OAI --url http://biblio.ugent.be/oai to Breaker
  # Using a MARC breaker
  $ catmandu convert MARC to Breaker --handler marc &lt; data.mrc
  # Using an XML breaker plus create a list of unique record fields
  $ catmandu convert XML --path book to Breaker --handler xml --fields data.fields &lt; t/book.xml &gt; data.breaker
  # Find the usage statistics of fields in the XML file above
  $ catmandu breaker data.breaker
  # Use the list of unique fields in the report
  $ catmandu breaker --fields data.fields data.breaker
  # verbose output
  $ catmandu breaker -v data.breaker
  # The breaker commands needs to know the unique fields in the dataset to build statistics.
  # By default it will scan the whole file for fields. This can be a very
  # time consuming process. With --maxscan one can limit the number of lines
  # in the breaker file that can be scanned for unique fields
  $ catmandu breaker -v --maxscan 1000000 data.breaker
  # Alternatively the fields option can be used to specify the unique fields
  $ catmandu breaker -v --fields 245a,022a data.breaker
  $ cat data.breaker | cut -f 2 | sort -u &gt; data.fields
  $ catmandu breaker -v --fields data.fields data.breaker
  # Export statistics as CSV. See L&lt;Catmandu::Exporter::Stat&gt; for supported formats.
  $ catmandu breaker --as CSV data.breaker</code></pre><h2>DESCRIPTION</h2>
<p>Inspired by the article &quot;Metadata Analysis at the Command-Line&quot; by Mark Phillips in &lt;http://journal.code4lib.org/articles/7818&gt; this exporter breaks metadata records into the Breaker format which can be analyzed further by command line tools.</p> <h2>BREAKER FORMAT</h2>
<p>When breaking a input using 'catmandu convert {format} to Breaker' each metadata fields gets transformed into a 'breaker' format:</p>

<pre>   &lt;record-identifier&gt;&lt;tab&gt;&lt;metadata-field&gt;&lt;tab&gt;&lt;metadata-value&gt;&lt;tab&gt;&lt;metadatavalue&gt;...
</pre>
<p>For the default JSON breaker the input format is broken down into JSON-like Paths. E.g. when give this YAML input:</p>

<pre>    ---
    name: John
    colors:
       - black
       - yellow
       - red
    institution:
       name: Acme
       years:
          - 1949
          - 1950
          - 1951
          - 1952
</pre>
<p>the breaker command 'catmandu convert YAML to Breaker &lt; file.yml' will generate:</p>

<pre>    1 colors[]  black
    1 colors[]  yellow
    1 colors[]  red
    1 institution.name  Acme
    1 institution.years[] 1949
    1 institution.years[] 1950
    1 institution.years[] 1951
    1 institution.years[] 1952
    1 name  John
</pre>
<p>The first column is a counter for each record (or the content of the _id field when present). The second column provides a JSON path to the data (with the array-paths translated to []). The third column is the field value.</p>
<p>One can use this output in combination with Unix tools like &quot;grep&quot;, &quot;sort&quot;, &quot;cut&quot;, etc to inspect the breaker output:</p>

<pre>    $ catmandu convert YAML to Breaker &lt; file.yml | grep 'institution.years'
</pre>
<p>Some input formats, like MARC, the JSON-path format doesn't provide much information which fields are present in the MARC because field names are part of the data. It is then possible to use a special &quot;handler&quot; to create a more verbose breaker output.</p>
<p>For instance, without a special handler:</p>

<pre>    $ catmandu convert MARC to Breaker &lt; t/camel.usmarc
    fol05731351   record[][]  LDR
    fol05731351   record[][]  _
    fol05731351   record[][]  00755cam  22002414a 4500
    fol05731351   record[][]  001
    fol05731351   record[][]  _
    fol05731351   record[][]  fol05731351
    fol05731351   record[][]  082
    fol05731351   record[][]  0
    fol05731351   record[][]  0
    fol05731351   record[][]  a
</pre>
<p>With the special marc handler:</p>

<pre>    $ catmandu convert MARC to Breaker --handler marc &lt; t/camel.usmarc
    fol05731351   LDR 00755cam  22002414a 4500
    fol05731351   001 fol05731351
    fol05731351   003 IMchF
    fol05731351   005 20000613133448.0
    fol05731351   008 000107s2000    nyua          001 0 eng
    fol05731351   010a     00020737
    fol05731351   020a  0471383147 (paper/cd-rom : alk. paper)
    fol05731351   040a  DLC
    fol05731351   040c  DLC
    fol05731351   040d  DLC
</pre>
<p>For the Catmandu::PICA tools a pica handler is available.</p>
<p>For the Catmandu::MAB2 tools a mab handler is available.</p>
<p>For the Catmandu::XML tools an xml handler is available:</p>

<pre>    $ catmandu convert XML --path book to Breaker --handler xml &lt; t/book.xml
</pre> <h2>BREAKER STATISTICS</h2>
<p>Statistical information can be calculated from a breaker output using the 'catmandu breaker' command:</p>

<pre>    $ catmandu convert MARC to Breaker --handler marc &lt; t/camel.usmarc &gt; data.breaker
    $ catmandu breaker data.breaker
    | name | count | zeros | zeros% | min | max | mean | median | mode   | variance | stdev | uniq%| entropy |
    |------|-------|-------|--------|-----|-----|------|--------|--------|----------|-------|------|---------|
    | 001  | 10    | 0     | 0.0    | 1   | 1   | 1    | 1      | 1      | 0        | 0     | 100  | 3.3/3.3 |
    | 003  | 10    | 0     | 0.0    | 1   | 1   | 1    | 1      | 1      | 0        | 0     | 10   | 0.0/3.3 |
    | 005  | 10    | 0     | 0.0    | 1   | 1   | 1    | 1      | 1      | 0        | 0     | 100  | 3.3/3.3 |
    | 008  | 10    | 0     | 0.0    | 1   | 1   | 1    | 1      | 1      | 0        | 0     | 100  | 3.3/3.3 |
    | 010a | 10    | 0     | 0.0    | 1   | 1   | 1    | 1      | 1      | 0        | 0     | 100  | 3.3/3.3 |
    | 020a | 9     | 1     | 10.0   | 0   | 1   | 0.9  | 1      | 1      | 0.09     | 0.3   | 90   | 3.3/3.3 |
    | 040a | 10    | 0     | 0.0    | 1   | 1   | 1    | 1      | 1      | 0        | 0     | 10   | 0.0/3.3 |
    | 040c | 10    | 0     | 0.0    | 1   | 1   | 1    | 1      | 1      | 0        | 0     | 10   | 0.0/3.3 |
    | 040d | 5     | 5     | 50.0   | 0   | 1   | 0.5  | 0.5    | [0, 1] | 0.25     | 0.5   | 10   | 1.0/3.3 |
</pre>
<p>The output table provides statistical information on the usage of fields in the original format. We see that the 001 field was counted 10 times in the data set, but the &quot;040d&quot; value is only present 5 times. The &quot;020a&quot; is empty in 10% (zeros%) of the records. The 001 has very unique values (entropy is maximum), but all &quot;040c&quot; fields contain the same information (entropy is minimum).</p>
<p>See Catmandu::Exporter::Stat for more information about the statistical fields and supported output formats.</p> <h2>MODULES</h2>
<ul> <li>Catmandu::Exporter::Breaker</li> <li>Catmandu::Cmd::breaker</li>
</ul> <h2>SEE ALSO</h2>
<p>Catmandu, Catmandu::MARC, Catmandu::XML, Catmandu::Stat</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Jakob Voss, &quot;nichtich at cpan.org&quot;</p>
<p>Johann Rolschewski, &quot;jorol at cpan.org&quot;</p>
