---
title: "Catmandu::Exporter::YAML(3)"
name: "catmandu-exporter-yaml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-yaml/"
description: "Catmandu::Exporter::YAML – a YAML exporter"
---

<p>Catmandu::Exporter::YAML – a YAML exporter</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the commandline
    $ catmandu convert JSON --fix myfixes to YAML &lt; /tmp/data.json
    # From Perl
    use Catmandu;
    # Print to STDOUT
    my $exporter = Catmandu-&gt;exporter('YAML', fix =&gt; 'myfix.txt');
    # Print to file or IO::Handle
    my $exporter = Catmandu-&gt;exporter('YAML', file =&gt; '/tmp/out.yml');
    my $exporter = Catmandu-&gt;exporter('YAML', file =&gt; $fh);
    $exporter-&gt;add_many($arrayref);
    $exporter-&gt;add_many($iterator);
    $exporter-&gt;add_many(sub { });
    $exporter-&gt;add($hashref);
    printf "exported %d items\n" , $exporter-&gt;count;</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Write output to a local file given by its path or file handle. Alternatively a scalar reference can be passed to write to a string and a code reference can be used to write to a callback function.</dd> 
<dt>fh</dt> 
<dd>Write the output to an IO::Handle. If not specified, Catmandu::Util::io is used to create the output handle from the &quot;file&quot; argument or by using STDOUT.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to exported items.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the output stream &quot;fh&quot;. Set to &quot;&quot;:utf8&quot;&quot; by default.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter, Catmandu::Importer::YAML</p>
