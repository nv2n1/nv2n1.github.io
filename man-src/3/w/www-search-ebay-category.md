---
title: "WWW::Search::Ebay::Category(3)"
name: "www-search-ebay-category"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-ebay-category/"
description: "WWW::Search::Ebay::Category – backend for returning entire categories on www.ebay.com"
---

<p>WWW::Search::Ebay::Category – backend for returning entire categories on www.ebay.com</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Search;
  my $oSearch = new WWW::Search('Ebay::Category');
  # Category 1381 is Disney Modern Premiums:
  $oSearch-&gt;native_query(1381);
  while (my $oResult = $oSearch-&gt;next_result())
    { print $oResult-&gt;url, "\n"; }</code></pre><h2>DESCRIPTION</h2>
<p>This class is a Ebay specialization of WWW::Search. It handles making and interpreting Ebay searches <i>http://www.ebay.com</i>.</p>
<p>This class exports no public interface; all interaction should be done through WWW::Search objects.</p> <h2>NOTES</h2>
<p>Returns the &quot;first&quot; 200 *auction* items in the given category. I'm not sure what exactly &quot;first&quot; means in this case; YMMV.</p>
<p>It is up to you to determine the number of the category you want.</p>
<p>See the NOTES section of WWW::Search::Ebay for a description of the results.</p>  <h2>SEE ALSO</h2>
<p>To make new back-ends, see WWW::Search.</p>  <h2>BUGS</h2>
<p>Please tell the author if you find any!</p> <h2>AUTHOR</h2>
<p>Maintained by Martin Thurn, &quot;mthurn@cpan.org&quot;, &lt;http://www.sandcrawler.com/SWB/cpan-modules.html&gt;.</p> <h2>LEGALESE</h2>
<p>Copyright (C) 1998-2009 Martin 'Kingpin' Thurn</p>
<p>THIS SOFTWARE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
