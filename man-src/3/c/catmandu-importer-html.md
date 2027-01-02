---
title: "Catmandu::Importer::HTML(3)"
name: "catmandu-importer-html"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-html/"
description: "Catmandu::Importer::HTML – An HTML importer"
---

<p>Catmandu::Importer::HTML – An HTML importer</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu convert HTML to YAML &lt; ex/test.html
    # From Perl
    use Catmandu;
    my $importer = Catmandu-&gt;importer('HTML',file =&gt; 'ex/test.html');
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });</code></pre><h2>DESCRIPTION</h2>
<p>This is a Catmandu::Importer for converting HTML data using the HTML::TokeParser parser.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Read input from a local file given by its path. Alternatively a scalar reference can be passed to read from a string.</dd> 
<dt>fh</dt> 
<dd>Read input from an IO::Handle. If not specified, Catmandu::Util::io is used to create the input stream from the &quot;file&quot; argument or by using STDIN.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the input stream &quot;fh&quot;. Set to &quot;:utf8&quot; by default.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to imported items.</dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Importer, HTML::TokeParser</p>
