---
title: "MediaWiki::API(3)"
name: "mediawiki-api"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mediawiki-api/"
description: "MediaWiki::API – Provides a Perl interface to the MediaWiki API (https://www.mediawiki.org/wiki/API)"
---

<p>MediaWiki::API – Provides a Perl interface to the MediaWiki API (https://www.mediawiki.org/wiki/API)</p> <h2>VERSION</h2>
<p>Version 0.52</p> <h2>SYNOPSIS</h2>
<p>This module provides an interface between Perl and the MediaWiki API (https://www.mediawiki.org/wiki/API) allowing creation of scripts to automate editing and extraction of data from MediaWiki driven sites like Wikipedia.</p><pre><code>  use MediaWiki::API;
  my $mw = MediaWiki::API-&gt;new();
  $mw-&gt;{config}-&gt;{api_url} = 'https://en.wikipedia.org/w/api.php';
  # log in to the wiki
  $mw-&gt;login( { lgname =&gt; 'username', lgpassword =&gt; 'password' } )
    || die $mw-&gt;{error}-&gt;{code} . ': ' . $mw-&gt;{error}-&gt;{details};
  # get a list of articles in category
  my $articles = $mw-&gt;list ( {
    action =&gt; 'query',
    list =&gt; 'categorymembers',
    cmtitle =&gt; 'Category:Perl',
    cmlimit =&gt; 'max' } )
    || die $mw-&gt;{error}-&gt;{code} . ': ' . $mw-&gt;{error}-&gt;{details};
  # and print the article titles
  foreach (@{$articles}) {
      print "$_-&gt;{title}\n";
  }
  # get user info
  my $userinfo = $mw-&gt;api( {
    action =&gt; 'query',
    meta =&gt; 'userinfo',
    uiprop =&gt; 'blockinfo|hasmsg|groups|rights|options|editcount|ratelimits' } );
    ...</code></pre><h2>FUNCTIONS</h2> <h3>MediaWiki::API-&gt;new( $config_hashref )</h3>
<p>Returns a MediaWiki API object. You can pass a config as a hashref when calling new, or set the configuration later. When creating a new object, defaults for max lag and retries are set.</p>

<pre>  my $mw = MediaWiki::API-&gt;new( { api_url =&gt; 'https://en.wikipedia.org/w/api.php' }  );
</pre>
<p>Configuration options are</p>
<ul> <li>api_url = 'Path to mediawiki api.php';</li> <li>files_url = 'Base url for files'; (needed if the api returns a relative URL for images like /images/a/picture.jpg)</li> <li>upload_url = 'https://en.wikipedia.org/wiki/Special:Upload'; (path to the upload special page which is required if you want to upload images)</li> <li>on_error = Function reference to call if an error occurs in the module.</li> <li>use_http_get = Boolean 0 or 1 (defaults to 0). If set to 1, the perl module will use http GET method for accessing the api. By default it uses the POST method. Note that the module will still use POST for the api calls that require POST no matter what the value of this configuration option. Currently the following actions will work with GET: query, logout, paraminfo - see get_actions configuration below.</li> <li>get_actions = Hashref (defaults to { 'query' =&gt; 1, 'logout' =&gt; 1, 'paraminfo' =&gt; 1 } ). This contains the API actions that are supported by the http GET method if it is enabled. Some wikis may have extensions that add more functions that work with an http GET request. If so, you can add actions as needed.</li> <li>retries = Integer value; The number of retries to send an API request if an http error or JSON decoding error occurs. Defaults to 0 (try only once - don't retry). If max_retries is set to 4, and the wiki is down, the error won't be reported until after the 5th connection attempt.</li> <li>retry_delay = Integer value in seconds; The amount of time to wait before retrying a request if an HTTP error or JSON decoding error occurs.</li> <li>max_lag = Integer value in seconds; Wikipedia runs on a database cluster and as such high edit rates cause the slave servers to lag. If this config option is set then if the lag is more then the value of max_lag, the api will wait before retrying the request. 5 is a recommended value. More information about this subject can be found at https://www.mediawiki.org/wiki/Manual:Maxlag_parameter. note the config option includes an underscore so match the naming scheme of the other configuration options.</li> <li>max_lag_delay = Integer value in seconds; This configuration option specified the delay to wait before retrying a request when the server has reported a lag more than the value of max_lag. This defaults to 5 if using the max_lag configuration option.</li> <li>max_lag_retries = Integer value; The number of retries to send an API request if the server has reported a lag more than the value of max_lag. If the maximum retries is reached, an error is returned. Setting this to a negative value like -1 will mean the request is resent until the servers max_lag is below the threshold or another error occurs. Defaults to 4.</li> <li>no_proxy = Boolean; Set to 1 to Disable use of any proxy set in the environment. Note by default if you have proxy environment variables set, then the module will attempt to use them. This feature was added at version 0.29. Versions below this ignore any proxy settings, but you can set this yourself by doing MediaWiki::API-&gt;{ua}-&gt;<b>env_proxy()</b> after creating a new instance of the API class. More information about env_proxy can be found at http://search.cpan.org/~gaas/libwww-perl-5.834/lib/LWP/UserAgent.pm#Proxy_attributes</li>
</ul>
<p>An example for the on_error configuration could be something like:</p>

<pre>  $mw-&gt;{config}-&gt;{on_error} = \&amp;on_error;
  sub on_error {
    print &quot;Error code: &quot; . $mw-&gt;{error}-&gt;{code} . &quot;\n&quot;;
    print $mw-&gt;{error}-&gt;{stacktrace}.&quot;\n&quot;;
    die;
  }
</pre>
<p>Errors are stored in $mw-&gt;{error}-&gt;{code} with more information in $mw-&gt;{error}-&gt;{details}. $mw-&gt;{error}-&gt;{stacktrace} includes the details and a stacktrace to locate where any problems originated from (in some code which uses this module for example).</p>
<p>The error codes are as follows</p>
<ul> <li>ERR_NO_ERROR = 0 (No error)</li> <li>ERR_CONFIG = 1 (An error with the configuration)</li> <li>ERR_HTTP = 2 (An http related connection error)</li> <li>ERR_API = 3 (An error returned by the MediaWiki API)</li> <li>ERR_LOGIN = 4 (An error logging in to the MediaWiki)</li> <li>ERR_EDIT = 5 (An error with an editing function)</li> <li>ERR_PARAMS = 6 (An error with parameters passed to a helper function)</li> <li>ERR_UPLOAD = 7 (An error with the file upload facility)</li> <li>ERR_DOWNLOAD = 8 (An error with downloading a file)</li>
</ul>
<p>Other useful parameters and objects in the MediaWiki::API object are</p>
<ul> <li>MediaWiki::API-&gt;{ua} = The LWP::UserAgent object. You could modify this to get or modify the cookies (MediaWiki::API-&gt;{ua}-&gt;cookie_jar) or to change the UserAgent string sent by this perl module (MediaWiki::API-&gt;{ua}-&gt;agent)</li> <li>MediaWiki::API-&gt;{response} = the last response object returned by the LWP::UserAgent after an API request.</li>
</ul> <h3>MediaWiki::API-&gt;login( $query_hashref )</h3>
<p>Logs in to a MediaWiki. Parameters are those used by the MediaWiki API (https://www.mediawiki.org/wiki/API:Login). Returns a hashref with some login details, or undef on login failure. If Mediawiki sends requests a LoginToken the login is attempted again, but with the token sent from the initial login. Errors are stored in MediaWiki::API-&gt;{error}-&gt;{code} and MediaWiki::API-&gt;{error}-&gt;{details}.</p>

<pre>  my $mw = MediaWiki::API-&gt;new( { api_url =&gt; 'https://en.wikipedia.org/w/api.php' }  );
  #log in to the wiki
  $mw-&gt;login( {lgname =&gt; 'username', lgpassword =&gt; 'password' } )
    || die $mw-&gt;{error}-&gt;{code} . ': ' . $mw-&gt;{error}-&gt;{details};
</pre> <h3>MediaWiki::API-&gt;api( $query_hashref, $options_hashref )</h3>
<p>Call the MediaWiki API interface. Parameters are passed as a hashref which are described on the MediaWiki API page (https://www.mediawiki.org/wiki/API). returns a hashref with the results of the call or undef on failure with the error code and details stored in MediaWiki::API-&gt;{error}-&gt;{code} and MediaWiki::API-&gt;{error}-&gt;{details}. MediaWiki::API uses the LWP::UserAgent module to send the http requests to the MediaWiki API. After any API call, the response object returned by LWP::UserAgent is available in $mw-&gt;{response}. This function will NOT modify the input query_hashref in any way.</p>

<pre>  binmode STDOUT, ':utf8';
  # get the name of the site
  if ( my $ref = $mw-&gt;api( { action =&gt; 'query', meta =&gt; 'siteinfo' } ) ) {
    print $ref-&gt;{query}-&gt;{general}-&gt;{sitename};
  }
  # list of titles for &quot;Albert Einstein&quot; in different languages.
  my $titles = $mw-&gt;api( {
    action =&gt; 'query',
    titles =&gt; 'Albert Einstein',
    prop =&gt; 'langlinks',
    lllimit =&gt; 'max' } )
    || die $mw-&gt;{error}-&gt;{code} . ': ' . $mw-&gt;{error}-&gt;{details};
  my ($pageid,$langlinks) = each ( %{ $titles-&gt;{query}-&gt;{pages} } );
  foreach ( @{ $langlinks-&gt;{langlinks} } ) {
    print &quot;$_-&gt;{'*'}\n&quot;;
  }
</pre>
<p>MediaWiki's API uses UTF-8 and any 8 bit character string parameters are encoded automatically by the API call. If your parameters are already in UTF-8 this will be detected and the encoding will be skipped. If your parameters for some reason contain UTF-8 data but no UTF-8 flag is set (i.e. you did not use the &quot;use utf8;&quot; pragma) you should prevent re-encoding by passing an option skip_encoding =&gt; 1 in the $options_hash. For example:</p>

<pre> my $mw = MediaWiki::API-&gt;new();
 $mw-&gt;{config}-&gt;{api_url} = 'https://fr.wiktionary.org/w/api.php';
 my $query = {action =&gt; 'query',
   list =&gt; 'categorymembers',
   cmlimit =&gt; 'max'};
 $query-&gt;{cmtitle} =&quot;Cat\x{e9}gorie:moyen_fran\x{e7}ais&quot;; # latin1 string
 $mw-&gt;list ( $query ); # ok 
 $query-&gt;{cmtitle} = &quot;Cat&quot;. pack(&quot;U&quot;, 0xe9).&quot;gorie:moyen_fran&quot;.pack(&quot;U&quot;,0xe7).&quot;ais&quot;; # unicode string
 $mw-&gt;list ( $query ); # ok
 $query-&gt;{cmtitle} =&quot;Cat\x{c3}\x{a9}gorie:moyen_fran\x{c3}\x{a7}ais&quot;;  # unicode data without utf-8 flag
 # $mw-&gt;list ( $query ); # NOT OK
 $mw-&gt;list ( $query, {skip_encoding =&gt; 1} ); # ok
</pre>
<p>If you are calling an API function which requires a file upload, e.g. import or upload, specify the file to upload as an arrayref containing the local filename. The API may return a warning, for example to say the file is a duplicate. To ignore warnings and force an upload, use ignorewarnings =&gt; 1. All the parameters as with everything else can be found on the MediaWiki API page.</p>

<pre> $mw-&gt;api( {
   action =&gt; 'import',
   xml =&gt; ['wiki_dump.xml']
  } );
 $mw-&gt;api( {
   action =&gt; 'upload',
   filename =&gt; 'test.png',
   comment =&gt; 'a test image',
   file =&gt; ['test.png'],
  } );
</pre>
<p>You can also give the data to be uploaded directly, should you want to read the data in yourself. In this case, supply an arrayref with three parameters, starting with an &quot;undef&quot;, followed by the filename, and then a Content =&gt; $data pair containing the data.</p>

<pre> $mw-&gt;api( {
   action =&gt; 'import',
   xml =&gt; [ undef, 'wiki_dump.xml', Content =&gt; $data ]
  } );
 $mw-&gt;api( {
   action =&gt; 'upload',
   filename =&gt; 'test.png',
   comment =&gt; 'a test image',
   file =&gt; [ undef, 'test.png', Content =&gt; $data ],
  } );
</pre> <h3>MediaWiki::API-&gt;<b>logout()</b></h3>
<p>Log the current user out and clear associated cookies and edit tokens.</p> <h3>MediaWiki::API-&gt;edit( $query_hashref, $options_hashref )</h3>
<p>A helper function for doing edits using the MediaWiki API. Parameters are passed as a hashref which are described on the MediaWiki API editing page (https://www.mediawiki.org/wiki/API:Changing_wiki_content). Note that you need $wgEnableWriteAPI = true in your LocalSettings.php to use these features. This function will modify the input hashref.</p>
<p>Currently</p>
<ul> <li>Create/Edit pages (Mediawiki &gt;= 1.13 )</li> <li>Move pages (Mediawiki &gt;= 1.12 )</li> <li>Rollback (Mediawiki &gt;= 1.12 )</li> <li>Delete pages (Mediawiki &gt;= 1.12 )</li> <li>Upload images (Mediawiki &gt;= 1.16 )</li> <li>Import pages (Mediawiki &gt;= 1.15 )</li> <li>(Un)protect pages (Mediawiki &gt;= 1.12 )</li> <li>(Un)block users (Mediawiki &gt;= 1.12 )</li> <li>(Un)watch a page (Mediawiki &gt;= 1.18 )</li> <li>Email user (Mediawiki &gt;= 1.14 )</li> <li>Patrol changes (Mediawiki &gt;= 1.14 )</li>
</ul>
<p>are supported via this call. Use this call to edit pages without having to worry about getting an edit token from the API first. The function will cache edit tokens to speed up future edits.</p>
<p>Returns a hashref with the results of the call or undef on failure with the error code and details stored in MediaWiki::API-&gt;{error}-&gt;{code} and MediaWiki::API-&gt;{error}-&gt;{details}.</p>
<p>The options hashref currently has one optional parameter (skip_encoding =&gt; 1). This is described above in the MediaWiki::API-&gt;api call documentation.</p>
<p>Here are some example snippets of code. The first example is for adding some text to an existing page (if the page doesn't exist nothing will happen). Note that the timestamp for the revision we are changing is saved. This allows us to avoid edit conflicts. The value is passed back to the edit function, and if someone had edited the page in the meantime, an error will be returned.</p>

<pre>  my $pagename = &quot;Wikipedia:Sandbox&quot;;
  my $ref = $mw-&gt;get_page( { title =&gt; $pagename } );
  unless ( $ref-&gt;{missing} ) {
    my $timestamp = $ref-&gt;{timestamp};
    $mw-&gt;edit( {
      action =&gt; 'edit',
      title =&gt; $pagename,
      basetimestamp =&gt; $timestamp, # to avoid edit conflicts
      text =&gt; $ref-&gt;{'*'} . &quot;\nAdditional text&quot; } )
      || die $mw-&gt;{error}-&gt;{code} . ': ' . $mw-&gt;{error}-&gt;{details};
  }
</pre>
<p>The following code deletes a page with the name &quot;DeleteMe&quot;. You can specify a reason for the deletion, otherwise a generated reason will be used.</p>

<pre>  # delete a page
  $mw-&gt;edit( {
    action =&gt; 'delete', title =&gt; 'DeleteMe', reason =&gt; 'no longer needed' } ) 
    || die $mw-&gt;{error}-&gt;{code} . ': ' . $mw-&gt;{error}-&gt;{details};
</pre>
<p>This code moves a page from MoveMe to MoveMe2.</p>

<pre>  # move a page
  $mw-&gt;edit( {
    action =&gt; 'move', from =&gt; 'MoveMe', to =&gt; 'MoveMe2' } )
    || die $mw-&gt;{error}-&gt;{code} . ': ' . $mw-&gt;{error}-&gt;{details};
</pre>
<p>The following scrippet rolls back one or more edits from user MrVandal. If the user is not the last editor of the page, an error will be returned. If no user is passed, the edits for whoever last changed the page will be rolled back.</p>

<pre>  $mw-&gt;edit( {
    action =&gt; 'rollback', title =&gt; 'Sandbox', user =&gt; 'MrVandal' } )
    || die $mw-&gt;{error}-&gt;{code} . ': ' . $mw-&gt;{error}-&gt;{details};
</pre> <h3>MediaWiki::API-&gt;get_page( $params_hashref )</h3>
<p>A helper function for getting the most recent page contents (and other metadata) for a page. It calls the lower level api function with a revisions query to get the most recent revision.</p>

<pre>  # get some page contents
  my $page = $mw-&gt;get_page( { title =&gt; 'Main Page' } );
  # print page contents
  print $page-&gt;{'*'};
</pre>
<p>Returns a hashref with the following keys or undef on an error. If the page is missing then the returned hashref will contain only ns, title and a key called &quot;missing&quot;.</p>
<ul> <li>'*' - contents of page</li> <li>'pageid' - page id of page</li> <li>'revid' - revision id of page</li> <li>'timestamp' - timestamp of revision</li> <li>'user' - user who made revision</li> <li>'title' - the title of the page</li> <li>'ns' - the namespace the page is in</li> <li>'size' - size of page in bytes</li>
</ul>
<p>Full information about these can be read on (https://www.mediawiki.org/wiki/API:Query_-_Properties#revisions_.2F_rv)</p> <h3>MediaWiki::API-&gt;list( $query_hashref, $options_hashref )</h3>
<p>A helper function for getting lists using the MediaWiki API. Parameters are passed as a hashref which are described on the MediaWiki API editing page (https://www.mediawiki.org/wiki/API:Query_-_Lists). This function modifies the input query_hashref.</p>
<p>This function will return a reference to an array of hashes or undef on failure. It handles getting lists of data from the MediaWiki api, continuing the request with another connection if needed. The options_hashref currently has three parameters:</p>
<ul> <li>max =&gt; value</li> <li>hook =&gt; \&amp;function_hook</li> <li>skip_encoding =&gt; 1</li>
</ul>
<p>The value of max specifies the maximum &quot;queries&quot; which will be used to pull data out. For example the default limit per query is 10 items, but this can be raised to 500 for normal users and higher for sysops and bots. If the limit is raised to 500 and max was set to 2, a maximum of 1000 results would be returned.</p>
<p>If you wish to process large lists, for example the articles in a large category, you can pass a hook function, which will be passed a reference to an array of results for each query connection.</p>
<p>The skip_encoding parameter works as described above in the MediaWiki::API-&gt;api call documentation.</p>

<pre>  binmode STDOUT, ':utf8';
  # process the first 400 articles in the main namespace in the category &quot;Surnames&quot;.
  # get 100 at a time, with a max of 4 and pass each 100 to our hook.
  $mw-&gt;list ( { action =&gt; 'query',
                list =&gt; 'categorymembers',
                cmtitle =&gt; 'Category:Surnames',
                cmnamespace =&gt; 0,
                cmlimit=&gt;'100' },
              { max =&gt; 4, hook =&gt; \&amp;print_articles } )
  || die $mw-&gt;{error}-&gt;{code} . ': ' . $mw-&gt;{error}-&gt;{details};
  # print the name of each article
  sub print_articles {
    my ($ref) = @_;
    foreach (@$ref) {
      print &quot;$_-&gt;{title}\n&quot;;
    }
  }
</pre> <h3>MediaWiki::API-&gt;upload( $params_hashref )</h3>
<p>This function is deprecated. For uploading on mediawiki versions 1.16 or later, you are recommended to use MediaWiki::API-&gt;edit or MediaWiki::API-&gt;api directly, which has much better error handling, and supports uploading files by just passing a filename.</p>
<p>A function to upload files to a MediaWiki. This function does not use the MediaWiki API currently as support for file uploading is not yet implemented. Instead it uploads using the Special:Upload page, and as such an additional configuration value is needed.</p>

<pre>  my $mw = MediaWiki::API-&gt;new( {
   api_url =&gt; 'https://en.wikipedia.org/w/api.php' }  );
  # configure the special upload location.
  $mw-&gt;{config}-&gt;{upload_url} = 'https://en.wikipedia.org/wiki/Special:Upload';
</pre>
<p>The upload function is then called as follows</p>

<pre>  # upload a file to MediaWiki
  open FILE, &quot;myfile.jpg&quot; or die $!;
  binmode FILE;
  my ($buffer, $data);
  while ( read(FILE, $buffer, 65536) )  {
    $data .= $buffer;
  }
  close(FILE);
  $mw-&gt;upload( { title =&gt; 'file.jpg',
                 summary =&gt; 'This is the summary to go on the Image:file.jpg page',
                 data =&gt; $data } ) || die $mw-&gt;{error}-&gt;{code} . ': ' . $mw-&gt;{error}-&gt;{details};
</pre>
<p>Error checking is limited. Also note that the module will force a file upload, ignoring any warning for file size or overwriting an old file.</p> <h3>MediaWiki::API-&gt;download( $params_hashref )</h3>
<p>A function to download images/files from a MediaWiki. A file url may need to be configured if the api returns a relative URL.</p>

<pre>  my $mw = MediaWiki::API-&gt;new( {
    api_url =&gt; 'https://www.exotica.org.uk/mediawiki/api.php' }  );
  # configure the file url. Wikipedia doesn't need this but the ExoticA wiki does.
  $mw-&gt;{config}-&gt;{files_url} = 'https://www.exotica.org.uk';
</pre>
<p>The download function is then called as follows</p>

<pre>  my $file = $mw-&gt;download( { title =&gt; 'Image:Mythic-Beasts_Logo.png'} )
    || die $mw-&gt;{error}-&gt;{code} . ': ' . $mw-&gt;{error}-&gt;{details};
</pre>
<p>If the file does not exist (on the wiki) an empty string is returned. If the file is unable to be downloaded undef is returned.</p> <h2>AUTHOR</h2>
<p>Jools 'BuZz' Wills, &quot;&lt;buzz [at] exotica.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-mediawiki-api at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=MediaWiki-API&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MediaWiki::API
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MediaWiki-API&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MediaWiki-API&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/MediaWiki-API&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/MediaWiki-API&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<ul> <li>Carl Beckhorn (cbeckhorn [at] fastmail.fm) for ideas and support</li> <li>Stuart 'Kyzer' Caie (kyzer [at] 4u.net) for UnExoticA perl code and support</li> <li>Edward Chernenko (edwardspec [at] gmail.com) for his earlier MediaWiki module</li> <li>Dan Collins (EN.WP.ST47 [at] gmail.com) for bug reports and patches</li> <li>Jonas 'Spectral' Nyren (spectral [at] ludd.luth.se) for hints and tips!</li> <li>Jason 'XtC' Skelly (xtc [at] amigaguide.org) for moral support</li> <li>Nikolay Shaplov (n [at] shaplov.ru) for utf-8 patches and testing</li> <li>Jeremy Muhlich (jmuhlich [at] bitflood.org) for utf-8 patches and testing for api upload support patch</li>
</ul> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 - 2012 Jools Wills, all rights reserved.</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
