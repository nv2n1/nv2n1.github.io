---
title: "Catmandu::Importer::SRU::Parser::meta(3)"
name: "catmandu-importer-sru-parser-meta"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-sru-parser-meta/"
description: "Catmandu::Importer::SRU::Parser::meta – Package transforms SRU responses metadata into a Perl hash"
---

<p>Catmandu::Importer::SRU::Parser::meta – Package transforms SRU responses metadata into a Perl hash</p> <h2>SYNOPSIS</h2>
<pre><code>  my $importer = Catmandu::Importer::SRU-&gt;new(
    base   =&gt; 'http://www.unicat.be/sru',
    query  =&gt; 'tit=cinema',
    parser =&gt; 'meta',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Importer::SRU::Parser returns a single item with the SRU SearchRetrieve Response Parameters &lt;http://www.loc.gov/standards/sru/sru-1-1.html#responseparameters&gt; of a request.</p>
<dl> 
<dt>version</dt> 
<dd>SRU version of the response, e.g. 1.1.</dd> 
<dt>numberOfRecords</dt> 
<dd>Number of records matched by the query. If the query fails this will be 0.</dd> 
<dt>resultSetId</dt> 
<dd>Identifier for a result set that was created through the execution of the query.</dd> 
<dt>resultSetIdleTime</dt> 
<dd>Number of seconds after which the created result set will be deleted.</dd> 
<dt>nextRecordPosition</dt> 
<dd>Next position within the result set following the final returned record (unless this is the last part of the result set).</dd> 
<dt>diagnostics</dt> 
<dd>An array of diagnostics, each with &quot;uri&quot;, &quot;details&quot; (optional), and &quot;message&quot; (optional).</dd> 
<dt>extraResponseData</dt> 
<dd>Additional, profile specific information.</dd> 
<dt>echoedSearchRetrieveRequest</dt> 
<dd>The request parameters as hash of key-value pairs.</dd>
</dl>
<p>In addition field &quot;requestUrl&quot; contains the full request URL.</p>
