---
title: "WWW::Search(3)"
name: "www-search"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search/"
description: "WWW::Search – Virtual base class for WWW searches"
---

<p>WWW::Search – Virtual base class for WWW searches</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Search;
  my $sEngine = 'AltaVista';
  my $oSearch = new WWW::Search($sEngine);</code></pre><h2>DESCRIPTION</h2>
<p>This class is the parent for all access methods supported by the &quot;WWW::Search&quot; library. This library implements a Perl API to web-based search engines.</p>
<p>See README for a list of search engines currently supported, and for a lot of interesting high-level information about this distribution.</p>
<p>Search results can be limited, and there is a pause between each request to avoid overloading either the client or the server.</p> <h3>Sample program</h3>
<p>Here is a sample program:</p>

<pre>  my $sQuery = 'Columbus Ohio sushi restaurant';
  my $oSearch = new WWW::Search('AltaVista');
  $oSearch-&gt;native_query(WWW::Search::escape_query($sQuery));
  $oSearch-&gt;login($sUser, $sPassword);
  while (my $oResult = $oSearch-&gt;next_result())
    {
    print $oResult-&gt;url, &quot;\n&quot;;
    } # while
  $oSearch-&gt;logout;
</pre>
<p>Results are objects of type &quot;WWW::SearchResult&quot; (see WWW::SearchResult for details). Note that different backends support different result fields. All backends are required to support title and url.</p> <h2>SEE ALSO</h2>
<p>For specific search engines, see WWW::Search::TheEngineName (replacing TheEngineName with a particular search engine).</p>
<p>For details about the results of a search, see WWW::SearchResult.</p> <h2>METHODS AND FUNCTIONS FOR SEARCHERS</h2>
<dl> 
<dt>new</dt> 
<dd>To create a new WWW::Search, call  <pre>    $oSearch = new WWW::Search('SearchEngineName');
    </pre> <p>where SearchEngineName is replaced with a particular search engine. For example:</p>  <pre>    $oSearch = new WWW::Search('Yahoo');
    </pre> <p>If no search engine is specified, a default (currently 'Null::Empty') will be chosen for you.</p> </dd> 
<dt>version</dt> 
<dd>Returns the value of the $VERSION variable of the backend engine, or $WWW::Search::VERSION if the backend does not contain $VERSION.</dd> 
<dt>maintainer</dt> 
<dd>Returns the value of the $MAINTAINER variable of the backend engine, or $WWW::Search::MAINTAINER if the backend does not contain $MAINTAINER.</dd> 
<dt>installed_engines</dt> 
<dd>Returns a list of the names of all installed backends. We can not tell if they are up-to-date or working, though.  <pre>  use WWW::Search;
  my @asEngines = sort &amp;WWW::Search::installed_engines();
  local $&quot; = ', ';
  print (&quot; + These WWW::Search backends are installed: @asEngines\n&quot;);
  # Choose a backend at random (yes, this is rather silly):
  my $oSearch = WWW::Search-&gt;new($asEngines[rand(scalar(@asEngines))]);
    </pre> </dd> 
<dt>native_query</dt> 
<dd>Specify a query (and optional options) to the current search object. Previous query (if any) and its cached results (if any) will be thrown away. The option values and the query must be escaped; call <b>WWW::Search::escape_query()</b> to escape a string. The search process is not actually begun until &quot;results()&quot; or &quot;next_result()&quot; is called (lazy!), so native_query does not return anything. <p>Example:</p>  <pre>  $oSearch-&gt;native_query('search-engine-specific+escaped+query+string',
                        { option1 =&gt; 'able', option2 =&gt; 'baker' } );
    </pre> <p>The hash of options following the query string is optional. The query string is backend-specific. There are two kinds of options: options specific to the backend, and generic options applicable to multiple backends.</p> <p>Generic options all begin with 'search_'. Currently a few are supported:</p> </dd>
