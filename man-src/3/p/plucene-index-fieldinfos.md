---
title: "Plucene::Index::FieldInfos(3)"
name: "plucene-index-fieldinfos"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-fieldinfos/"
description: "Plucene::Index::FieldInfos – a collection of FieldInfo objects"
---

<p>Plucene::Index::FieldInfos – a collection of FieldInfo objects</p> <h2>SYNOPSIS</h2>
<pre><code>        my $fis = Plucene::Index::FieldInfos-&gt;new($dir_name);
        my $fis = Plucene::Index::FieldInfos-&gt;new($dir_name, $file);
        $fis-&gt;add(Plucene::Document $doc, $indexed);
        $fis-&gt;add(Plucene::Index::FieldInfos $other_fis, $indexed);
        $fis-&gt;add($name, $indexed);
        $fis-&gt;write($path);
        my @fields = $fis-&gt;fields;
        my $field_number = $fis-&gt;field_number($name);
        my   $field_info = $fis-&gt;field_info($name);
        my   $field_name = $fis-&gt;field_name($number);
        my   $num_fields = $fis-&gt;size;</code></pre><h2>DESCRIPTION</h2>
<p>This is a collection of field info objects, which happen to live in the field infos file.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $fis = Plucene::Index::FieldInfos-&gt;new($dir_name);
        my $fis = Plucene::Index::FieldInfos-&gt;new($dir_name, $file);
</pre>
<p>This will create a new Plucene::Index::FieldInfos object with the passed directory and optional filename.</p> <h3>add</h3>
<pre>        $fis-&gt;add(Plucene::Document $doc, $indexed);
        $fis-&gt;add(Plucene::Index::FieldInfos $other_fis, $indexed);
        $fis-&gt;add($name, $indexed);
</pre>
<p>This will add the fields from a Plucene::Document or a Plucene::Index::FieldsInfos to the field infos file.</p>
<p>It is also possible to pass the name of a field and have it added to the file.</p> <h3>field_number</h3>
<pre>        my $field_number = $fis-&gt;field_number($name);
</pre>
<p>This will return the field number of the field with $name. If there is no match, then -1 is returned.</p> <h3>fields</h3>
<pre>        my @fields = $fis-&gt;fields;
</pre>
<p>This will return all the fields.</p> <h3>field_info</h3>
<pre>        my $field_info = $fis-&gt;field_info($name);
</pre>
<p>This will return the field info for the field called $name.</p> <h3>field_name</h3>
<pre>        my $field_name = $fis-&gt;field_name($number);
</pre>
<p>This will return the field name for the field whose number is $number.</p> <h3>size</h3>
<pre>        my $num_fields = $fis-&gt;size;
</pre>
<p>This returns the number of field info objects.</p> <h3>write</h3>
<pre>        $fis-&gt;write($path);
</pre>
<p>This will write the field info objects to $path.</p>
