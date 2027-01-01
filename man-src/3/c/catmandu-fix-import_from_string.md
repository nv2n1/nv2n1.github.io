---
title: "Catmandu::Fix::import_from_string(3)"
name: "catmandu-fix-import_from_string"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-import_from_string/"
description: "Catmandu::Fix::import_from_string – Import data from a string into an array ref, using a named importer."
---

<p>Catmandu::Fix::import_from_string – Import data from a string into an array ref, using a named importer.</p> <h2>SYNOPSIS</h2>
<pre><code>    #BEFORE: { 'json' =&gt; '[{"name":"Nicolas"}]' }
    #AFTER:  { 'json' =&gt; [{"name":"Nicolas"}] }
    import_from_string('json','JSON')
    #BEFORE: { record =&gt; qq(first_name;name\nNicolas;Franck\nPatrick;Hochstenbach\n) }
    #AFTER:  { record =&gt; [{ "first_name" =&gt; "Nicolas",name =&gt; "Franck" },{ "first_name" =&gt; "Patrick",name =&gt; "Hochstenbach" }] }
    import_from_string('record','CSV', 'sep_char' =&gt; ';')</code></pre><h2>DESCRIPTION</h2> <h3>import_from_string( PATH, NAME [, IMPORT_OPTIONS ] )</h3>
<p>This fix uses the function import_from_string of the package Catmandu, but requires the NAME of the importer.</p>
<p>It always returns an array of hashes.</p>
<dl> 
<dt>PATH</dt> 
 
<dt>NAME</dt> 
<dd>name of the importer to use. As usual in Catmandu, one can choose: <p>* full package name of the importer (e.g. 'Catmandu::Importer::JSON')</p> <p>* short package name of the importer (e.g. 'JSON')</p> <p>* name of the importer as declared in the Catmandu configuration</p> </dd> 
<dt>IMPORT_OPTIONS</dt> 
<dd>extra options for the named importer</dd>
</dl> <h2>AUTHOR</h2>
<p>Nicolas Franck, &quot;&lt;nicolas.franck at ugent.be&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix, Catmandu::Importer</p>