</dl> <dl> 
<dt>search_url</dt> 
<dd>Specifies the base URL for the search engine.</dd> 
<dt>search_debug</dt> 
<dd>Enables backend debugging. The default is 0 (no debugging).</dd> 
<dt>search_parse_debug</dt> 
<dd>Enables backend parser debugging. The default is 0 (no debugging).</dd> 
<dt>search_to_file FILE</dt> 
<dd>Causes the search results to be saved in a set of files prefixed by FILE. (Used internally by the test-suite, not intended for general use.)</dd> 
<dt>search_from_file FILE</dt> 
<dd>Reads a search from a set of files prefixed by FILE. (Used internally by the test-suite, not intended for general use.)</dd>
</dl> <p>Some backends may not implement these generic options, but any which do implement them must provide these semantics.</p>
<p>Backend-specific options are described in the documentation for each backend. In most cases the options and their values are packed together to create the query portion of the final URL.</p>
<p>Details about how the search string and option hash are interpreted might be found in the search-engine-specific manual pages (WWW::Search::SearchEngineName).</p> <dl> 
<dt>gui_query</dt> 
<dd>Specify a query to the current search object; the query will be performed with the engine's default options, as if it were typed by a user in a browser window. <p>Same arguments as &quot;native_query()&quot; above.</p> <p>Currently, this feature is supported by only a few backends; consult the documentation for each backend to see if it is implemented.</p> </dd> 
<dt>cookie_jar</dt> 
<dd>Call this method (anytime before asking for results) if you want to communicate cookie data with the search engine. Takes one argument, either a filename or an HTTP::Cookies object. If you give a filename, WWW::Search will attempt to read/store cookies there (by passing the filename to HTTP::Cookies::new).  <pre>  $oSearch-&gt;cookie_jar('/tmp/my_cookies');
    </pre> <p>If you give an HTTP::Cookies object, it is up to you to save the cookies if/when you wish.</p>  <pre>  use HTTP::Cookies;
  my $oJar = HTTP::Cookies-&gt;new(...);
  $oSearch-&gt;cookie_jar($oJar);
    </pre> <p>If you pass in no arguments, the cookie jar (if any) is returned.</p>  <pre>  my $oJar = $oSearch-&gt;cookie_jar;
  unless (ref $oJar) { print &quot;No jar&quot; };
    </pre> </dd> 
<dt>date_from</dt> 
<dd>Set/get the start date for limiting the query by a date range. See the documentation for each backend to find out if date ranges are supported.</dd> 
<dt>date_to</dt> 
<dd>Set/get the end date for limiting the query by a date range. See the documentation for each backend to find out if date ranges are supported.</dd> 
<dt>env_proxy</dt> 
<dd>Enable loading proxy settings from environment variables. The proxy URL will be read from $ENV{http_proxy}. The username for authentication will be read from $ENV{http_proxy_user}. The password for authentication will be read from $ENV{http_proxy_pwd}. <p>If you don't want to put passwords in the environment, one solution would be to subclass LWP::UserAgent and use $ENV{WWW_SEARCH_USERAGENT} instead (see user_agent below).</p> <p><b>env_proxy()</b> must be called before the first retrieval is attempted.</p> <p>Example:</p>  <pre>  $ENV{http_proxy     } = 'http://my.proxy.com:80';
  $ENV{http_proxy_user} = 'bugsbun';
  $ENV{http_proxy_pwd } = 'c4rr0t5';
  $oSearch-&gt;env_proxy('yes');  # Turn on with any true value
  ...
  $oSearch-&gt;env_proxy(0);  # Turn off with zero
  ...
  if ($oSearch-&gt;env_proxy)  # Test
    </pre> </dd> 
<dt>http_proxy</dt> 
<dd>Set up an HTTP proxy (for connections from behind a firewall). <p>Takes the same arguments as <b>LWP::UserAgent::proxy()</b>.</p> <p>This routine should be called before calling any of the result functions (any method with &quot;result&quot; in its name).</p> <p>Example:</p>  <pre>  # Turn on and set address:
  $oSearch-&gt;http_proxy(['http','ftp'] =&gt; 'http://proxy:8080');
  # Turn off:
  $oSearch-&gt;http_proxy('');
    </pre> </dd> 
<dt>http_proxy_user, http_proxy_pwd</dt> 
<dd>Set/get HTTP proxy authentication data. <p>These routines set/get username and password used in proxy authentication. Authentication is attempted only if all three items (proxy URL, username and password) have been set.</p> <p>Example:</p>  <pre>    $oSearch-&gt;http_proxy_user(&quot;myuser&quot;);
    $oSearch-&gt;http_proxy_pwd(&quot;mypassword&quot;);
    $oSearch-&gt;http_proxy_user(undef);   # Example for no authentication
    $username = $oSearch-&gt;http_proxy_user();
    </pre> </dd> 
