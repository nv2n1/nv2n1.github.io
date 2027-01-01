---
title: "Catmandu::Introduction(3)"
name: "catmandu-introduction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-introduction/"
description: "Catmandu::Introduction – A 5 minute introduction to Catmandu"
---

<p>Catmandu::Introduction – A 5 minute introduction to Catmandu</p> <h2>HELLO WORLD</h2>
<pre>    $ catmandu convert Null --fix 'add_field(hello,world)'
    [{&quot;hello&quot;:&quot;world&quot;}]
</pre>
<p>The example above generates the JSON output &quot;[{&quot;hello&quot;:&quot;world&quot;}]&quot; on the standard output. We asked the Catmandu processor to convert an empty input (&quot;Null&quot;) and add one property &quot;hello&quot; with value &quot;world&quot;.</p>
<p>We can ask Catmandu not to generate the default JSON output but convert to a YAML output:</p>

<pre>    $ catmandu convert Null --fix 'add_field(hello,world)' to YAML
    ---
    hello: world
    ...
</pre> <h2>FORMAT to FORMAT</h2>
<p>Catmandu can be used to convert an input format to an output format. Use the keyword &quot;to&quot; on the command line:</p>

<pre>    $ cat file.yaml
    ---
    hello: world
    ... 
    $ catmandu convert YAML to JSON &lt; file.yaml
    [{&quot;hello&quot;:&quot;world&quot;}]
</pre>
<p>The left part of the &quot;to&quot; keyword is called the &quot;Importer&quot;, the right part of the &quot;to&quot; keyword is called the &quot;Exporter&quot;. Catmandu provides Importers and Exports for many formats.</p> <h2>OPTIONS</h2>
<p>Each Importer and Exporter can have options that change the behavior of conversion. The options can be read using the &quot;perldoc&quot; command on each Importer and Exports:</p>

<pre>    perldoc Catmandu::Importer::YAML
    perldoc Catmandu::Exporter::JSON
</pre>
<p>Note, many formats are available as Importer and Exporter.</p>
<p>As an example, we can use a JSON Exporter option &quot;pretty&quot; to provide a pretty printed version of the JSON:</p>

<pre>    $ catmandu convert YAML to JSON --pretty 1 &lt; file.yaml
    [{ 
        &quot;hello&quot; : &quot;world&quot;
    }]
</pre> <h2>FIX LANGUAGE</h2>
<p>Many data conversions need a mapping from one field to another field plus optional conversions of the data inside these fields. Catmandu provides the &quot;Fix&quot; language to assist in these mappings. A full list Fix functon is available at &lt;https://librecat.org/assets/catmandu_cheat_sheet.pdf&gt;.</p>
<p>Fixes can be provided inline as text argument of the command line &quot;--fix&quot; argument, or as a pointer to a &quot;Fix Script&quot;. A Fix Scripts groups one or more fixes in a file.</p>

<pre>    $ cat example.fix
    add_field('address.street','Walker Street')
    add_field('address.number','15')
    copy_field('colors.2','best_color')
    $ cat data.yaml
    ---
    colors:
    - Red
    - Green
    - Blue
    ...
    $ catmandu convert YAML --fix example.fix to YAML &lt; data.yaml
    ---
    address:
        number: '15'
        street: Walker Street
    best_color: Blue
    colors:
        - Red
        - Green
        - Blue
    ...
</pre>
<p>In the example we created the Fix Script &quot;example.fix&quot; that contains a combination of mappings and data conversion on (nested) data. We run a YAML to YAML conversion using the &quot;example.fix&quot; Fix Script.</p> <h2>SPECIALIZATIONS</h2>
<p>Catmandu was mainly created for data conversions of specialized metadata languages in the field of libraries, archives and museums. One of the specialized Importers (and Export) is the Catmandu::MARC package. This package can read, write and convert MARC files.</p>
<p>For instance, to extract all the titles from an ISO MARC file one could write:</p>

<pre>    $ cat titles.fix
    marc_map('245',title)
    retain(title)
    $ catmandu convert MARC --type ISO --fix titles.fix to CSV &lt; data.mrc
</pre>
<p>The &quot;marc_map&quot; is a specialized Fix function for MARC data. In the example above the 245 field of each MARC record is mapped to the &quot;title&quot; field. The &quot;retain&quot; Fix function keeps only the &quot;title&quot; field in the output.</p> <h2>TUTORIAL</h2>
<p>A 18 day tutorial on Catmandu and the Fix language is available at &lt;https://librecatproject.wordpress.com/tutorial/&gt;.</p>
<p>More information is also available in our wiki &lt;https://github.com/LibreCat/Catmandu/wiki&gt;</p>
