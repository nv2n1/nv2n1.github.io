---
title: "Catmandu::Exporter::MAB2(3)"
name: "catmandu-exporter-mab2"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-mab2/"
description: "Catmandu::Exporter::MAB2 – Package that exports MAB2 data"
---

<p>Catmandu::Exporter::MAB2 – Package that exports MAB2 data</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Exporter::MAB2;
 
    my $exporter = Catmandu::Exporter::MAB2-&gt;new(file =&gt; "mab2.dat", type =&gt; "RAW");
    my $data = {
     record =&gt; [
        ...
        [245, '1', 'a', 'Cross-platform Perl /', 'c', 'Eric F. Johnson.'],
        ...
        ],
    };
 
    $exporter-&gt;add($data);
    $exporter-&gt;commit;</code></pre><h2>Arguments</h2>
<dl> 
<dt>&quot;file&quot;</dt> 
<dd>Path to file with MAB2 records.</dd> 
<dt>&quot;fh&quot;</dt> 
<dd>Open filehandle for file with MAB2 records.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Specify type of MAB2 records: Disk (Diskette), RAW (Band), XML. Default: 001. Optional.</dd> 
<dt>&quot;xml_declaration&quot;</dt> 
<dd>Write XML declaration. Set to 0 or 1. Default: 0. Optional.</dd> 
<dt>&quot;collection&quot;</dt> 
<dd>Wrap records in collection element (&lt;datei&gt;). Set to 0 or 1. Default: 0. Optional.</dd>
</dl> <h2>METHODS</h2> <h3>new(file =&gt; $file | fh =&gt; $filehandle [, type =&gt; XML, xml-declaration =&gt; 1, collection =&gt; 1])</h3>
<p>Create a new Catmandu MAB2 exports which serializes into a $file.</p> <h3>add($data)</h3>
<p>Add record to exporter.</p> <h3><b>commit()</b></h3>
<p>Close collection (optional) and filehandle.</p> <h2>CONFIGURATION</h2>
<p>In addition to the configuration provided by Catmandu::Exporter (&quot;file&quot;, &quot;fh&quot;, etc.) the importer can be configured with the following parameters:</p>
<dl> 
<dt>type</dt> 
<dd>MAB2 syntax variant. See Catmandu::Importer::MAB2.</dd> 
<dt>xml_declaration</dt> 
<dd>Write XML declaration. Set to 0 or 1. Default: 0. Optional.</dd> 
<dt>collection</dt> 
<dd>Wrap records in collection element (&lt;datei&gt;). Set to 0 or 1. Default: 0. Optional.</dd>
</dl> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Johann Rolschewski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
