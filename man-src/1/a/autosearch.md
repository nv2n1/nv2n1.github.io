---
title: "AutoSearch(1)"
name: "autosearch"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autosearch/"
description: "AutoSearch – a web-search tracking application"
---

<p>AutoSearch -- a web-search tracking application</p> <h2>SYNOPSIS</h2>
<p>AutoSearch [--stats] [--verbose] -n "Query Name" -s "query string" --engine engine [--mail you@where.com] [--options "opt=val"]... [--filter "filter"] [--host host] [--port port] [--userid bbunny --password c4rr0t5] [--ignore_channels KABC,KCBS,KNBC] qid</p><p>AutoSearch --VERSION AutoSearch --help AutoSearch --man</p><h2>DESCRIPTION</h2>
<p><b>AutoSearch</b> performs a web-based search and puts the results set in <i>qid/index.html</i>. Subsequent searches (i.e., the second form above) <b>AutoSearch</b> determine what changes (if any) occurred to the results sent since the last run. These incremental changes are recorded in <i>qid/YYYYMMDD.html</i>.</p>
<p><b>AutoSearch</b> is amenable to be run as a <b>cron</b> job because all the input parameters are saved in the web pages. <b>AutoSearch</b> can act as a automated query agent for a particular search. The output files are designed to be a set of web pages to easily display the results set with a web browser.</p>
<p>Example:</p>

<pre>    AutoSearch -n 'LSAM Replication'
        -s '&quot;lsam replication&quot;'
        -e AltaVista
        replication_query
</pre>
<p>This query (which should be all on one line) creates a directory replication_query and fills it with the fascinating output of the AltaVista query on &quot;lsam replication&quot;, with pages titled ``LSAM Replication''. (Note the quoting: the single quotes in '&quot;lsam replication&quot;' are for the shell, the double quotes are for AltaVista to search for the phrase rather than the separate words.)</p>
<p>A more complicated example:</p>

<pre>    AutoSearch -n 'External Links to LSAM'
        -s '(link:www.isi.edu/lsam or link:www.isi.edu/~lsam) -url:isi.edu'
        -e AltaVista::AdvancedWeb
        -o coolness=hot
