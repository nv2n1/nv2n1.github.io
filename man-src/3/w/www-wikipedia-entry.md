---
title: "WWW::Wikipedia::Entry(3)"
name: "www-wikipedia-entry"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-wikipedia-entry/"
description: "WWW::Wikipedia::Entry – A class for representing a Wikipedia Entry"
---

<p>WWW::Wikipedia::Entry – A class for representing a Wikipedia Entry</p> <h2>SYNOPSIS</h2>
<pre><code>    my $wiki = WWW::Wikipedia-&gt;new();
    my $entry = $wiki-&gt;search( 'Perl' );
    print $entry-&gt;text();
    my $entry_es = $entry-&gt;language( 'es' );
    print $entry_es-&gt;text();</code></pre><h2>DESCRIPTION</h2>
<p>WWW::Wikipedia::Entry objects are usually created using the <b>search()</b> method on a WWW::Wikipedia object to search for a term. Once you've got an entry object you can then extract pieces of information from the entry using the following methods.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>You probably won't use this one, it's the constructor that is called behind the scenes with the correct arguments by <b>WWW::Wikipedia::search()</b>.</p> <h3><b>text()</b></h3>
<p>The brief text for the entry. This will provide the first paragraph of text; basically everything up to the first heading. Ordinarily this will be what you want to use. When there doesn't appear to be summary text you will be returned the fulltext instead.</p>
<p>If <b>text()</b> returns nothing then you probably are looking at a disambiguation entry, and should use <b>related()</b> to lookup more specific entries.</p> <h3><b>text_basic()</b></h3>
<p>The same as &quot;text()&quot;, but not run through Text::Autoformat.</p> <h3><b>fulltext()</b></h3>
<p>Returns the full text for the entry, which can be extensive.</p> <h3><b>fulltext_basic()</b></h3>
<p>The same as &quot;fulltext()&quot;, but not run through Text::Autoformat.</p> <h3><b>title()</b></h3>
<p>Returns a title of the entry.</p> <h3><b>related()</b></h3>
<p>Returns a list of terms in the wikipedia that are mentioned in the entry text.</p> <h3><b>categories()</b></h3>
<p>Returns a list of categories which the entry is part of. So Perl is part of the Programming languages category.</p> <h3><b>headings()</b></h3>
<p>Returns a list of headings used in the entry.</p> <h3><b>raw()</b></h3>
<p>Returns the raw wikitext for the entry.</p> <h3><b>language()</b></h3>
<p>With no parameters, it will return the current language of the entry. By specifying a two-letter language code, it will return the same entry in that language, if available.</p>
<p>NOTE: Generally, Wikipedia no longer uses language tags stored on a page. Rather, languages are driven from wikidata, which this module does not query. You will find for most pages there are no other languages available, based on how this method currently works..</p> <h3><b>languages()</b></h3>
<p>Returns an array of two letter language codes denoting the languages in which this entry is available.</p> <h2>AUTHORS</h2>
<p>Ed Summers &lt;ehs@pobox.com&gt;</p>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2017 by Ed Summers</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
