---
title: "WWW::Search::Ebay::BySellerID(3)"
name: "www-search-ebay-bysellerid"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-ebay-bysellerid/"
description: "WWW::Search::Ebay::BySellerID – backend for searching eBay for items offered by a particular seller"
---

<p>WWW::Search::Ebay::BySellerID – backend for searching eBay for items offered by a particular seller</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Search;
  my $oSearch = new WWW::Search('Ebay::BySellerID');
  my $sQuery = WWW::Search::escape_query("martinthurn");
  $oSearch-&gt;native_query($sQuery);
  while (my $oResult = $oSearch-&gt;next_result())
    { print $oResult-&gt;url, "\n"; }</code></pre><h2>DESCRIPTION</h2>
<p>See WWW::Search::Ebay for details. The query string must be an eBay seller ID.</p>
<p>This class is an Ebay specialization of WWW::Search. It handles making and interpreting Ebay searches <i>http://www.ebay.com</i>.</p>
<p>This class exports no public interface; all interaction should be done through WWW::Search objects.</p> <h2>NOTES</h2>
<p>Searches only for items offered by eBay sellers whose ID matches exactly.</p>
<p>See WWW::Search::Ebay for explanation of the results.</p> <h2>SEE ALSO</h2>
<p>To make new back-ends, see WWW::Search.</p> <h2>BUGS</h2>
<p>Please tell the author if you find any!</p> <h2>AUTHOR</h2>
<p>Martin 'Kingpin' Thurn, &quot;mthurn at cpan.org&quot;, &lt;http://tinyurl.com/nn67z&gt;.</p> <h2>LICENSE</h2>
<p>Copyright (C) 1998-2009 Martin 'Kingpin' Thurn</p>
