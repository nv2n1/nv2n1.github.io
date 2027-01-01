---
title: "Catmandu::Fix::export_to_string(3)"
name: "catmandu-fix-export_to_string"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-export_to_string/"
description: "Catmandu::Fix::export_to_string – convert the value of field using a named exporter"
---

<p>Catmandu::Fix::export_to_string – convert the value of field using a named exporter</p> <h2>SYNOPSIS</h2>
<pre><code>    export_to_string(my.field,'YAML')
    export_to_string(my.field2,'JSON')
    export_to_string(my.field3,'CSV', 'sep_char' =&gt; ';' )</code></pre><h2>DESCRIPTION</h2> <h3>export_string( PATH, NAME [, EXPORT_OPTIONS ] )</h3>
<p>This fix uses the function export_to_string of the package Catmandu, but requires the NAME of the exporter.</p>
<p>It expects a HASH or ARRAY as input. Other values are silently ignored.</p>
<dl> 
<dt>PATH</dt> 
 
<dt>NAME</dt> 
<dd>name of the exporter to use. As usual in Catmandu, one can choose: <p>* full package name of the exporter (e.g. 'Catmandu::Exporter::JSON')</p> <p>* short package name of the exporter (e.g. 'JSON')</p> <p>* name of the exporter as declared in the Catmandu configuration</p> </dd> 
<dt>EXPORT_OPTIONS</dt> 
<dd>extra options for the named exporter</dd>
</dl> <h2>AUTHOR</h2>
<p>Nicolas Franck, &quot;&lt;nicolas.franck at ugent.be&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
