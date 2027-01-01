---
title: "Catmandu::Exporter::JSON(3)"
name: "catmandu-exporter-json"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-json/"
description: "Catmandu::Exporter::JSON – a JSON exporter"
---

<p>Catmandu::Exporter::JSON – a JSON exporter</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    catmandu convert YAML to JSON --pretty 1 &lt; input.yml
    # Export in the line-delimited format
    catmandu convert YAML to JSON --line_delimited 1 &lt; input.yml
    # In a Perl script
    use Catmandu;
    my $exporter = Catmandu-&gt;exporter('JSON', fix =&gt; 'myfix.txt');
    $exporter-&gt;add_many($arrayref);
    $exporter-&gt;add_many($iterator);
    $exporter-&gt;add_many(sub { });
    $exporter-&gt;add($hashref);
    printf "exported %d items\n" , $exporter-&gt;count;</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Exporter exports items serialized in JSON format. By default each item is printed condensed on one line.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Write output to a local file given by its path or file handle. Alternatively a scalar reference can be passed to write to a string and a code reference can be used to write to a callback function.</dd> 
<dt>fh</dt> 
<dd>Write the output to an IO::Handle. If not specified, Catmandu::Util::io is used to create the output handle from the &quot;file&quot; argument or by using STDOUT.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to exported items.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the output stream &quot;fh&quot;. Set to &quot;&quot;:utf8&quot;&quot; by default.</dd> 
<dt>pretty</dt> 
<dd>Pretty-print JSON</dd> 
<dt>indent</dt> 
 
<dt>space_before</dt> 
 
<dt>space_after</dt> 
 
<dt>canonical</dt> 
<dd>JSON serialization options</dd> 
<dt>array</dt> 
<dd>Structure the data as a JSON array. Default is 1.</dd> 
<dt>line_delimited</dt> 
<dd>Export items as newline delimited JSON. Default is 0. The &quot;array&quot;, &quot;pretty&quot;, &quot;indent&quot;, &quot;space_before&quot; and &quot;space_after&quot; options will be ignored if &quot;line_delimited&quot; is 1.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter::YAML</p>