</pre>
<p>This query does an advanced AltaVista search and specifies the (hypothetical) ``coolness'' option to the search engine.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;qid&quot;</dt> 
<dd>The <i>query identifer</i> specifies the directory in which all the files that relate to this query and search results will live. It can be an absolute path, or a relative path from cwd. If the directory does not exist, it will be created and a new search started.</dd> 
<dt>&quot;--stats&quot;</dt> 
<dd>Show search statistics: the query string, number of hits, number of filtered hits, filter string, number of suspended (deleted) hits, previous set size, current set size, etc.</dd> 
<dt>&quot;-v&quot; or &quot;--verbose&quot;</dt> 
<dd>Verbose: output additional messages and warnings.</dd> 
<dt>&quot;-n&quot; or &quot;--qn&quot; or &quot;--queryname&quot;</dt> 
<dd>Specify the query name. The query name is used as a heading in the web pages, therefore it should be a 'nice' looking version of the query string.</dd> 
<dt>&quot;-s&quot; or &quot;--qs&quot; or &quot;--querystring&quot;</dt> 
<dd>Specify the query string. The query string is the character string which will be submitted to the search engine. You may include special characters to group or to qualify the search.</dd> 
<dt>&quot;-e&quot; or &quot;--engine&quot;</dt> 
<dd>Specify the search engine. The query string will be submitted to the user specified search engine. <p>In many cases there are specialized versions of search engines. For example, <b>AltaVista::AdvancedWeb</b> and <b>AltaVista::News</b> allow more powerful and Usenet searches. See AltaVista or the man page for your search engine for details about specialized variations.</p> </dd> 
<dt>&quot;--listnewurls&quot;</dt> 
<dd>In addition to all the normal file maintenance, print all new URLs to STDOUT, one per line.</dd> 
<dt>&quot;-o&quot; or &quot;--options&quot;</dt> 
<dd>Specify the query options. The query options will be submitted to the user search engine with the query string. This feature permits modification of the query string for a specific search engine or option. More than one query option may be specified. <p>Example: &quot;-o what=news&quot; causes AltaVista to search Usenet. Although this works, the preferred mechanism in this case would be &quot;-e AltaVista::News&quot; or &quot;-e AltaVista::AdvancedNews&quot;. Options are intended for internal or expert use.</p> </dd> 
<dt>&quot;-f&quot; or &quot;--uf&quot; or &quot;--urlfilter&quot;</dt> 
<dd>This option specifies a regular expression which will be compared against the URLs of any results; if they match the case-insensitive regular expression, they will be removed from the hit set. <p>Example: &quot;-f '.*\.isi\.edu'&quot; avoids all of ISI's web pages.</p> </dd> 
<dt>&quot;--cleanup i&quot;</dt> 
<dd>Delete all traces of query results from more than i days ago. If --cleanup is given, all other options other than the qid will be ignored.</dd> 
<dt>&quot;--cmdline&quot;</dt> 
<dd>Reconstruct the complete command line (AutoSearch and all its arguments) that was used to create the query results. Command line will be shown on STDERR. If --cmdline is given, all other options other than the qid will be ignored.</dd> 
<dt>&quot;--mail user@address&quot; or &quot;-m user@address&quot;</dt> 
<dd>After search is complete, send email to that user, listing the NEW results. Email is HTML format. Requires the Email::Send and related modules. If you send email through an SMTP server, you must set environment variable SMTPSERVER to your server name or IP address. If your SMTP server requires password, you must set environment variables SMTPUSERNAME and SMTPPASSWORD. If you send email via sendmail, you should set environment variable SENDMAIL if the sendmail executable is not in the path.</dd> 
<dt>&quot;--emailfrom user@address&quot;</dt> 
<dd>If your outgoing mail server rejects email from certain users, you can use this argument to set the From: header.</dd> 
<dt>&quot;--userid bbunny&quot;</dt> 
<dd>If the search engine requires a login/password (e.g. Ebay::Completed), use this.</dd> 
<dt>&quot;--password Carr0t5&quot;</dt> 
<dd>If the search engine requires a login/password (e.g. Ebay::Mature), use this.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>AutoSearch</b> submits a query to a search engine, produces HTML pages that reflect the set of 'hits' (filtered search results) returned by the search engine, and tracks these results over time. The URL and title are displayed in the <i>qid/index.html</i>, the URL, the title, and description are displayed in the 'weekly' files.</p>
<p>To organize these results, each search result is placed in a query information directory (qid). The directory becomes the search results 'handle', an easy way to track a set of results. Thus a qid of &quot;/usr/local/htdocs/lsam/autosearch/load_balancing&quot; might locate the results on your web server at &quot;http://www.isi.edu/lsam/autosearch/load_balancing&quot;.</p>
<p>Inside the qid directory you will find files relating to this query. The primary file is <i>index.html</i>, which reflects the latest search results. Every not-filtered hit for every search is stored in <i>index.html</i>. When a hit is no longer found by the search engine it a removed from <i>index.html</i>. As new results for a search are returned from the search engine they are placed in <i>index.html</i>.</p>
<p>At the bottom of <i>index.html</i>, there is a heading &quot;Weekly Search Results&quot;, which is updated each time the search is submitted (see &quot;AUTOMATED SEARCHING&quot;). The list of search runs is stored in reverse chronological order. Runs which provide no new information are identified with</p>

<pre>        No Unique Results found for search on &lt;date&gt;
</pre>
<p>Runs which contain changes are identified by</p>