<dt>maximum_to_retrieve</dt> 
<dd>Set the maximum number of hits to return. Queries resulting in more than this many hits will return the first hits, up to this limit. Although this specifies a maximum limit, search engines might return less than this number. <p>Defaults to 500.</p> <p>Example: <br/> $max = $oSearch-&gt;maximum_to_retrieve(100);</p> <p>You can also spell this method &quot;maximum_to_return&quot;.</p> </dd> 
<dt>maximum_to_return</dt> 
<dd>Synonym for maximum_to_retrieve</dd> 
<dt>timeout</dt> 
<dd>The maximum length of time any portion of the query should take, in seconds. <p>Defaults to 60.</p> <p>Example: <br/> $oSearch-&gt;timeout(120);</p> </dd> 
<dt>login</dt> 
<dd>Backends which need to login to the search engine should implement this function. Takes two arguments, user and password. Return nonzero if login was successful. Return undef or 0 if login failed.</dd> 
<dt>logout</dt> 
<dd>Backends which need to logout from the search engine should implement this function.</dd> 
<dt>approximate_result_count</dt> 
<dd>Some backends indicate how many results they have found, e.g. with a number shown at the top of the search results page. Note that there is no corresponding method that returns the actual count of results; that's because results are normally retrieved in batches (i.e. pages) and at any given time there's no way to know how big the final list of results will be. NEW: if request has not been made to the search provider, this method will return undef (used to return zero). NEW: if the results page does not explicitly indicate the result count, this method will return undef (used to return zero).</dd> 
<dt>approximate_hit_count</dt> 
<dd>This is an alias for <b>approximate_result_count()</b>.</dd> 
<dt>results</dt> 
<dd>Return all the results of a query as an array of WWW::SearchResult objects. <p>Note: This might take a while, because a web backend will keep asking the search engine for &quot;next page of results&quot; over and over until there are no more next pages, and THEN return from this function.</p> <p>If an error occurs at any time during query processing, it will be indicated in the <b>response()</b>.</p> <p>Example:</p>  <pre>    @results = $oSearch-&gt;results();
    # Go have a cup of coffee while the previous line executes...
    foreach $oResult (@results)
      {
      print $oResult-&gt;url(), &quot;\n&quot;;
      } # foreach
    </pre> </dd> 
<dt>next_result</dt> 
<dd>Call this method repeatedly to return each result of a query as a WWW::SearchResult object. Example:  <pre>    while ($oResult = $oSearch-&gt;next_result())
      {
      print $oResult-&gt;url(), &quot;\n&quot;;
      } # while
    </pre> <p>When there are no more results, or if an error occurs, <b>next_result()</b> will return undef.</p> <p>If an error occurs at any time during query processing, it will be indicated in the <b>response()</b>.</p> </dd> 
<dt>seek_result($offset)</dt> 
<dd>Set which result should be returned next time &quot;next_result()&quot; is called. Results are zero-indexed. <p>The only guaranteed valid offset is 0, which will replay the results from the beginning. In particular, seeking past the end of the current cached results probably will not do what you might think it should.</p> <p>Results are cached, so this does not re-issue the query or cause IO (unless you go off the end of the results). To re-do the query, create a new search object.</p> <p>Example:</p>  <pre>    $oSearch-&gt;seek_result(0);
    </pre> </dd> 
<dt>response</dt> 
<dd>Returns an HTTP::Response object which resulted from the most-recently-sent query. Errors can be detected like this:  <pre>    if (! $oSearch-&gt;response-&gt;is_success)
      {
      print STDERR &quot;Error:  &quot; . $oSearch-&gt;response-&gt;as_string() . &quot;\n&quot;;
      } # if
    </pre> <p>Note to backend authors: even if the backend does not involve the web, it should return an HTTP::Response object.</p> </dd> 
<dt>submit</dt> 
<dd>This method can be used to submit URLs to the search engines for indexing. Consult the documentation for each backend to find out if it is implemented there, and if so what the arguments are. <p>Returns an HTTP::Response object describing the result of the submission request. Consult the documentation for each backend to find out the meaning of the response.</p> </dd> 
<dt>opaque</dt> 
<dd>This function provides an application a place to store one opaque data element (or many, via a Perl reference). This facility is useful to (for example), maintain client-specific information in each active query when you have multiple concurrent queries.</dd> 
<dt>escape_query</dt> 
<dd>Escape a query. Before queries are sent to the internet, special characters must be escaped so that a proper URL can be formed. This is like escaping a URL, but all non-alphanumeric characters are escaped and and spaces are converted to &quot;+&quot;s. <p>Example:</p>  <pre>    $escaped = WWW::Search::escape_query('+hi +mom');
    # $escaped is now '%2Bhi+%2Bmom'
    </pre> <p>See also &quot;unescape_query()&quot;. NOTE that this is not a method, it is a plain function.</p> </dd> 
