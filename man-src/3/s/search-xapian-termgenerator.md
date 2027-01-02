---
title: "Search::Xapian::TermGenerator(3)"
name: "search-xapian-termgenerator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-termgenerator/"
description: "Search::Xapian::TermGenerator – Parses a piece of text and generates terms."
---

<p>Search::Xapian::TermGenerator – Parses a piece of text and generates terms.</p> <h2>DESCRIPTION</h2>
<p>This module takes a piece of text and parses it to produce words which are then used to generate suitable terms for indexing. The terms generated are suitable for use with Search::Xapian::Query objects produced by the Search::Xapian::QueryParser class.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Search::Xapian;
  my $doc = new Search::Xapian::Document();
  my $tg = new Search::Xapian::TermGenerator();
  $tg-&gt;set_stemmer(new Search::Xapian::Stem("english"));
  $tg-&gt;set_document($doc);
  $tg-&gt;index_text("The cat sat on the mat");</code></pre><h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>TermGenerator constructor.</dd> 
<dt>set_stemmer &lt;stemmer&gt;</dt> 
<dd>Set the Search::Xapian::Stem object to be used for generating stemmed terms.</dd> 
<dt>set_stopper &lt;stopper&gt;</dt> 
<dd>Set the Search::Xapian::Stopper object to be used for identifying stopwords.</dd> 
<dt>set_document &lt;document&gt;</dt> 
<dd>Set the Search::Xapian::Document object to index terms into.</dd> 
<dt>get_document &lt;document&gt;</dt> 
<dd>Get the currently set Search::Xapian::Document object.</dd> 
<dt>index_text &lt;text&gt; [&lt;wdf_inc&gt; [&lt;prefix&gt;]]</dt> 
<dd>Indexes the text in string &lt;text&gt;. The optional parameter &lt;wdf_inc&gt; sets the wdf increment (default 1). The optional parameter &lt;prefix&gt; sets the term prefix to use (default is no prefix).</dd> 
<dt>index_text_without_positions &lt;text&gt; [&lt;wdf_inc&gt; [&lt;prefix&gt;]]</dt> 
<dd>Just like index_text, but no positional information is generated. This means that the database will be significantly smaller, but that phrase searching and NEAR won't be supported.</dd> 
<dt>increase_termpos [&lt;delta&gt;]</dt> 
<dd>Increase the termpos used by index_text by &lt;delta&gt; (default 100). <p>This can be used to prevent phrase searches from spanning two unconnected blocks of text (e.g. the title and body text).</p> </dd> 
<dt>get_termpos</dt> 
<dd>Get the current term position.</dd> 
<dt>set_termpos &lt;termpos&gt;</dt> 
<dd>Set the current term position.</dd> 
<dt>get_description</dt> 
<dd>Return a description of this object.</dd>
</dl> <h2>REFERENCE</h2>
<pre>  https://xapian.org/docs/sourcedoc/html/classXapian_1_1TermGenerator.html
</pre>
