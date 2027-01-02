---
title: "Catmandu::Importer::SRU::Parser::raw(3)"
name: "catmandu-importer-sru-parser-raw"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-sru-parser-raw/"
description: "Catmandu::Importer::SRU::Parser::raw – Package transforms SRU responses into a Perl hash"
---

<p>Catmandu::Importer::SRU::Parser::raw – Package transforms SRU responses into a Perl hash</p> <h2>SYNOPSIS</h2>
<pre><code>  my $importer = Catmandu::Importer::SRU-&gt;new(
    base =&gt; 'http://www.unicat.be/sru',
    query =&gt; '(isbn=0855275103 or isbn=3110035170 or isbn=9010017362 or isbn=9014026188)',
    recordSchema =&gt; 'marcxml',
    parser =&gt; 'raw',
  );</code></pre><h2>DESCRIPTION</h2>
<p>Transforms each SRU record into a Perl hash containing the following fields:</p>
<dl> 
<dt>recordSchema</dt> 
<dd>the SRU record schema &lt;http://www.loc.gov/standards/sru/recordSchemas/&gt;</dd> 
<dt>recordPacking</dt> 
<dd>the SRU format (can be 'string' or 'xml')</dd> 
<dt>recordPosition</dt> 
<dd>the result number</dd> 
<dt>recordData</dt> 
<dd>the unparsed record payload</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Importer::SRU::Parser::meta</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p>
