---
title: "WWW::Search::Ebay::ByEndDate(3)"
name: "www-search-ebay-byenddate"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-ebay-byenddate/"
description: "WWW::Search::Ebay::ByEndDate – backend for searching www.ebay.com, with results sorted with \"items ending first\""
---

<p>WWW::Search::Ebay::ByEndDate – backend for searching www.ebay.com, with results sorted with &quot;items ending first&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Search;
  my $oSearch = new WWW::Search('Ebay::ByEndDate');
  my $sQuery = WWW::Search::escape_query("C-10 carded Yakface");
  $oSearch-&gt;native_query($sQuery);
  while (my $oResult = $oSearch-&gt;next_result())
    { print $oResult-&gt;url, "\n"; }</code></pre><h2>DESCRIPTION</h2>
<p>This class is a Ebay specialization of WWW::Search. It handles making and interpreting Ebay searches <i>http://www.ebay.com</i>.</p>
<p>This class exports no public interface; all interaction should be done through WWW::Search objects.</p> <h2>NOTES</h2>
<p>The calling program must ensure that the Date::Manip module is able to determine the local timezone. When Date::Manip changed from version 5 to version 6, the timezone handling was completely overhauled. See the documentation of Date::Manip but good luck because it is VERY confusing and does not contain useful examples.</p>
<p>The search is done against CURRENT running auctions only.</p>
<p>The query is applied to TITLES only.</p>
<p>The results are ordered auctions ending soon first (order of increasing auction ending date).</p>
<p>In the resulting WWW::Search::Result objects, the description field consists of a human-readable combination (joined with semicolon-space) of the Item Number; number of bids; and high bid amount (or starting bid amount).</p>
<p>In the WWW::Search::Result objects, the change_date field contains the auction ending date &amp; time in ISO 8601 format; i.e. YYYY-MM-DDThh:mm:ss.</p> <h2>SEE ALSO</h2>
<p>To make new back-ends, see WWW::Search.</p>  <h2>BUGS</h2>
<p>Please tell the author if you find any!</p> <h2>AUTHOR</h2>
<p>Martin 'Kingpin' Thurn, &quot;mthurn at cpan.org&quot;, &lt;http://tinyurl.com/nn67z&gt;.</p> <h2>LEGALESE</h2>
<p>Copyright (C) 1998-2015 Martin 'Kingpin' Thurn</p>
<p>THIS SOFTWARE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
