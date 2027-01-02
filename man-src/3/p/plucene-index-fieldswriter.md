---
title: "Plucene::Index::FieldsWriter(3)"
name: "plucene-index-fieldswriter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-fieldswriter/"
description: "Plucene::Index::FieldsWriter – writes Fields to a Document"
---

<p>Plucene::Index::FieldsWriter – writes Fields to a Document</p> <h2>SYNOPSIS</h2>
<pre><code>        my $writer = Plucene::Index::FieldsWriter-&gt;new(
                $dir_name, $segment, $field_infos);
        $writer-&gt;add_document(Plucene::Document $doc);</code></pre><h2>DESCRIPTION</h2>
<p>This class add documents to the appropriate files.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $writer = Plucene::Index::FieldsWriter-&gt;new(
                $dir_name, $segment, $field_infos);
</pre>
<p>This will create a new Plucene::Index::FieldsWriter object with the passed directory name, segment and field infos.</p> <h3>close</h3>
<pre>        $writer-&gt;close;
</pre> <h3>add_document</h3>
<pre>        $writer-&gt;add_document(Plucene::Document $doc);
</pre>
<p>This will add the passed Plucene::Document.</p>