<dt>unescape_query</dt> 
<dd>Unescape a query. See &quot;escape_query()&quot; for details. <p>Example:</p>  <pre>    $unescaped = WWW::Search::unescape_query('%22hi+mom%22');
    # $unescaped eq q{&quot;hi mom&quot;}
    </pre> <p>NOTE that this is not a method, it is a plain function.</p> </dd> 
<dt>strip_tags</dt> 
<dd>Given a string, returns a copy of that string with HTML tags removed. This should be used by each backend as they insert the title and description values into the search results objects. <p>NOTE that this is not a method, it is a plain function.</p> </dd> 
<dt>is_http_proxy</dt> 
<dd>Returns true if proxy information is available.</dd>
</dl> <h2>METHODS AND FUNCTIONS FOR BACKEND PROGRAMMERS</h2>
<dl> 
<dt>reset_search</dt> 
<dd>Resets internal data structures to start over with a new search (on the same engine).</dd> 
<dt>is_http_proxy_auth_data</dt> 
<dd>Returns true if all authentication data (proxy URL, username, and password) are available.</dd> 
<dt>agent_name($sName)</dt> 
<dd>If your search engine rejects certain browser, you can trick it into thinking you're any browser type you want. See below under <b>user_agent()</b>.</dd> 
<dt>agent_email($sName)</dt> 
 
<dt>user_agent($NON_ROBOT)</dt> 
<dd>This internal routine creates a user-agent for derived classes that query the web. If any non-false argument is given, a normal LWP::UserAgent (rather than a LWP::RobotUA) is used. <p>Returns the user-agent object.</p> <p>If a backend needs the low-level LWP::UserAgent or LWP::RobotUA to have a particular name, $oSearch-&gt;<b>agent_name()</b> and possibly $oSearch-&gt;<b>agent_email()</b> should be called to set the desired values *before* calling $oSearch-&gt;<b>user_agent()</b>.</p> <p>If the environment variable WWW_SEARCH_USERAGENT has a value, it will be used as the class for a new user agent object. This class should be a subclass of LWP::UserAgent. For example,</p>  <pre>  $ENV{WWW_SEARCH_USERAGENT} = 'My::Own::UserAgent';
  # If this env.var. has no value,
  # LWP::UserAgent or LWP::RobotUA will be used.
  $oSearch = new WWW::Search('MyBackend');
  $oSearch-&gt;agent_name('MySpider');
  if ($iBackendWebsiteRequiresNonRobot)
    {
    $oSearch-&gt;user_agent('non-robot');
    }
  else
    {
    $oSearch-&gt;agent_email('me@here.com');
    $oSearch-&gt;user_agent();
    }
    </pre> <p>Backends should use robot-style user-agents whenever possible.</p> </dd> 
<dt>http_referer</dt> 
<dd>Get / set the value of the HTTP_REFERER variable for this search object. Some search engines might only accept requests that originated at some specific previous page. This method lets backend authors &quot;fake&quot; the previous page. Call this method before calling http_request.  <pre>  $oSearch-&gt;http_referer('http://prev.engine.com/wherever/setup.html');
  $oResponse = $oSearch-&gt;http_request('GET', $url);
    </pre> </dd> 
<dt>http_method</dt> 
<dd>Get / set the method to be used for the HTTP request. Must be either 'GET' or 'POST'. Call this method before calling http_request. (Normally you would set this during <b>_native_setup_search()</b>.) The default is 'GET'.  <pre>  $oSearch-&gt;http_method('POST');
    </pre> </dd> 
