---
title: "Plucene::Document::Field(3)"
name: "plucene-document-field"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-document-field/"
description: "Plucene::Document::Field – A field in a Plucene::Document"
---

<p>Plucene::Document::Field – A field in a Plucene::Document</p> <h2>SYNOPSIS</h2>
<pre><code>        my $field = Plucene::Document::Field-&gt;Keyword($name, $string);
        my $field = Plucene::Document::Field-&gt;Text($name, $string);
        my $field = Plucene::Document::Field-&gt;UnIndexded($name, $string);
        my $field = Plucene::Document::Field-&gt;UnStored($name, $string);</code></pre><h2>DESCRIPTION</h2>
<p>Each Plucene::Document is made up of Plucene::Document::Field objects. Each of these fields can be stored, indexed or tokenised.</p> <h2>FIELDS</h2> <h3>name</h3>
<p>Returns the name of the field.</p> <h3>string</h3>
<p>Returns the value of the field.</p> <h3>is_stored</h3>
<p>Returns true if the field is or will be stored, or false if it was created with &quot;UnStored&quot;.</p> <h3>is_indexed</h3>
<p>Returns true if the field is or will be indexed, or false if it was created with &quot;UnIndexed&quot;.</p> <h3>is_tokenized</h3>
<p>Returns true if the field is or will be tokenized, or false if it was created with &quot;UnIndexed&quot; or &quot;Keyword&quot;.</p> <h2>METHODS</h2> <h3>Keyword</h3>
<pre>        my $field = Plucene::Document::Field-&gt;Keyword($name, $string);
</pre>
<p>This will make a new Plucene::Document::Field object that is stored and indexed, but not tokenised.</p> <h3>UnIndexed</h3>
<pre>        my $field = Plucene::Document::Field-&gt;UnIndexded($name, $string);
</pre>
<p>This will make a new Plucene::Document::Field object that is stored, but not indexed or tokenised.</p> <h3>Text</h3>
<pre>        my $field = Plucene::Document::Field-&gt;Text($name, $string);
</pre>
<p>This will make a new Plucene::Document::Field object that is stored, indexed and tokenised.</p> <h3>UnStored</h3>
<pre>        my $field = Plucene::Document::Field-&gt;UnStored($name, $string);
</pre>
<p>This will make a new Plucene::Document::Field object that isn't stored, but is indexed and tokenised.</p>
