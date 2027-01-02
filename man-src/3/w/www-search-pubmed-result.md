---
title: "WWW::Search::PubMed::Result(3)"
name: "www-search-pubmed-result"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-pubmed-result/"
description: "WWW::Search::PubMed::Result – NCBI Search Result"
---

<p>WWW::Search::PubMed::Result – NCBI Search Result</p> <h2>SYNOPSIS</h2>
<pre><code> use WWW::Search;
 my $s = new WWW::Search ('PubMed');
 $s-&gt;native_query( 'ACGT' );
 while (my $result = $s-&gt;next_result) {
  print $result-&gt;title . "\n";
  print $result-&gt;description . "\n";
  print $result-&gt;pmid . "\n";
  print $result-&gt;abstract . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>WWW::Search::PubMed::Result objects represent query results returned from a WWW::Search::PubMed search. See WWW::Search:PubMed for more information.</p> <h2>VERSION</h2>
<p>This document describes WWW::Search::PubMed version 1.004, released 31 October 2007.</p> <h2>REQUIRES</h2>
<pre> L&lt;WWW::Search::PubMed|WWW::Search::PubMed&gt;
</pre> <h2>METHODS</h2>
<dl> 
<dt>&quot;abstract&quot;</dt> 
<dd>The article abstract.</dd> 
<dt>&quot;pmid&quot;</dt> 
<dd>The article PMID.</dd> 
<dt>&quot;date&quot;</dt> 
<dd>The article's publication date (&quot;YYYY Mon DD&quot;).</dd> 
<dt>&quot;year&quot;</dt> 
<dd>The article's publication year.</dd> 
<dt>&quot;month&quot;</dt> 
<dd>The article's publication month.</dd> 
<dt>&quot;day&quot;</dt> 
<dd>The article's publication day.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2007 Gregory Todd Williams. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p>
