---
title: "Catmandu::Importer::SRU(3)"
name: "catmandu-importer-sru"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-sru/"
description: "Catmandu::Importer::SRU – Package that imports SRU data"
---

<p>Catmandu::Importer::SRU – Package that imports SRU data</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::Importer::SRU;
  my %attrs = (
    base =&gt; 'http://www.unicat.be/sru',
    query =&gt; '(isbn=0855275103 or isbn=3110035170 or isbn=9010017362 or isbn=9014026188)',
    recordSchema =&gt; 'marcxml',
    parser =&gt; 'marcxml'
  );
  my $importer = Catmandu::Importer::SRU-&gt;new(%attrs);
  my $count = $importer-&gt;each(sub {
        my $schema   = $record-&gt;{recordSchema};
        my $packing  = $record-&gt;{recordPacking};
        my $position = $record-&gt;{recordPosition};
        my $data     = $record-&gt;{recordData};
    # ...
  });
  # Using Catmandu::Importer::SRU::Package::marcxml, included in this release
  my $importer = Catmandu::Importer::SRU-&gt;new(
    base =&gt; 'http://www.unicat.be/sru',
    query =&gt; '(isbn=0855275103 or isbn=3110035170 or isbn=9010017362 or isbn=9014026188)',
    recordSchema =&gt; 'marcxml' ,
    parser =&gt; 'marcxml' ,
  );
  # Using a homemade parser
  my $importer = Catmandu::Importer::SRU-&gt;new(
    base =&gt; 'http://www.unicat.be/sru',
    query =&gt; '(isbn=0855275103 or isbn=3110035170 or isbn=9010017362 or isbn=9014026188)',
    recordSchema =&gt; 'marcxml' ,
    parser =&gt; MyParser-&gt;new , # or parser =&gt; '+MyParser'
  );</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Importer imports records via SRU.</p>
<p>SRU diagnostics are emitted as warnings except for parser set to &quot;meta&quot;.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>base</dt> 
<dd>Base URL of the SRU server (required)</dd> 
<dt>query</dt> 
<dd>CQL query (required)</dd> 
<dt>limit</dt> 
<dd>Number of records to fetch in one batch, set to 10 by default. This is translated to SRU request parameter &quot;maximumRecords&quot;. <p>Records are fetched in multiple batches of this size or less.</p> </dd> 
<dt>total</dt> 
<dd>Total number of records this importer may return. <p>Not set by default</p> </dd> 
<dt>recordSchema</dt> 
<dd>Set to &quot;dc&quot; by default</dd> 
<dt>sortkeys</dt> 
<dd>Optional sorting</dd> 
<dt>operation</dt> 
<dd>Set to &quot;searchRetrieve&quot; by default</dd> 
<dt>version</dt> 
<dd>Set to 1.1 by default</dd> 
<dt>userAgent</dt> 
<dd>HTTP user agent, set to &quot;Mozilla/5.0&quot; by default.</dd> 
<dt>http_client</dt> 
<dd>Instance of HTTP::Tiny or compatible class to fetch URLs with.</dd> 
<dt>parser</dt> 
<dd>Controls how records are parsed before importing. The following options are possible:</dd>
</dl> <ul> <li>Instance of a Perl package that implements a &quot;parse&quot; subroutine. See the default value &quot;Catmandu::Importer::SRU::Parser&quot; for an example.</li> <li>Name of a Perl package that implements a &quot;parse&quot; subroutine. The name must be prepended by &quot;+&quot; or it prefixed with &quot;Catmandu::Importer::SRU::Parser::&quot;. For instance &quot;marcxml&quot; will create a &quot;Catmandu::Importer::SRU::Parser::marcxml&quot;.</li> <li>Function reference that gets passed the unparsed record.</li>
</ul>  <h2>METHODS</h2>
<p>All methods of Catmandu::Importer and by this Catmandu::Iterable are inherited. In addition the following methods are provided:</p> <h3>url</h3>
<p>Return the current SRU request URL (useful for debugging).</p> <h2>SEE ALSO</h2>
<p>Catmandu::Importer, Catmandu::Iterable, &lt;http://www.loc.gov/standards/sru/&gt;</p>