<pre>        Web search results for search on &lt;date&gt;
</pre>
<p>which will be linked a page detailing the changes from that run.</p>
<p>Detailed search results are noted in weekly files. These files are named <i>YYYYMMDD.html</i> and are stored in the qid directory. The weekly files include THE URL, title, and a the description (if available). The title is a link to the original web page.</p> <h2>AUTOMATED SEARCHING</h2>
<p>On UNIX-like systems, <b>cron</b>(1) may be used to establish periodic searches and the web pages will be maintained by <b>AutoSearch</b>. To establish the first search, use the first example under SYNOPSIS. You must specify the qid, query name and query string. If any of the items are missing, you will be interactively prompted for the missing item(s).</p>
<p>Once the first search is complete you can re-run the search with the second form under SYNOPSIS.</p>
<p>A cron entry like:</p>

<pre>    0 3 * * 1 /nfs/u1/wls/AutoSearch.pl /www/div7/lsam/autosearch/caching
</pre>
<p>might be used to run the search each Monday at 3:00 AM. The query name and query string may be repeated; but they will not be used. This means that with a cron line like:</p>

<pre>    0 3 * * 1 /nfs/u1/wls/AutoSearch.pl /www/div7/lsam/autosearch/caching -n caching -s caching
</pre>
<p>a whole new search series can be originated by</p>

