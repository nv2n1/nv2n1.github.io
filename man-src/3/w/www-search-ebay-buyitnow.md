---
title: "WWW::Search::Ebay::BuyItNow(3)"
name: "www-search-ebay-buyitnow"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-ebay-buyitnow/"
description: "WWW::Search::Ebay::BuyItNow – backend for searching eBay Buy-It-Now items"
---

<p>WWW::Search::Ebay::BuyItNow – backend for searching eBay Buy-It-Now items</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Search;
  my $oSearch = new WWW::Search('Ebay::BuyItNow');
  my $sQuery = WWW::Search::escape_query("jawa");
  $oSearch-&gt;native_query($sQuery);
  while (my $oResult = $oSearch-&gt;next_result())
    { print $oResult-&gt;url, "\n"; }</code></pre><h2>DESCRIPTION</h2>
<p>This class is a Ebay specialization of WWW::Search. It handles making and interpreting Ebay searches <i>http://www.ebay.com</i>.</p>
<p>This class exports no public interface; all interaction should be done through WWW::Search objects.</p> <h2>NOTES</h2>
<p>The search is done against eBay Buy-It-Now items only.</p>
<p>The query is applied to TITLES only.</p>
<p>In the resulting WWW::Search::Result objects, the description field consists of a human-readable combination (joined with semicolon-space) of the Item Number; number of bids; and high bid amount (or starting bid amount).</p> <h2>SEE ALSO</h2>
<p>To make new back-ends, see WWW::Search.</p> <h2>BUGS</h2>
<p>Please tell the author if you find any!</p> <h2>AUTHOR</h2>
<p>Martin 'Kingpin' Thurn, &quot;mthurn at cpan.org&quot;, &lt;http://tinyurl.com/nn67z&gt;.</p> <h2>LICENSE</h2>
<p>Copyright (C) 1998-2009 Martin 'Kingpin' Thurn</p>
