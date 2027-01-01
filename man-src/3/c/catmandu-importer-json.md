---
title: "Catmandu::Importer::JSON(3)"
name: "catmandu-importer-json"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-json/"
description: "Catmandu::Importer::JSON – Package that imports JSON data"
---

<p>Catmandu::Importer::JSON – Package that imports JSON data</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    
    $ catmandu convert JSON to YAML &lt; data.json
    # or for faster newline delimited input
    $ catmandu convert JSON --line_delimited 1 to YAML &lt; data.json
    # In a Perl script
    use Catmandu;
    my $importer = Catmandu-&gt;importer('JSON', file =&gt; "/foo/bar.json");
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });</code></pre><h2>DESCRIPTION</h2>
<p>This package imports JSON data. The parser is quite liberal in the input it accepts. You can use the &quot;line_delimited&quot; option to parse &quot;newline delimited JSON&quot; faster:</p>

<pre>    { &quot;recordno&quot;: 1, &quot;name&quot;: &quot;Alpha&quot; }
    { &quot;recordno&quot;: 2, &quot;name&quot;: &quot;Beta&quot; }
    { &quot;recordno&quot;: 3, &quot;name&quot;: &quot;Gamma&quot; }
</pre> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Read input from a local file given by its path. Alternatively a scalar reference can be passed to read from a string.</dd> 
<dt>fh</dt> 
<dd>Read input from an IO::Handle. If not specified, Catmandu::Util::io is used to create the input stream from the &quot;file&quot; argument or by using STDIN.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the input stream &quot;fh&quot;. Set to &quot;:utf8&quot; by default.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to imported items.</dd> 
<dt>line_delimited</dt> 
<dd>Read line-delimited JSON line-by-line with a non-incremental parser.</dd> 
<dt>byte_buffer_size</dt> 
<dd>Number of bytes that is read by each iteration of the incremental parser. Ignored if &quot;line_delinmited&quot; is 1. Default is 256.</dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited. The methods are not idempotent: JSON streams can only be read once.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter::JSON</p>
