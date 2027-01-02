---
title: "Catmandu::Importer::Z3950(3)"
name: "catmandu-importer-z3950"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-z3950/"
description: "Catmandu::Importer::Z3950"
---

<pre>  Catmandu::Importer::Z3950 - Package that imports Z3950 data
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # On the command line
  $ catmandu convert Z3950 --host z3950.loc.gov --port 7090 --databaseName Voyager --query "(title = dinosaur)"
  # From Perl
  use Catmandu;
  my $importer = Catmandu-&gt;importer('Z3950'
          host =&gt; 'z3950.loc.gov',
          port =&gt; 7090,
          databaseName =&gt; "Voyager",
          preferredRecordSyntax =&gt; "USMARC",
          queryType =&gt; 'PQF', # CQL or PQF
          query =&gt; '@attr 1=4 dinosaur'
  );
  my $n = $importer-&gt;each(sub {
    my $hashref = $_[0];
    ...
  });</code></pre><h2>CONFIGURAION</h2>
<dl> 
<dt>host</dt> 
<dd>The Z3950 host name</dd> 
<dt>port</dt> 
<dd>The Z3950 port</dd> 
<dt>user</dt> 
<dd>A user name</dd> 
<dt>password</dt> 
<dd>A password</dd> 
<dt>databaseName</dt> 
<dd>The database to connect to</dd> 
<dt>preferredRecordSyntax</dt> 
<dd>The preferred response format (default: USMARC)</dd> 
<dt>queryType</dt> 
<dd>The queryType (CQL or PQF)</dd> 
<dt>query</dt> 
<dd>The query</dd> 
<dt>handler</dt> 
<dd>The Perl handler to parse the response content. Examples are 'USMARC' and 'UNIMARC'  <pre>   $ catmandu convert Z3950 \
            --user 'XXX' \
            --password 'XXX' \
            --host z3950.bnf.fr \
            --port 2211 \
            --databaseName TOUT-ANA1-UTF8 \
            --preferredRecordSyntax Unimarc \
            --queryType PQF \
            --query '@attr 1=7 9782744024191' \
            --handler UNIMARC
    </pre> </dd>
</dl> <h2>REQUIREMENTS</h2>
<p>This package uses the ZOOM package internally. For more info visit: http://search.cpan.org/~mirk/Net-Z3950-ZOOM-1.28/lib/ZOOM.pod</p>
<p>The ZOOM package has a hard dependency on YAZ toolkit. For more info about YAZ, visit: https://www.indexdata.com/yaz</p>
<p>Installing YAZ: - (osx, using homebrew): brew install yaz - (linux, using yum): yum install yaz libyaz</p> <h2>AUTHOR</h2>
<ul> <li>Wouter Willaert, &quot;&lt;wouterw@inuits.eu&gt;&quot;</li> <li>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach@ugent.be&gt;&quot;</li>
</ul> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>•</dt> 
<dd>Emmanuel Di Pretoro, &quot;edipretoro at gmail.com&quot;</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Iterable</p>
