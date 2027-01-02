---
title: "Text::BibTeX::BibSort(3)"
name: "text-bibtex-bibsort"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bibtex-bibsort/"
description: "Text::BibTeX::BibSort – generate sort keys for bibliographic entries"
---

<p>Text::BibTeX::BibSort – generate sort keys for bibliographic entries</p> <h2>SYNOPSIS</h2>
<pre><code>   # Assuming $entry comes from a database of the 'Bib' structure
   # (i.e., that it's blessed into the BibEntry class, which inherits
   # the sort_key method from BibSort):
   $sort_key = $entry-&gt;sort_key;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Text::BibTeX::BibSort&quot; is a base class of &quot;Text::BibTeX::BibEntry&quot; for generating sort keys from bibliography entries. It could in principle (and, someday, might) offer a wide range of highly customizable sort-key generators. Currently, though, it provides only a single method (&quot;sort_key&quot;) for public use, and that method only pays attention to one structure option, &quot;sortby&quot;.</p> <h2>METHODS</h2>
<dl> 
<dt>sort_key ()</dt> 
<dd>Generates a sort key for a single bibliographic entry. Assumes this entry conforms to the &quot;Bib&quot; database structure. The nature of this sort key is controlled by the &quot;sortby&quot; option, which can be either &quot;name&quot; or &quot;year&quot;. (The &quot;namestyle&quot; also has a role, in determining how author/editor names are formatted for inclusion in the sort key.) <p>For by-name sorting (which is how BibTeX's standard styles work), the sort key consists of one of the &quot;author&quot;, &quot;editor&quot;, &quot;organization&quot;, or &quot;key&quot; fields (depending on the entry type and which fields are actually present), followed by the year and the title. All fields are drastically simplified to produce the sort key: non-English letters are mercilessly anglicized, non-alphabetic characters are stripped, and everything is forced to lowercase. (The first two steps are done by the &quot;purify_string&quot; routine; see &quot;Generic string-processing functions&quot; in Text::BibTeX for a brief description, and the description of the C function bt_purify_string() in bt_misc for all the gory details.)</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Text::BibTeX::Structure, Text::BibTeX::Bib, Text::BibTeX::BibFormat</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;gward@python.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 by Gregory P. Ward. All rights reserved. This file is part of the Text::BibTeX library. This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