<pre>    rm -r /www/div7/lsam/autosearch/caching
</pre>
<p>However, the only reason to start a new search series would be to throw away the old weekly files.</p>
<p>We don't recommend running searches more than once per day, but if so the per-run files will be updated in-place. Any changes are added to the page with a comment that &quot;Recently Added:&quot;; and deletions are indicated with &quot;Recently Suspended:.&quot;</p> <h2>CHANGING THE LOOK OF THE PAGES</h2>
<p>The basic format of these two pages is simple and customizable. One requirement is that the basic structure remain unchanged. HTML comments are used to identify sections of the document. Almost everything can be changed except for the strings which identify the section starts and ends.</p>
<p>Noteworthy tags and their meaning:</p>
<dl> 
<dt>&lt;!--Top--&gt;.*&lt;!--/Top--&gt;</dt> 
<dd>The text contained within this tag is placed at the top of the output page. If the text contains <i>AutoSearch WEB Searching</i>, then the query name will replace it. If the text does not contain this magic string and it is the first ever search, the user will be asked for a query name.</dd> 
<dt>&lt;!--Query{.*}/Query--&gt;</dt> 
<dd>The text contained between the braces is the query string. This is how <b>AutoSearch</b> maintains the query string. You may edit this string to change the query string; but only in <i>qid/index.html</i>. The text <i>ask user</i> is special and will force <b>AutoSearch</b> to request the search string from the user.</dd> 
<dt>&lt;!--SearchEngine{.*}/SearchEngine--&gt;</dt> 
<dd>The text contained between the braces is the search engine. Other engines supported are HotBot and Lycos. You may edit this string to change the engine used; but only in <i>qid/index.html</i>. The text <i>ask</i> <i>user</i> is special and will force <b>AutoSearch</b> to to request the search string from the user.</dd> 
<dt>&lt;!--QueryOptions{.*}/QueryOptions--&gt;</dt> 
<dd>The text contained between the braces specifies a query options. Multiple occurrences of this command are allowed to specify multiple options.</dd> 
<dt>&lt;!--URLFilter{.*}/URLFilter--&gt;</dt> 
<dd>The text contained between the braces is the URL filter. This is how <b>AutoSearch</b> maintains the filter. Again you may edit this string to change the query string; but only in <i>qid/index.html</i>. The text <i>ask user</i> is special and will force <b>AutoSearch</b> to ask the user (STDIN) for the query string. When setting up the first search, you must edit <i>first_index.html</i>, not <i>qid/index.html</i>. The URL filter is a standard perl5 regular expression. URLs which do not match will be kept.</dd> 
<dt>&lt;!--Bottom--&gt;.*&lt;!--/Bottom--&gt;</dt> 
<dd>The text contained within this tag is placed at the bottom of the output page. This is a good place to put navigation, page owner information, etc.</dd>
</dl>
<p>The remainder of the tags fall into a triplet of <i>~Heading</i>, <i>~Template</i>, and <i>~</i>, where ~ is Summary, Weekly, Appended, and Suspended. The sub-sections appear in the order given. To produce a section <b>AutoSearch</b> outputs the heading, the template, the section, n copies of the formatted data, and an /section. The tags and their function are:</p>
<dl> 
<dt>~Heading</dt> 
<dd>The heading tag identifies the heading for a section of the output file. The SummaryHeading is for the summary portion, etc. The section may be empty (e.g., Suspended) and thus no heading is output.</dd> 
<dt>~Template</dt> 
<dd>The template tag identifies how each item is to be formatted. Simple text replacement is used to change the template into the actual output text. The text to be replaced is noted in ALLCAPS.</dd> 
<dt>~</dt> 
<dd>This tag is used to locate the section (Summary, Weekly, etc.). This section represents the actual n-items of data.</dd>
</dl>
<p>You can edit these values in the <i>qid/index.html</i> page of an existing search. The file <i>first_index.html</i> (in the directory above <i>qid</i>) will be used as a default template for new queries.</p>
<p>Examples of these files can be seen in the pages under &quot;http://www.isi.edu/lsam/tools/autosearch/&quot;, or in the output generated by a new AutoSearch.</p> <h2>FILES</h2>
<dl> 
<dt><i>first_index.html</i></dt> 
<dd>optional file to determine the default format of the <i>index.html</i> file of a new query.</dd> 
<dt><i>first_date.html</i></dt> 
<dd>optional file to determine the default format of the <i>YYYYMMDD.html</i> file for a new query.</dd> 
<dt><i>qid/index.html</i></dt> 
<dd>(automatically created) latest search results, and reverse chronological list of periodic searches.</dd> 
<dt><i>qid/date.html</i></dt> 
<dd>file used as a template for the <i>YYYYMMDD.html</i> files.</dd> 
<dt><i>qid/YYYYMMDD.html</i></dt> 
<dd>(automatically created) summary of changes for a particular date (AKA 'Weekly' file).</dd>
</dl>
<p>Optional files <i>first_index.html</i> and <i>first_date.html</i> are used for the initial search as a template for <i>qid/index.html</i> and <i>date.html</i>, respectively. If either of these files does not exist; a default-default template is stored within the <i>AutoSearch</i> source. The intention of these two files is to permit a user to establish a framework for a group of search sets which have a common format. By leaving the default query name and query string alone, they will be overridden by command line inputs.</p> <h2>SEE ALSO</h2>
<p>For the library, see WWW::Search, for the perl regular expressions, see perlre.</p> <h2>AUTHORS</h2>
<p>Wm. L. Scheding</p>
<p><b>AutoSearch</b> is a re-implementation of an earlier version written by Kedar Jog.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-1997 University of Southern California. All rights reserved.</p>
<p>Redistribution and use in source and binary forms are permitted provided that the above copyright notice and this paragraph are duplicated in all such forms and that any documentation, advertising materials, and other materials related to such distribution and use acknowledge that the software was developed by the University of Southern California, Information Sciences Institute. The name of the University may not be used to endorse or promote products derived from this software without specific prior written permission.</p>
<p>THIS SOFTWARE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>DESIRED FEATURES</h2>
<p>These are good ideas that people have suggested.</p>
<dl> 
<dt>URL validation.</dt> 
<dd>Validate the status of each URL (with HTTP HEAD requests) and indicate this status in the output.</dd> 
<dt>Multi-search.</dt> 
<dd>It should be possible to merge the results of searches from two search-engines. If this merger were done as a new search engine, this operation would be transparent to AutoSearch.</dd>
</dl> <h2>BUGS</h2>
<p>None known at this time; please inform the maintainer mthurn@cpan.org if any crop up.</p>
