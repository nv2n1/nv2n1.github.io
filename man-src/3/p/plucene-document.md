---
title: "Plucene::Document(3)"
name: "plucene-document"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-document/"
description: "Plucene::Document – The unit of indexing and searching"
---

<p>Plucene::Document – The unit of indexing and searching</p> <h2>SYNOPSIS</h2>
<pre><code>        my $document = Plucene::Document-&gt;new;
        $document-&gt;add( Plucene::Document::Field $field);
        my Plucene::Document::Field $field = $document-&gt;get($field_name);
        
        my Plucene::Document::Fields @fields = $document-&gt;fields;</code></pre><h2>DESCRIPTION</h2>
<p>Documents are the unit of indexing and search, and each document is a set of fields. Each field has a name and a textual value.</p>
<p>A field may be stored with the document, in which case it is returned with search hits on the document. Thus each document should typically contain stored fields which uniquely identify it.</p> <h2>METHODS</h2> <h3>get</h3>
<pre>        my Plucene::Document::Field $field = $document-&gt;get($field_name);
</pre>
<p>This returns the Plucene::Document::Field object of the field with the given name if any exist in this document, or null.</p> <h3>add</h3>
<pre>        $document-&gt;add( Plucene::Document::Field $field);
</pre>
<p>This will add a field to the document.</p> <h3>fields</h3>
<pre>        my Plucene::Document::Field @fields = $document-&gt;fields;
</pre>
<p>This returns an list of all the fields in a document.</p>
