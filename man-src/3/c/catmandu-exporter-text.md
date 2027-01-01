---
title: "Catmandu::Exporter::Text(3)"
name: "catmandu-exporter-text"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-text/"
description: "Catmandu::Exporter::Text – a Text exporter"
---

<p>Catmandu::Exporter::Text – a Text exporter</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Write all field values as a line of Text
    $ catmandu convert JSON to Text --field_sep "," &lt; data.json
    # In a Perl script
    use Catmandu;
    # Print to STDOUT
    my $exporter = Catmandu-&gt;exporter('Text', fix =&gt; 'myfix.txt');
    # Print to file or IO::Handle
    my $exporter = Catmandu-&gt;exporter('Text', file =&gt; '/tmp/out.yml');
    my $exporter = Catmandu-&gt;exporter('Text', file =&gt; $fh);
    $exporter-&gt;add_many($arrayref);
    $exporter-&gt;add_many($iterator);
    $exporter-&gt;add_many(sub { });
    $exporter-&gt;add($hashref);
    printf "exported %d items\n" , $exporter-&gt;count;</code></pre><h2>DESCRIPTION</h2>
<p>This &quot;Catmandu::Exporter&quot; exports items as raw text. All field values found in the data will be contactenated using &quot;field_sep&quot; as delimiter.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Write output to a local file given by its path or file handle. Alternatively a scalar reference can be passed to write to a string and a code reference can be used to write to a callback function.</dd> 
<dt>fh</dt> 
<dd>Write the output to an IO::Handle. If not specified, Catmandu::Util::io is used to create the output handle from the &quot;file&quot; argument or by using STDOUT.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to exported items.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the output stream &quot;fh&quot;. Set to &quot;&quot;:utf8&quot;&quot; by default.</dd> 
<dt>line_sep STR</dt> 
<dd>Use the STR at each end of line. Set to &quot;&quot;\n&quot;&quot; by default.</dd> 
<dt>field_sep STR</dt> 
<dd>Use the STR at each end of a field.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter , Catmandu::Importer::Text</p>
