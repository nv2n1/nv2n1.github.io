---
title: "WWW::Search::Ebay(3)"
name: "www-search-ebay"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-ebay/"
description: "WWW::Search::Ebay – backend for searching www.ebay.com"
---

<p>WWW::Search::Ebay – backend for searching www.ebay.com</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Search;
  my $oSearch = new WWW::Search('Ebay');
  my $sQuery = WWW::Search::escape_query("C-10 carded Yakface");
  $oSearch-&gt;native_query($sQuery);
  while (my $oResult = $oSearch-&gt;next_result())
    { print $oResult-&gt;url, "\n"; }</code></pre><h2>DESCRIPTION</h2>
<p>This class is a Ebay specialization of WWW::Search. It handles making and interpreting Ebay searches <i>http://www.ebay.com</i>.</p>
<p>This class exports no public interface; all interaction should be done through WWW::Search objects.</p> <h2>NOTES</h2>
<p>The search is done against CURRENT running AUCTIONS only. (NOT completed auctions, NOT eBay Stores items, NOT Buy-It-Now only items.) (If you want to search completed auctions, use the WWW::Search::Ebay::Completed module.) (If you want to search eBay Stores, use the WWW::Search::Ebay::Stores module.)</p>
<p>The query is applied to TITLES only.</p>
<p>This module can return only the first 200 results matching your query.</p>
<p>In the resulting WWW::Search::Result objects, the <b>description()</b> field consists of a human-readable combination (joined with semicolon-space) of the Item Number; number of bids; and high bid amount (or starting bid amount).</p>
<p>In the resulting WWW::Search::Result objects, the <b>end_date()</b> field contains a human-readable DTG of when the auction is scheduled to end (in the form &quot;YYYY-MM-DD HH:MM TZ&quot;). If environment variable TZ is set, the time will be converted to that timezone; otherwise the time will be left in ebay.com's default timezone (US/Pacific).</p>
<p>In the resulting WWW::Search::Result objects, the <b>bid_count()</b> field contains the number of bids as an integer.</p>
<p>In the resulting WWW::Search::Result objects, the <b>bid_amount()</b> field is a string containing the high bid or starting bid as a human-readable monetary value in seller-native units, e.g. &quot;$14.95&quot; or &quot;GBP 6.00&quot;.</p>
<p>In the resulting WWW::Search::Result objects, the <b>sold()</b> field will be non-zero if the item has already sold. (Only if you're using WWW::Search::Ebay::Completed)</p>
<p>After a successful search, your search object will contain an element named 'categories' which will be a reference to an array of hashes containing names and IDs of categories and nested subcategories, and the count of items matching your query in each category and subcategory. (Special thanks to Nick Lokkju for this code!) For example:</p>

<pre>  $oSearch-&gt;{categories} = [
          {
            'ID' =&gt; '1',
            'Count' =&gt; 19,
            'Name' =&gt; 'Collectibles',
            'Subcategory' =&gt; [
                               {
                                 'ID' =&gt; '13877',
                                 'Count' =&gt; 11,
                                 'Name' =&gt; 'Historical Memorabilia'
                               },
                               {
                                 'ID' =&gt; '11450',
                                 'Count' =&gt; 1,
                                 'Name' =&gt; 'Clothing, Shoes &amp; Accessories'
                               },
                             ]
          },
          {
            'ID' =&gt; '281',
            'Count' =&gt; 1,
            'Name' =&gt; 'Jewelry &amp; Watches',
          }
        ];
</pre>
<p>If your query string happens to be an eBay item number, (i.e. if ebay.com redirects the query to an auction page), you will get back one WWW::Search::Result without bid or price information.</p> <h2>OPTIONS</h2>
<dl> 
<dt>Limit search by price range</dt> 
<dd>Contributed by Brian Wilson:  <pre>  $oSearch-&gt;native_query($sQuery, {
    _mPrRngCbx=&gt;'1', _udlo=&gt;$minPrice, _udhi=&gt;$maxPrice,
    } );
    </pre> </dd>
</dl> <h2>PUBLIC METHODS OF NOTE</h2>
<dl> 
<dt>user_agent_delay</dt> 
<dd>Introduce a few-seconds delay to avoid overwhelming the server.</dd> 
<dt>need_to_delay</dt> 
<dd>Controls whether we do the delay or not.</dd> 
<dt>preprocess_results_page</dt> 
<dd>Grabs the eBay Official Time so that when we parse the DTG from the HTML, we can convert / return exactly what eBay means for each one.</dd> 
<dt>result_as_HTML</dt> 
<dd>Given a WWW::SearchResult object representing an auction, formats it human-readably with HTML. <p>An optional second argument is the date format, a string as specified for Date::Manip::UnixDate. Default is '%Y-%m-%d %H:%M:%S'</p>  <pre>  my $sHTML = $oSearch-&gt;result_as_HTML($oSearchResult, '%H:%M %b %E');
    </pre> </dd>
</dl> <h2>METHODS TO BE OVERRIDDEN IN SUBCLASSING</h2>
<p>You only need to read about these if you are subclassing this module (i.e. making a backend for another flavor of eBay search).</p>
<dl> 
<dt>_get_result_count_elements</dt> 
<dd>Given an HTML::TreeBuilder object, return a list of HTML::Element objects therein which could possibly contain the approximate result count verbiage.</dd> 
<dt>_get_itemtitle_tds</dt> 
<dd>Given an HTML::TreeBuilder object, return a list of HTML::Element objects therein representing &lt;TD&gt; elements which could possibly contain the HTML for result title and hotlink.</dd> 
<dt>_parse_category_list</dt> 
<dd>Parses the Category list from the left side of the results page. So far, this method can handle every type of eBay search currently implemented. If you find that it doesn't suit your needs, please contact the author because it's probably just a tiny tweak that's needed.</dd> 
<dt>_process_date_abbrevs</dt> 
<dd>Given a date string, converts common abbreviations to their full words (so that the string can be unambiguously parsed by Date::Manip). For example, in the default English, 'd' becomes 'days'.</dd> 
<dt>_next_text</dt> 
<dd>The text of the &quot;Next&quot; button, localized for a specific type of eBay backend.</dd> 
<dt>whitespace_pattern</dt> 
<dd>Return a qr// pattern to match whitespace your webpage's language.</dd> 
<dt>_currency_pattern</dt> 
<dd>Return a qr// pattern to match mentions of money in your webpage's language. Include the digits in the pattern.</dd> 
<dt>_title_pattern</dt> 
<dd>Return a qr// pattern to match the webpage title in your webpage's language. Add grouping parenthesis so that $1 becomes the auction title, $2 becomes the eBay item number, and $3 becomes the end date.</dd> 
<dt>_result_count_pattern</dt> 
<dd>Return a qr// pattern to match the result count in your webpage's language. Include parentheses so that $1 becomes the number (with commas is OK).</dd>
</dl> <h2>SEE ALSO</h2>
<p>To make new back-ends, see WWW::Search.</p> <h2>BUGS</h2>
<p>Please tell the author if you find any!</p> <h2>AUTHOR</h2>
<p>Martin 'Kingpin' Thurn, &quot;mthurn at cpan.org&quot;, &lt;http://tinyurl.com/nn67z&gt;.</p>
<p>Some fixes along the way contributed by Troy Davis.</p> <h2>LEGALESE</h2>
<p>THIS SOFTWARE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>LICENSE</h2>
<p>Copyright (C) 1998-2009 Martin 'Kingpin' Thurn</p>
<p>This software is released under the same license as Perl itself.</p>