<dt>http_request($method, $url)</dt> 
<dd>Submit the HTTP request to the world, and return the response. Similar to LWP::UserAgent::request. Handles cookies, follows redirects, etc. Requires that http_referer already be set up, if needed.</dd> 
<dt>next_url</dt> 
<dd>Get or set the URL for the next backend request. This can be used to save the WWW::Search state between sessions (e.g. if you are showing pages of results to the user in a web browser). Before closing down a session, save the value of next_url:  <pre>  ...
  $oSearch-&gt;maximum_to_return(10);
  while ($oSearch-&gt;next_result) { ... }
  my $urlSave = $oSearch-&gt;next_url;
    </pre> <p>Then, when you start up the next session (e.g. after the user clicks your &quot;next&quot; button), restore this value before calling for the results:</p>  <pre>  $oSearch-&gt;native_query(...);
  $oSearch-&gt;next_url($urlSave);
  $oSearch-&gt;maximum_to_return(20);
  while ($oSearch-&gt;next_result) { ... }
    </pre> <p>WARNING: It is entirely up to you to keep your interface in sync with the number of hits per page being returned from the backend. And, we make no guarantees whether this method will work for any given backend. (Their caching scheme might not enable you to jump into the middle of a list of search results, for example.)</p> </dd> 
<dt>split_lines</dt> 
<dd>This internal routine splits data (typically the result of the web page retrieval) into lines in a way that is OS independent. If the first argument is a reference to an array, that array is taken to be a list of possible delimiters for this split. For example, Yahoo.pm uses &lt;p&gt; and &lt;dd&gt;&lt;li&gt; as &quot;line&quot; delimiters for convenience.</dd> 
<dt>generic_option</dt> 
<dd>This internal routine checks if an option is generic or backend specific. Currently all generic options begin with 'search_'. This routine is not a method.</dd> 
<dt>_native_setup_search</dt> 
<dd>Do some backend-specific initialization. It will be called with the same arguments as <b>native_query()</b>.</dd> 
<dt>setup_search</dt> 
<dd>This internal routine does generic Search setup. It calls &quot;_native_setup_search()&quot; to do backend-specific setup.</dd> 
<dt>need_to_delay</dt> 
<dd>A backend should override this method in order to dictate whether <b>user_agent_delay()</b> needs to be called before the next HTTP request is sent. Return any perlish true or zero value.</dd> 
<dt>user_agent_delay</dt> 
<dd>According to what <b>need_to_delay()</b> returns, <b>user_agent_delay()</b> will be called between requests to remote servers to avoid overloading them with many back-to-back requests.</dd> 
<dt>absurl</dt> 
<dd>An internal routine to convert a relative URL into a absolute URL. It takes two arguments, the 'base' url (usually the search engine CGI URL) and the URL to be converted. Returns a URI object.</dd> 
<dt>retrieve_some</dt> 
<dd>An internal routine to interface with &quot;_native_retrieve_some()&quot;. Checks for overflow.</dd> 
<dt>_native_retrieve_some</dt> 
<dd>Fetch the next page of results from the web engine, parse the results, and prepare for the next page of results. <p>If a backend defines this method, it is in total control of the WWW fetch, parsing, and preparing for the next page of results. See the WWW::Search::AltaVista module for example usage of the _native_retrieve_some method.</p> <p>An easier way to achieve this in a backend is to inherit _native_retrieve_some from WWW::Search, and do only the HTML parsing. Simply define a method _parse_tree which takes one argument, an HTML::TreeBuilder object, and returns an integer, the number of results found on this page. See the WWW::Search::Yahoo module for example usage of the _parse_tree method.</p> <p>A backend should, in general, define either <b>_parse_tree()</b> or <b>_native_retrieve_some()</b>, but not both.</p> <p>Additional features of the default _native_retrieve_some method:</p> <p>Sets $self-&gt;{_prev_url} to the URL of the page just retrieved.</p> <p>Calls $self-&gt;<b>preprocess_results_page()</b> on the raw HTML of the page.</p> <p>Then, parses the page with an HTML::TreeBuilder object and passes that populated object to $self-&gt;<b>_parse_tree()</b>.</p> <p>Additional notes on using the _parse_tree method:</p> <p>The built-in HTML::TreeBuilder object used to parse the page has store_comments turned ON. If a backend needs to use a subclassed or modified HTML::TreeBuilder object, the backend should set $self-&gt;{'_treebuilder'} to that object before any results are retrieved. The best place to do this is at the end of _native_setup_search.</p>  <pre>  my $oTree = new myTreeBuilder;
  $oTree-&gt;store_pis(1);  # for example
  $self-&gt;{'_treebuilder'} = $oTree;
    </pre> <p>When <b>_parse_tree()</b> is called, the $self-&gt;next_url is cleared. During parsing, the backend should set $self-&gt;next_url to the appropriate URL for the next page of results. (If <b>_parse_tree()</b> does not set the value, the search will end after parsing this page of results.)</p> <p>When <b>_parse_tree()</b> is called, the URL for the page being parsed can be found in $self-&gt;{_prev_url}.</p> </dd> 
