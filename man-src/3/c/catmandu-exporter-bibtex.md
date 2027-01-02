---
title: "Catmandu::Exporter::BibTeX(3)"
name: "catmandu-exporter-bibtex"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-bibtex/"
description: "Catmandu::Exporter::BibTeX – a BibTeX exporter"
---

<p>Catmandu::Exporter::BibTeX – a BibTeX exporter</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Exporter::BibTeX;
    my $exporter = Catmandu::Exporter::BibTeX-&gt;new(fix =&gt; 'myfix.txt');
    $exporter-&gt;add_many($arrayref);
    $exporter-&gt;add_many($iterator);
    $exporter-&gt;add_many(sub { });
    $exporter-&gt;add($hashref);
    $exporter-&gt;add({
     type    =&gt; 'book',
     _citekey =&gt; '389-ajk0-1',
     title    =&gt; 'the Zen of {CSS} design',
     author   =&gt; ['Dave Shea','Molley E. Holzschlag'],
     isbn     =&gt; '0-321-30347-4'
    });
    printf "exported %d objects\n" , $exporter-&gt;count;</code></pre><h2>DESCRIPTION</h2>
<p>The BibTeX Catmandu::Exporter requires as input a Perl hash (or a fix) containing BibTeX fields and values as a string or array reference.</p> <h2>SUPPORTED FIELDS</h2>
<p>Two special fields can be set in the Perl hash:</p>
<dl> 
<dt>&quot;type&quot; or &quot;_type&quot;</dt> 
<dd>to describe the document type (article, book, ...). Set to 'misc' by default.</dd> 
<dt>&quot;_citekey&quot; or &quot;_id&quot;</dt> 
<dd>to describt the citation key. The next counter value (starting from 1) is used by default.</dd>
</dl>
<p>The following BibTeX fields are supported. All other fields are ignored.</p>

<pre>    abstract
    address
    author
    booktitle
    chapter
    day
    edition
    editor
    eprint
    howpublished
    institution
    isbn
    issn
    journal
    keywords
    language
    location
    month
    note
    number
    organization
    pages
    publisher
    school
    series
    title
    type
    url
    doi
    volume
    year
</pre> <h2>SEE ALSO</h2>
<p>Use Catmandu::Fix::expand_date to expand a date field with year, month, and day into the corresponding BibTeX fields.</p>
