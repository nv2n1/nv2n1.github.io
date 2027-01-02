---
title: "Catmandu::Exporter::MARC::MiJ(3)"
name: "catmandu-exporter-marc-mij"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-marc-mij/"
description: "Catmandu::Exporter::MARC::MiJ – Exporter for MARC records to MARC in JSON"
---

<p>Catmandu::Exporter::MARC::MiJ – Exporter for MARC records to MARC in JSON</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu convert MARC --type XML to MARC --type MiJ &lt; /foo/bar.xml
    # From Perl
    use Catmandu;
    my $importer = Catmandu-&gt;importer('MARC', file =&gt; "/foo/bar.xml" , type =&gt; 'XML');
    my $exporter = Catmandu-&gt;exporter('MARC', file =&gt; "bar.json", type =&gt; 'MiJ' );
    $exporter-&gt;add($importer);
    $exporter-&gt;commit;</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Write output to a local file given by its path or file handle. Alternatively a scalar reference can be passed to write to a string and a code reference can be used to write to a callback function.</dd> 
<dt>fh</dt> 
<dd>Write the output to an IO::Handle. If not specified, Catmandu::Util::io is used to create the output handle from the &quot;file&quot; argument or by using STDOUT.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to exported items.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the output stream &quot;fh&quot;. Set to &quot;&quot;:utf8&quot;&quot; by default.</dd>
</dl> <h2>METHODS</h2>
<p>See Catmandu::Exporter, Catmandu::Addable, Catmandu::Fixable, Catmandu::Counter, and Catmandu::Logger for a full list of methods.</p> <h2>FORMAT</h2>
<p>The MARC-in-JSON record format contains two fields:</p>

<pre>   * 'leader' - the MARC leader
   * 'fields' - an array of MARC fields
</pre>
<p>Each item in the MARC fields array contains the MARC tag and as value a hash containing three fields:</p>

<pre>   * 'subfields' - an array of MARC subfields
   * 'ind1' - the first indicator of the MARC tag
   * 'ind2' - the second indicator of the MARC tag
</pre>
<p>Each subfield item is an hash containing the MARC subfield tag and its value.</p>
<p>An example of one MARC record in the MiJ serialization format is given below:</p>

<pre>    {
      &quot;leader&quot;: &quot;0000cam  2200000   4500&quot;,
      &quot;fields&quot;: [
        {
          &quot;100&quot;: {
            &quot;subfields&quot;: [
              {
                &quot;a&quot;: &quot;Huberman, Leo,&quot;
              },
              {
                &quot;d&quot;: &quot;1903-1968.&quot;
              }
            ],
            &quot;ind1&quot;: &quot;1&quot;,
            &quot;ind2&quot;: &quot; &quot;
          }
        },
        {
          &quot;700&quot;: {
            &quot;subfields&quot;: [
              {
                &quot;a&quot;: &quot;Sweezy, Paul M.&quot;
              },
              {
                &quot;q&quot;: &quot;(Paul Marlor),&quot;
              },
              {
                &quot;d&quot;: &quot;1910-2004.&quot;
              }
            ],
            &quot;ind1&quot;: &quot;1&quot;,
            &quot;ind2&quot;: &quot; &quot;
          }
        },
        ...
    }
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter</p>