<dt>result_as_HTML</dt> 
<dd>Given a WWW::SearchResult object, formats it human-readable with HTML.</dd> 
<dt>preprocess_results_page</dt> 
<dd>A filter on the raw HTML of the results page. This allows the backend to alter the HTML before it is parsed, such as to correct for known problems, HTML that can not be parsed correctly, etc. <p>Takes one argument, a string (the HTML webpage); returns one string (the same HTML, modified).</p> <p>This method is called from within _native_retrieve_some (above) before the HTML of the page is parsed.</p> <p>See the WWW::Search::Ebay distribution 2.07 or higher for example usage.</p> </dd> 
<dt>test_cases (DEPRECATED)</dt> 
<dd>Deprecated. <p>Returns the value of the $TEST_CASES variable of the backend engine.</p> </dd> 
<dt>hash_to_cgi_string (DEPRECATED)</dt> 
<dd>Given a reference to a hash of string =&gt; string, constructs a CGI parameter string that looks like 'key1=value1&amp;key2=value2'. <p>If the value is undef, the key will not be added to the string.</p> <p>At one time, for testing purposes, we asked backends to use this function rather than piecing the URL together by hand, to ensure that URLs are identical across platforms and software versions. But this is no longer necessary.</p> <p>Example:</p>  <pre>    $self-&gt;{_options} = {
                         'opt3' =&gt; 'val3',
                         'search_url' =&gt; 'http://www.deja.com/dnquery.xp',
                         'opt1' =&gt; 'val1',
                         'QRY' =&gt; $native_query,
                         'opt2' =&gt; 'val2',
                        };
    $self-&gt;{_next_url} = $self-&gt;{_options}{'search_url'} .'?'.
                         $self-&gt;hash_to_cgi_string($self-&gt;{_options});
    </pre> </dd>
</dl> <h2>IMPLEMENTING NEW BACKENDS</h2>
<p>&quot;WWW::Search&quot; supports backends to separate search engines. Each backend is implemented as a subclass of &quot;WWW::Search&quot;. WWW::Search::Yahoo provides a good sample backend.</p>
<p>A backend must have the routine &quot;_native_setup_search()&quot;. A backend must have the routine &quot;_native_retrieve_some()&quot; or &quot;_parse_tree()&quot;.</p>
<p>&quot;_native_setup_search()&quot; is invoked before the search. It is passed a single argument: the escaped, native version of the query.</p>
<p>&quot;_native_retrieve_some()&quot; is the core of a backend. It will be called periodically to fetch URLs. It should retrieve several hits from the search service and add them to the cache. It should return the number of hits found, or undef when there are no more hits.</p>
<p>Internally, &quot;_native_retrieve_some()&quot; typically sends an HTTP request to the search service, parses the HTML, extracts the links and descriptions, then saves the URL for the next page of results. See the code for the &quot;WWW::Search::AltaVista&quot; module for an example.</p>
<p>Alternatively, a backend can define the method &quot;_parse_tree()&quot; instead of &quot;_native_retrieve_some()&quot;. See the &quot;WWW::Search::Ebay&quot; module for a good example.</p>
<p>If you implement a new backend, please let the authors know.</p> <h2>BUGS AND DESIRED FEATURES</h2>
<p>The bugs are there for you to find (some people call them Easter Eggs).</p>
<p>Desired features:</p>
<dl> 
<dt>A portable query language.</dt> 
<dd>A portable language would easily allow you to move queries easily between different search engines. A query abstraction is non-trivial and unfortunately will not be done any time soon by the current maintainer. If you want to take a shot at it, please let me know.</dd>
</dl> <h2>AUTHOR</h2>
<p>John Heidemann &lt;johnh@isi.edu&gt; Maintained by Martin Thurn, &quot;mthurn@cpan.org&quot;, &lt;http://www.sandcrawler.com/SWB/cpan-modules.html&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1996 University of Southern California. All rights reserved.</p>
<p>Redistribution and use in source and binary forms are permitted provided that the above copyright notice and this paragraph are duplicated in all such forms and that any documentation, advertising materials, and other materials related to such distribution and use acknowledge that the software was developed by the University of Southern California, Information Sciences Institute. The name of the University may not be used to endorse or promote products derived from this software without specific prior written permission.</p>
<p>THIS SOFTWARE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
