---
title: "Plucene::Index::FieldsReader(3)"
name: "plucene-index-fieldsreader"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-fieldsreader/"
description: "Plucene::Index::FieldsReader – read Fields in a Document"
---

<p>Plucene::Index::FieldsReader – read Fields in a Document</p> <h2>SYNOPSIS</h2>
<pre><code>        my $reader = Plucene::Index::FieldsReader-&gt;new(
                $dir_name, $segment, $field_infos);
        my Plucene::Document $doc = $reader-&gt;doc($offset);
        my $size = $reader-&gt;size;</code></pre><h2>DESCRIPTION</h2>
<p>This class gives access to documents within the index.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $reader = Plucene::Index::FieldsReader-&gt;new(
                $dir_name, $segment, $field_infos);
</pre>
<p>This will create a new Plucene::Index::FieldsReader with the passed in directory name, segment and field infos.</p> <h3>size</h3>
<pre>        my $size = $reader-&gt;size;
</pre>
<p>This returns the size.</p> <h3>doc</h3>
<pre>        my Plucene::Document $doc = $reader-&gt;doc($offset);
</pre>
<p>This will return the Plucene::Document object found at the passed in position.</p>
