---
title: "WWW::Search::PubMed(3)"
name: "www-search-pubmed"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-pubmed/"
description: "WWW::Search::PubMed – Search the NCBI PubMed abstract database."
---

<p>WWW::Search::PubMed – Search the NCBI PubMed abstract database.</p> <h2>SYNOPSIS</h2>
<pre><code> use WWW::Search;
 my $s = new WWW::Search ('PubMed');
 $s-&gt;native_query( 'ACGT' );
 while (my $r = $s-&gt;next_result) {
  print $r-&gt;title . "\n";
  print $r-&gt;description . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>WWW::Search::PubMed provides a WWW::Search backend for searching the NCBI/PubMed abstracts database.</p> <h2>VERSION</h2>
<p>This document describes WWW::Search::PubMed version 1.004, released 31 October 2007.</p> <h2>REQUIRES</h2>
<pre> L&lt;WWW::Search|WWW::Search&gt;
 L&lt;XML::DOM|XML::DOM&gt;
</pre> <h2>SEE ALSO</h2>
<p>WWW::Search::PubMed::Result &lt;http://www.ncbi.nlm.nih.gov:80/entrez/query/static/overview.html&gt; &lt;http://eutils.ncbi.nlm.nih.gov/entrez/query/static/esearch_help.html&gt; &lt;http://eutils.ncbi.nlm.nih.gov/entrez/query/static/efetchlit_help.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2007 Gregory Todd Williams. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p>
