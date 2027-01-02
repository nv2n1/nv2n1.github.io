---
title: "WWW::Search::FirstGov(3)"
name: "www-search-firstgov"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-firstgov/"
description: "WWW::Search::FirstGov – class for searching http://www.firstgov.gov"
---

<p>WWW::Search::FirstGov – class for searching http://www.firstgov.gov</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Search;
    my $search = new WWW::Search('FirstGov'); # cAsE matters
    my $query = WWW::Search::escape_query("uncle sam");
    $search-&gt;native_query($query);
    while (my $result = $search-&gt;next_result()) {
      print $result-&gt;url, "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Class specialization of WWW::Search for searching <i>http://www.firstgov.gov</i>.</p>
<p>FirstGov.gov can return up to 100 hits per page.</p>
<p>This class exports no public interface; all interaction should be done through WWW::Search objects.</p> <h2>OPTIONS</h2>
<p>The following search options can be activated by sending a hash as the second argument to <b>native_query()</b>.</p> <h3>Result Set Partitioning</h3>
<dl> 
<dt>{ 'begin_at' =&gt; '100' }</dt> 
<dd>Retrieve results starting at 100th match. <p>This option is not passed to FirstGov.gov. Instead, this option is used to set 'offset', 'act.next.x' and 'act.next.y' options to obtain results starting the requested starting point.</p> </dd> 
<dt>{ 'offset' =&gt; '100' }</dt> 
<dd>If 'act.next.x' and 'act.next.y' options are set, retrieve results starting at the 100th plus 1 plus the value of the 'nr' option. If 'act.prev.x' and 'act.prev.y' options are set, retrieve results starting at the 100th plus 1 less the value of the 'nr' option. <p>Note: Do not use this option. Use the 'begin_at' option instead.</p> <p>Note: This option was named 'fr' in a past version of FirstGov.gov's search engine.</p> </dd> 
<dt>{ 'act.next.x' =&gt; '1', 'act.next.y' =&gt; '1' }</dt> 
<dd>Retrieve next set of results, starting at the value of the 'offset' option plus 1 plus the value of the 'nr' option. <p>Note: Do not use this option.</p> </dd> 
<dt>{ 'act.prev.x' =&gt; '1', 'act.prev.y' =&gt; '1' }</dt> 
<dd>Retrieve previous set of results, starting at the value of the 'offset' option plus 1 less the value of the 'nr' option. <p>Note: Do not use this option.</p> </dd> 
<dt>{ 'nr' =&gt; '40' }</dt> 
<dd>Retrieve 40 results. <p>FirstGov.gov returns no more than 100 results at a time.</p> <p>From FirstGov.gov documentation:</p> <p>The Number of Results parameter (nr) allows you or the user to set how many search &quot;hits&quot; appear on each search results page. If this parameter is not used, nr is defaulted to 10.</p> </dd>
</dl> <h3>Query Terms</h3>
<p>From FirstGov.gov documentation:</p>
<p>You may have noticed many parameters are suffixed by the number zero (0). This number essentially groups a set of search parameters sharing the same suffix number together to form a query statement. It is possible to link two or more such statements together. You might have guessed that this is accomplished by creating another set of search parameters, this time suffixed by the number one (1) or higher. Just be careful to keep track of parameters and follow the same guidelines as outline above. For example if you have an mw0, have corresponding ms0, mt0, etc. parameters. For each mw1, set its own corresponding ms1, mt1, etc. parameters. Be forewarned that the more complicated the query, the longer it may take to process.</p>
<dl> 
<dt>{ 'mw0' =&gt; 'uncle sam' }</dt> 
<dd>Return results that contain the words 'uncle' and 'sam'. <p>The <b>native_query()</b> method sets this option.</p> <p>WWW::Search::FirstGov defaults the mw0 option to an empty string.</p> <p>Note: Do not use the 'mw0' option, instead use the <b>native_query()</b> method and the 'mw1', 'mw2', ... options.</p> <p>From FirstGov.gov documentation:</p> <p>The Main Words parameter is represented by the input field named mw0. This is a text input field that allows a user to enter the word or words they would like to search for.</p> </dd> 
<dt>{ 'mt0' =&gt; 'all' }</dt> 
 
<dt>{ 'mt0' =&gt; 'any' }</dt> 
 
<dt>{ 'mt0' =&gt; 'phrase' }</dt> 
<dd>WWW::Search::FirstGov defaults the mt0 option to 'all'. <p>From FirstGov.gov documentation:</p> <p>The Main Type field (mt0) is used to specify how you want to search for the words entered in the mw0 field. You can search for documents containing all the words provided, any of the words provided, or documents containing the exact phrase in the order the words are entered. This is done by setting the mt0 field to &quot;all&quot;, &quot;any&quot;, or &quot;phrase&quot;. If this field is not provided, it is defaulted to &quot;all&quot;.</p> </dd> 
<dt>{ 'ms0' =&gt; 'should' }</dt> 
 
<dt>{ 'ms0' =&gt; 'mustnot' }</dt> 
 
<dt>{ 'ms0' =&gt; 'must' }</dt> 
<dd>WWW::Search::FirstGov defaults the ms0 option to 'must'. <p>From FirstGov.gov documentation:</p> <p>Main Sign field (ms0) further specifies your search. It can be used to specify whether words should or must not be present in the document. This is done by setting the ms0 field to &quot;should&quot; or &quot;mustnot&quot;. If this field is not provided, it is defaulted to &quot;should&quot;.</p> </dd> 
<dt>{ 'in0' =&gt; 'any' }</dt> 
 
<dt>{ 'in0' =&gt; 'title' }</dt> 
 
<dt>{ 'in0' =&gt; 'url' }</dt> 
<dd>Note: The value 'anywhere' was used in place of 'any' in a past version of FirstGov.gov's search engine. The value 'home' used in a past version of FirstGov.gov's search engine is obsolete. <p>From FirstGov.gov documentation:</p> <p>The In parameter (in0) can be implemented to tell the search engine where specifically to search. Setting in0 to &quot;anywhere&quot; searches the complete web page of all web pages in a particular database. [...] Setting in0 to &quot;title&quot; searches only the Titles of web pages of a particular database.</p> </dd> 
<dt>{ 'in0' =&gt; 'domain', 'dom0' =&gt; 'doc.gov noaa.gov', 'domToggle' =&gt; ' +(' }</dt> 
 
<dt>{ 'in0' =&gt; 'domain', 'dom0' =&gt; 'doc.gov noaa.gov', 'domToggle' =&gt; ' -(' }</dt> 
<dd>The query is limited to searching the doc.gov and noaa.gov domains when the doToggle option is set to ' +(' (note leading space). The query is limited to searching all but the doc.gov and noaa.gov domains when the doToggle option is set to ' -(' (note leading space). <p>From the FirstGov.gov documentation:</p> <p>Setting in0 to &quot;domain&quot; allows you to search only a certain domain or domains, or domain/path combinations. Use of this attribute also requires an additional parameter, the Domain parameter (dom0). The Domain parameter (dom0), when used with in0=&quot;domain&quot;, allows searching of specific domains or domain/path combinations as described above. This is useful if you want a &quot;site search&quot; for your website. To do this, you could set in0 to domain and then dom0 to yourdomain.com. This would ensure that users are only searching web pages within your domain. In fact, you may specify as many domain or domain/path combinations up to 20 that you would like to limit your searches to. You can use any combination of domains or domain/path elements as long as they are separated by a comma or a space.</p> </dd> 
<dt>{ 'rs' =&gt; '1' }</dt> 
<dd>Results will include variations (example: vote, voting).</dd> 
<dt>{ 'doc' =&gt; '' }</dt> 
 
<dt>{ 'doc' =&gt; 'text/html' }</dt> 
 
<dt>{ 'doc' =&gt; 'application/pdf' }</dt> 
 
<dt>{ 'doc' =&gt; 'text/xml' }</dt> 
 
<dt>{ 'doc' =&gt; 'application/msword' }</dt> 
 
<dt>{ 'doc' =&gt; 'application/vnd.ms-excel' }</dt> 
 
<dt>{ 'doc' =&gt; 'application/vnd.ms-powerpoint' }</dt> 
 
<dt>{ 'doc' =&gt; 'text/plain' }</dt> 
<dd>Restrict results to a type of document.</dd> 
<dt>{ 'age' =&gt; 'any' }</dt> 
 
<dt>{ 'age' =&gt; '1m' }</dt> 
 
<dt>{ 'age' =&gt; '3m' }</dt> 
 
<dt>{ 'age' =&gt; '6m' }</dt> 
 
<dt>{ 'age' =&gt; '9m' }</dt> 
 
<dt>{ 'age' =&gt; '1y' }</dt> 
<dd>Restrict results to date document was updated.</dd> 
<dt>{ 'sop' =&gt; '&lt;', 'siz' =&gt; '512', 'byt' =&gt; 'b' }</dt> 
<dd>Restrict results to documents less than 512 bytes. <p>The attribute sop may be set to '&lt;' or '&gt;'. The attribute 'byt' may be set to 'b', 'kb', or 'mb'.</p> </dd> 
<dt>{ 'lang' =&gt; '' }</dt> 
<dd>The query is not limited by language. <p>To limit a query to documents of a specific language, set this option to one of FirstGov's language abbreviations (an empty string denotes &quot;Any language&quot;): af - Afrikaans, sq - Albanian, ar - Arabic, eu - Basque, be - Byelorussian, bg - Bulgarian, ca - Catalan, tzh - Chinese (trad), szh - Chinese (simp), hr - Croatian, cs - Czech, da - Danish, nl - Dutch, en - English, et - Estonian, fo - Faeroese, fi - Finnish, fr - French, fy - Frisian, gl - Galician, de - German, el - Greek, he - Hebrew, hu - Hungarian, is - Icelandic, id - Indonesian, it - Italian, ja - Japanese, ko - Korean, la - Latin, lv - Latvian, lt - Lithuanian, ms - Malay, no - Norwegian, pl - Polish, pt - Portuguese, ro - Romanian, ru - Russian, sk - Slovak, sl - Slovenian, es - Spanish, sv - Swedish, th - Thai, tr - Turkish, uk - Ukrainian, vi - Vietnamese, cy - Welsh</p> </dd>
</dl> <h3>Specifying Federal and/or State Government Databases</h3>
<dl> 
<dt>{ 'db' =&gt; 'www' }</dt> 
<dd>Note: The db and st options have been merged into the the db option in the current version of FirstGov.gov's search engine. The value 'states' now specifies searches against all states. <p>From FirstGov.gov documentation:</p> <p>The Database field (db) allows you to specify if a search should query Federal Government websites, State Government websites, or both. This is done by setting db to &quot;www&quot; for a Federal Search, setting db to &quot;states&quot; for a State Search, or &quot;www-fed-all&quot; to search both. [...] If the db field is not provided, it is defaulted to Federal.</p> <p>List of State and Territory Abbreviations for FirstGov Searching: AS - All States, AL - Alabama, AK - Alaska, AZ - Arizona, AR - Arkansas, CA - California, CO - Colorado, CT - Connecticut, DC - D.C., DE - Delaware, FL - Florida, GA - Georgia, HI - Hawaii, ID - Idaho, IL - Illinois, IN - Indiana, IA - Iowa, KS - Kansas, KY - Kentucky, LA - Louisiana, ME - Maine, MD - Maryland, MA - Massachusetts, MI - Michigan, MN - Minnesota, MS - Mississippi, MO - Missouri, MT - Montana, NE - Nebraska, NV - Nevada, NH - New Hampshire, NJ - New Jersey, NM - New Mexico, NY - New York, NC - North Carolina, ND - North Dakota, OH - Ohio, OK - Oklahoma, OR - Oregon, PA - Pennsylvania, RI - Rhode Island, SC - South Carolina, SD - South Dakota, TN - Tennessee, TX - Texas, UT - Utah, VT - Vermont, VA - Virginia, WA - Washington, WV - West Virginia, WI - Wisconsin, WY - Wyoming, SA - American Samoa, GU - Guam, MP - Mariana Islands, MH - Marshall Islands, FM - Micronesia, PR - Puerto Rico, VI - Virgin Islands.</p> </dd>
</dl> <h3>Result Presentation</h3>
<dl> 
<dt>{ 'rn' =&gt; '2' }</dt> 
<dd>Request FirstGov.gov to return pages using affiliate #2's page format. <p>This option is used by FirstGov.gov to return result pages customized with headers and footers for the affiliate as identified by the 'rn' option.</p> <p>When not set, FirstGov.gov currently sets the 'rn' parameter to '2'.</p> <p>Note: It is suggested that this option not be used (since this class was developed using results returned with the 'rn' option not set).</p> <p>From FirstGov.gov documentation:</p> <p>The Referrer Name (rn) field is used to uniquely identify your affiliate. Each Affiliate, upon registration, is assigned a referrer ID that corresponds to it.</p> </dd> 
<dt>{ 'srt' =&gt; '' }</dt> 
<dd>Sort results by relevance (FirstGov.gov's default). <p>Additional values are: 8 (Date - ascending), 7 (Date - descending), 6 (Size - ascending), and 5 (Size - descending).</p> </dd> 
<dt>{ 'dsc' =&gt; 'det' }</dt> 
 
<dt>{ 'dsc' =&gt; 'sum' }</dt> 
<dd>Whether ('det') or not ('sum') to highlight search terms in result summaries.</dd>
</dl> <h3>Other Options</h3>
<dl> 
<dt>{ 'parsed' =&gt; 'true' }</dt> 
<dd>The default behavior for FirstGov.gov's search engine is to parse all search requests, and, if any options are missing or deprecated, rewrite the options and redirect the browser back to FirstGov.gov. When the parsed option is set to &quot;true&quot;, FirstGov.gov does not perform this action.</dd> 
<dt>{ 'sp' =&gt; '1' }</dt> 
<dd>Check spelling of the query terms. FirstGov.gov will return a message and a resubmit buttion if it finds misspelled query terms. <p>Note: WWW::Search::FirstGov does not parse the results for this option.</p> </dd> 
<dt>{ 'submit' =&gt; 'Search' }</dt> 
<dd>Submit button.</dd> 
<dt>{ 'md' =&gt; 'adv' }</dt> 
<dd>Function is unknown.</dd>
</dl> <h2>SEE ALSO</h2>
<p>To make new back-ends, see WWW::Search, or the specialized AltaVista searches described in options.</p>
<p>An email list is for notifying users of updates to Perl's WWW::Search::FirstGov module is avilalable at http://two.pairlist.net/mailman/listinfo/www-search-firstgov . It is meant to be a very low volume list that only notifies users when there is a new version of the module available, and possibly when changes to the FirstGov search engine have broken the latest version of the module.</p> <h2>HOW DOES IT WORK?</h2>
<p>&quot;native_setup_search&quot; is called before we do anything. It initializes our private variables (which all begin with underscores) and sets up a URL to the first results page in &quot;{_next_url}&quot;.</p>
<p>&quot;native_retrieve_some&quot; is called (from &quot;WWW::Search::retrieve_some&quot;) whenever more hits are needed. It calls the LWP library to fetch the page specified by &quot;{_next_url}&quot;. It parses this page, appending any search hits it finds to &quot;{cache}&quot;. If it finds a ``next'' button in the text, it sets &quot;{_next_url}&quot; to point to the page for the next set of results, otherwise it sets it to undef to indicate we're done.</p> <h2>SUPPORT</h2>
<p>Send questions, comments, suggestions, and bug reports to &lt;dsutch@doc.gov&gt;.</p>
<p>To be notified of updates to WWW::Search::FirstGov, subscribe to the update notification list at http://two.pairlist.net/mailman/listinfo/www-search-firstgov</p> <h2>AUTHOR</h2>
<p>&quot;WWW::Search::FirstGov&quot; is written and maintained by Dennis Sutch - &lt;dsutch@doc.gov&gt;.</p> <h2>LEGALESE</h2>
<p>THIS SOFTWARE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>BUGS</h2>
<p>None reported.</p> <h2>VERSION HISTORY</h2>
<p>1.14 2003-04-08 - Updated parsing. <br/> Documented new search parameters. 1.13 2002-06-04 - Updated Makefile.PL to reflect requirement for WWW::Search version 2.33. <br/> Rewrote tests to use WWW::Search::Test. 1.12 2002-06-03 - Updated to reflect changes to FirstGov (on 2002 Jun 03 they switched to a new search engine built by Fast Search &amp; Transfer of Oslo, Norway). <br/> * The native_query options 'fr' and 'st' are obsolete. <br/> * the native_query option 'in0' now accepts the value 'any' instead of 'anywhere', and the value of 'home' is obsolete. <br/> Removed redefined WWW::Search functionality.</p>
<p>1.11 2002-03-13 - Updated to reflect changed FirstGov search engine parameters. <br/> <b>approximate_result_count()</b> now returns 1 more than the result count when FirstGov's result count is &quot;more than X relevant results&quot;. <br/> Changed test case 4 (in test.pl) to finish sooner.</p>
<p>1.10 2002-03-05 - Updated to handle new FirstGov search engine format and to use HTML::TreeBuilder. <br/> Fixed problem that caused one too many searches against FirstGov.gov. <br/> Documented additional options, including adding notes from FirstGov.gov documentation.</p>
<p>1.04 2001-07-16 - Fixed parsing problem.</p>
<p>1.03 2001-03-01 - Removed 'require 5.005_62;'.</p>
<p>1.02 2001-03-01 - Removed 'my' declarations for package variables.</p>
<p>1.01 2001-02-26 - Fixed problem with quoted sring on MSWin. <br/> Removed 'our' declarations.</p>
<p>1.00 2001-02-23 - First publicly-released version.</p>
