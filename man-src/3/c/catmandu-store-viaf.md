---
title: "Catmandu::Store::VIAF(3)"
name: "catmandu-store-viaf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-viaf/"
description: "Catmandu::Store::VIAF – Retrieve items from VIAF"
---

<p>Catmandu::Store::VIAF – Retrieve items from VIAF</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu export VIAF --id 102333412 to YAML
    ---
    dcterms:identifier: '102333412'
    guid: http://viaf.org/viaf/102333412
    schema:birthDate: 1775-12-16
    schema:deathDate: 1817-07-18
    schema:description: English novelist
    skos:prefLabel: Jane Austen
    ...
    # From a Catmandu Fix
    lookup_in_store(
        objectName,    # objectName is a field containing the VIAF identifier
        VIAF
    )
    # From Perl code
    use Catmandu;
    my $store = Catmandu-&gt;store('VIAF')-&gt;bag;
    my $item = $store-&gt;get('102333412');
    print $item-&gt;{'skos:prefLabel'} , "\n";  # Jane Austen</code></pre><h2>DESCRIPTION</h2>
<p>A Catmandu::Store::VIAF is a Perl package that can query the &lt;VIAF|http://viaf.org/&gt; authority file.</p>
<p>This store supports only one method &quot;get&quot; to retrieve an AAT record by its identifier</p> <h2>CONFIGURATION</h2> <h3>lang</h3>
<p>The &quot;lang&quot; parameter is optional and defaults to <i>nl-NL</i>. It sets the language of the returned <i>prefLabel</i>. If no <i>prefLabel</i> for the <i>viaf_id</i> in provided <i>lang</i> exists, the <i>prefLabel</i> for the <i>fallback_lang</i> is used.</p> <h3>fallback_lang</h3>
<p>Optional. Default <i>en-US</i>.</p> <h2>METHODS</h2> <h3>new(%configuration)</h3>
<p>Create a new Catmandu::Store::VIAF</p> <h3>get($id)</h3>
<p>Retrieve a VIAF record given an identifier. Returns a record like:</p>

<pre>  {
    'dcterms:identifier' =&gt; 'The identifier',
    'guid'               =&gt; 'The VIAF URL',
    'schema:birthDate'   =&gt; 'Birth date, if provided',
    'schema:deathDate'   =&gt; 'Death date, if provided',
    'schema:description' =&gt; 'Description, if provided',
    'skos:prefLabel'     =&gt; 'prefLabel, in lang or fallback_lang'
  }
</pre> <h3><b>add()</b></h3>
<p>Not supported</p> <h3><b>delete()</b></h3>
<p>Not supported</p> <h3><b>each()</b></h3>
<p>Not supported</p> <h2>AUTHOR</h2>
<p>Pieter De Praetere &lt;pieter at packed.be &gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017- PACKED vzw</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Catmandu Catmandu::VIAF Catmandu::Fix::viaf_search Catmandu::Fix::viaf_match</p>
