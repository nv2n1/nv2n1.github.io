---
title: "lwptut(3)"
name: "lwptut"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwptut/"
description: "lwptut – - An LWP Tutorial"
---

<p>lwptut -- An LWP Tutorial</p> <h2>DESCRIPTION</h2>
<p>LWP (short for &quot;Library for WWW in Perl&quot;) is a very popular group of Perl modules for accessing data on the Web. Like most Perl module-distributions, each of LWP's component modules comes with documentation that is a complete reference to its interface. However, there are so many modules in LWP that it's hard to know where to start looking for information on how to do even the simplest most common things.</p>
<p>Really introducing you to using LWP would require a whole book -- a book that just happens to exist, called <i>Perl &amp; LWP</i>. But this article should give you a taste of how you can go about some common tasks with LWP.</p> <h3>Getting documents with LWP::Simple</h3>
<p>If you just want to get what's at a particular URL, the simplest way to do it is LWP::Simple's functions.</p>
<p>In a Perl program, you can call its get($url) function. It will try getting that URL's content. If it works, then it'll return the content; but if there's some error, it'll return undef.</p>

<pre>  my $url = 'http://www.npr.org/programs/fa/?todayDate=current';
    # Just an example: the URL for the most recent /Fresh Air/ show
  use LWP::Simple;
  my $content = get $url;
  die &quot;Couldn't get $url&quot; unless defined $content;
  # Then go do things with $content, like this:
  if($content =~ m/jazz/i) {
    print &quot;They're talking about jazz today on Fresh Air!\n&quot;;
  }
  else {
    print &quot;Fresh Air is apparently jazzless today.\n&quot;;
  }
</pre>
<p>The handiest variant on &quot;get&quot; is &quot;getprint&quot;, which is useful in Perl one-liners. If it can get the page whose URL you provide, it sends it to STDOUT; otherwise it complains to STDERR.</p>

<pre>  % perl -MLWP::Simple -e &quot;getprint 'http://www.cpan.org/RECENT'&quot;
</pre>
<p>That is the URL of a plain text file that lists new files in CPAN in the past two weeks. You can easily make it part of a tidy little shell command, like this one that mails you the list of new &quot;Acme::&quot; modules:</p>

<pre>  % perl -MLWP::Simple -e &quot;getprint 'http://www.cpan.org/RECENT'&quot;  \
     | grep &quot;/by-module/Acme&quot; | mail -s &quot;New Acme modules! Joy!&quot; $USER
</pre>
<p>There are other useful functions in LWP::Simple, including one function for running a HEAD request on a URL (useful for checking links, or getting the last-revised time of a URL), and two functions for saving/mirroring a URL to a local file. See the LWP::Simple documentation for the full details, or chapter 2 of <i>Perl</i> <i>&amp; LWP</i> for more examples.</p> <h3>The Basics of the LWP Class Model</h3>
<p>LWP::Simple's functions are handy for simple cases, but its functions don't support cookies or authorization, don't support setting header lines in the HTTP request, generally don't support reading header lines in the HTTP response (notably the full HTTP error message, in case of an error). To get at all those features, you'll have to use the full LWP class model.</p>
<p>While LWP consists of dozens of classes, the main two that you have to understand are LWP::UserAgent and HTTP::Response. LWP::UserAgent is a class for &quot;virtual browsers&quot; which you use for performing requests, and HTTP::Response is a class for the responses (or error messages) that you get back from those requests.</p>
<p>The basic idiom is &quot;$response = $browser-&gt;get($url)&quot;, or more fully illustrated:</p>

<pre>  # Early in your program:
  
  use LWP 5.64; # Loads all important LWP classes, and makes
                #  sure your version is reasonably recent.
  my $browser = LWP::UserAgent-&gt;new;
  
  ...
  
  # Then later, whenever you need to make a get request:
  my $url = 'http://www.npr.org/programs/fa/?todayDate=current';
  
  my $response = $browser-&gt;get( $url );
  die &quot;Can't get $url -- &quot;, $response-&gt;status_line
   unless $response-&gt;is_success;
  die &quot;Hey, I was expecting HTML, not &quot;, $response-&gt;content_type
   unless $response-&gt;content_type eq 'text/html';
     # or whatever content-type you're equipped to deal with
  # Otherwise, process the content somehow:
  
  if($response-&gt;decoded_content =~ m/jazz/i) {
    print &quot;They're talking about jazz today on Fresh Air!\n&quot;;
  }
  else {
    print &quot;Fresh Air is apparently jazzless today.\n&quot;;
  }
</pre>
<p>There are two objects involved: $browser, which holds an object of class LWP::UserAgent, and then the $response object, which is of class HTTP::Response. You really need only one browser object per program; but every time you make a request, you get back a new HTTP::Response object, which will have some interesting attributes:</p>
<ul> <li>A status code indicating success or failure (which you can test with &quot;$response-&gt;is_success&quot;).</li> <li>An HTTP status line that is hopefully informative if there's failure (which you can see with &quot;$response-&gt;status_line&quot;, returning something like &quot;404 Not Found&quot;).</li> <li>A MIME content-type like &quot;text/html&quot;, &quot;image/gif&quot;, &quot;application/xml&quot;, etc., which you can see with &quot;$response-&gt;content_type&quot;</li> <li>The actual content of the response, in &quot;$response-&gt;decoded_content&quot;. If the response is HTML, that's where the HTML source will be; if it's a GIF, then &quot;$response-&gt;decoded_content&quot; will be the binary GIF data.</li> <li>And dozens of other convenient and more specific methods that are documented in the docs for HTTP::Response, and its superclasses HTTP::Message and HTTP::Headers.</li>
</ul> <h3>Adding Other HTTP Request Headers</h3>
<p>The most commonly used syntax for requests is &quot;$response = $browser-&gt;get($url)&quot;, but in truth, you can add extra HTTP header lines to the request by adding a list of key-value pairs after the URL, like so:</p>

<pre>  $response = $browser-&gt;get( $url, $key1, $value1, $key2, $value2, ... );
</pre>
<p>For example, here's how to send some commonly used headers, in case you're dealing with a site that would otherwise reject your request:</p>

<pre>  my @ns_headers = (
   'User-Agent' =&gt; 'Mozilla/4.76 [en] (Win98; U)',
   'Accept' =&gt; 'image/gif, image/x-xbitmap, image/jpeg, image/pjpeg, image/png, */*',
   'Accept-Charset' =&gt; 'iso-8859-1,*,utf-8',
   'Accept-Language' =&gt; 'en-US',
  );
  ...
  
  $response = $browser-&gt;get($url, @ns_headers);
</pre>
<p>If you weren't reusing that array, you could just go ahead and do this:</p>

<pre>  $response = $browser-&gt;get($url,
   'User-Agent' =&gt; 'Mozilla/4.76 [en] (Win98; U)',
   'Accept' =&gt; 'image/gif, image/x-xbitmap, image/jpeg, image/pjpeg, image/png, */*',
   'Accept-Charset' =&gt; 'iso-8859-1,*,utf-8',
   'Accept-Language' =&gt; 'en-US',
  );
</pre>
<p>If you were only ever changing the 'User-Agent' line, you could just change the $browser object's default line from &quot;libwww-perl/5.65&quot; (or the like) to whatever you like, using the LWP::UserAgent &quot;agent&quot; method:</p>

<pre>   $browser-&gt;agent('Mozilla/4.76 [en] (Win98; U)');
</pre> <h3>Enabling Cookies</h3>
<p>A default LWP::UserAgent object acts like a browser with its cookies support turned off. There are various ways of turning it on, by setting its &quot;cookie_jar&quot; attribute. A &quot;cookie jar&quot; is an object representing a little database of all the HTTP cookies that a browser knows about. It can correspond to a file on disk or an in-memory object that starts out empty, and whose collection of cookies will disappear once the program is finished running.</p>
<p>To give a browser an in-memory empty cookie jar, you set its &quot;cookie_jar&quot; attribute like so:</p>

<pre>  use HTTP::CookieJar::LWP;
  $browser-&gt;cookie_jar( HTTP::CookieJar::LWP-&gt;new );
</pre>
<p>To save a cookie jar to disk, see &quot;dump_cookies&quot; in HTTP::CookieJar. To load cookies from disk into a jar, see &quot;load_cookies&quot; in HTTP::CookieJar.</p> <h3>Posting Form Data</h3>
<p>Many HTML forms send data to their server using an HTTP POST request, which you can send with this syntax:</p>

<pre> $response = $browser-&gt;post( $url,
   [
     formkey1 =&gt; value1, 
     formkey2 =&gt; value2, 
     ...
   ],
 );
</pre>
<p>Or if you need to send HTTP headers:</p>

<pre> $response = $browser-&gt;post( $url,
   [
     formkey1 =&gt; value1, 
     formkey2 =&gt; value2, 
     ...
   ],
   headerkey1 =&gt; value1, 
   headerkey2 =&gt; value2, 
 );
</pre>
<p>For example, the following program makes a search request to AltaVista (by sending some form data via an HTTP POST request), and extracts from the HTML the report of the number of matches:</p>

<pre>  use strict;
  use warnings;
  use LWP 5.64;
  my $browser = LWP::UserAgent-&gt;new;
  my $word = 'tarragon';
  my $url = 'http://search.yahoo.com/yhs/search';
  my $response = $browser-&gt;post( $url,
    [ 'q' =&gt; $word,  # the Altavista query string
      'fr' =&gt; 'altavista', 'pg' =&gt; 'q', 'avkw' =&gt; 'tgz', 'kl' =&gt; 'XX',
    ]
  );
  die &quot;$url error: &quot;, $response-&gt;status_line
   unless $response-&gt;is_success;
  die &quot;Weird content type at $url -- &quot;, $response-&gt;content_type
   unless $response-&gt;content_is_html;
  if( $response-&gt;decoded_content =~ m{([0-9,]+)(?:&lt;.*?&gt;)? results for} ) {
    # The substring will be like &quot;996,000&lt;/strong&gt; results for&quot;
    print &quot;$word: $1\n&quot;;
  }
  else {
    print &quot;Couldn't find the match-string in the response\n&quot;;
  }
</pre> <h3>Sending GET Form Data</h3>
<p>Some HTML forms convey their form data not by sending the data in an HTTP POST request, but by making a normal GET request with the data stuck on the end of the URL. For example, if you went to &quot;www.imdb.com&quot; and ran a search on &quot;Blade Runner&quot;, the URL you'd see in your browser window would be:</p>

<pre>  http://www.imdb.com/find?s=all&amp;q=Blade+Runner
</pre>
<p>To run the same search with LWP, you'd use this idiom, which involves the URI class:</p>

<pre>  use URI;
  my $url = URI-&gt;new( 'http://www.imdb.com/find' );
    # makes an object representing the URL
  $url-&gt;query_form(  # And here the form data pairs:
    'q' =&gt; 'Blade Runner',
    's' =&gt; 'all',
  );
  my $response = $browser-&gt;get($url);
</pre>
<p>See chapter 5 of <i>Perl &amp; LWP</i> for a longer discussion of HTML forms and of form data, and chapters 6 through 9 for a longer discussion of extracting data from HTML.</p> <h3>Absolutizing URLs</h3>
<p>The URI class that we just mentioned above provides all sorts of methods for accessing and modifying parts of URLs (such as asking sort of URL it is with &quot;$url-&gt;scheme&quot;, and asking what host it refers to with &quot;$url-&gt;host&quot;, and so on, as described in the docs for the URI class. However, the methods of most immediate interest are the &quot;query_form&quot; method seen above, and now the &quot;new_abs&quot; method for taking a probably-relative URL string (like &quot;../foo.html&quot;) and getting back an absolute URL (like &quot;http://www.perl.com/stuff/foo.html&quot;), as shown here:</p>

<pre>  use URI;
  $abs = URI-&gt;new_abs($maybe_relative, $base);
</pre>
<p>For example, consider this program that matches URLs in the HTML list of new modules in CPAN:</p>

<pre>  use strict;
  use warnings;
  use LWP;
  my $browser = LWP::UserAgent-&gt;new;
  
  my $url = 'http://www.cpan.org/RECENT.html';
  my $response = $browser-&gt;get($url);
  die &quot;Can't get $url -- &quot;, $response-&gt;status_line
   unless $response-&gt;is_success;
  
  my $html = $response-&gt;decoded_content;
  while( $html =~ m/&lt;A HREF=\&quot;(.*?)\&quot;/g ) {
    print &quot;$1\n&quot;;
  }
</pre>
<p>When run, it emits output that starts out something like this:</p>

<pre>  MIRRORING.FROM
  RECENT
  RECENT.html
  authors/00whois.html
  authors/01mailrc.txt.gz
  authors/id/A/AA/AASSAD/CHECKSUMS
  ...
</pre>
<p>However, if you actually want to have those be absolute URLs, you can use the URI module's &quot;new_abs&quot; method, by changing the &quot;while&quot; loop to this:</p>

<pre>  while( $html =~ m/&lt;A HREF=\&quot;(.*?)\&quot;/g ) {
    print URI-&gt;new_abs( $1, $response-&gt;base ) ,&quot;\n&quot;;
  }
</pre>
<p>(The &quot;$response-&gt;base&quot; method from HTTP::Message is for returning what URL should be used for resolving relative URLs -- it's usually just the same as the URL that you requested.)</p>
<p>That program then emits nicely absolute URLs:</p>

<pre>  http://www.cpan.org/MIRRORING.FROM
  http://www.cpan.org/RECENT
  http://www.cpan.org/RECENT.html
  http://www.cpan.org/authors/00whois.html
  http://www.cpan.org/authors/01mailrc.txt.gz
  http://www.cpan.org/authors/id/A/AA/AASSAD/CHECKSUMS
  ...
</pre>
<p>See chapter 4 of <i>Perl &amp; LWP</i> for a longer discussion of URI objects.</p>
<p>Of course, using a regexp to match hrefs is a bit simplistic, and for more robust programs, you'll probably want to use an HTML-parsing module like HTML::LinkExtor or HTML::TokeParser or even maybe HTML::TreeBuilder.</p> <h3>Other Browser Attributes</h3>
<p>LWP::UserAgent objects have many attributes for controlling how they work. Here are a few notable ones:</p>
<ul> <li>&quot;$browser-&gt;timeout(15);&quot; <p>This sets this browser object to give up on requests that don't answer within 15 seconds.</p> </li> <li>&quot;$browser-&gt;protocols_allowed( [ 'http', 'gopher'] );&quot; <p>This sets this browser object to not speak any protocols other than HTTP and gopher. If it tries accessing any other kind of URL (like an &quot;ftp:&quot; or &quot;mailto:&quot; or &quot;news:&quot; URL), then it won't actually try connecting, but instead will immediately return an error code 500, with a message like &quot;Access to 'ftp' URIs has been disabled&quot;.</p> </li> <li>&quot;use LWP::ConnCache; $browser-&gt;conn_cache(LWP::ConnCache-&gt;new());&quot; <p>This tells the browser object to try using the HTTP/1.1 &quot;Keep-Alive&quot; feature, which speeds up requests by reusing the same socket connection for multiple requests to the same server.</p> </li> <li>&quot;$browser-&gt;agent( 'SomeName/1.23 (more info here maybe)' )&quot; <p>This changes how the browser object will identify itself in the default &quot;User-Agent&quot; line is its HTTP requests. By default, it'll send &quot;libwww-perl/<i>versionnumber</i>&quot;, like &quot;libwww-perl/5.65&quot;. You can change that to something more descriptive like this:</p>  <pre>  $browser-&gt;agent( 'SomeName/3.14 (contact@robotplexus.int)' );
    </pre> <p>Or if need be, you can go in disguise, like this:</p>  <pre>  $browser-&gt;agent( 'Mozilla/4.0 (compatible; MSIE 5.12; Mac_PowerPC)' );
    </pre> </li> <li>&quot;push @{ $ua-&gt;requests_redirectable }, 'POST';&quot; <p>This tells this browser to obey redirection responses to POST requests (like most modern interactive browsers), even though the HTTP RFC says that should not normally be done.</p> </li>
</ul>
<p>For more options and information, see the full documentation for LWP::UserAgent.</p> <h3>Writing Polite Robots</h3>
<p>If you want to make sure that your LWP-based program respects <i>robots.txt</i> files and doesn't make too many requests too fast, you can use the LWP::RobotUA class instead of the LWP::UserAgent class.</p>
<p>LWP::RobotUA class is just like LWP::UserAgent, and you can use it like so:</p>

<pre>  use LWP::RobotUA;
  my $browser = LWP::RobotUA-&gt;new('YourSuperBot/1.34', 'you@yoursite.com');
    # Your bot's name and your email address
  my $response = $browser-&gt;get($url);
</pre>
<p>But HTTP::RobotUA adds these features:</p>
<ul> <li>If the <i>robots.txt</i> on $url's server forbids you from accessing $url, then the $browser object (assuming it's of class LWP::RobotUA) won't actually request it, but instead will give you back (in $response) a 403 error with a message &quot;Forbidden by robots.txt&quot;. That is, if you have this line:  <pre>  die &quot;$url -- &quot;, $response-&gt;status_line, &quot;\nAborted&quot;
   unless $response-&gt;is_success;
    </pre> <p>then the program would die with an error message like this:</p>  <pre>  http://whatever.site.int/pith/x.html -- 403 Forbidden by robots.txt
  Aborted at whateverprogram.pl line 1234
    </pre> </li> <li>If this $browser object sees that the last time it talked to $url's server was too recently, then it will pause (via &quot;sleep&quot;) to avoid making too many requests too often. How long it will pause for, is by default one minute -- but you can control it with the &quot;$browser-&gt;delay( <i>minutes</i> )&quot; attribute. <p>For example, this code:</p>  <pre>  $browser-&gt;delay( 7/60 );
    </pre> <p>...means that this browser will pause when it needs to avoid talking to any given server more than once every 7 seconds.</p> </li>
</ul>
<p>For more options and information, see the full documentation for LWP::RobotUA.</p> <h3>Using Proxies</h3>
<p>In some cases, you will want to (or will have to) use proxies for accessing certain sites and/or using certain protocols. This is most commonly the case when your LWP program is running (or could be running) on a machine that is behind a firewall.</p>
<p>To make a browser object use proxies that are defined in the usual environment variables (&quot;HTTP_PROXY&quot;, etc.), just call the &quot;env_proxy&quot; on a user-agent object before you go making any requests on it. Specifically:</p>

<pre>  use LWP::UserAgent;
  my $browser = LWP::UserAgent-&gt;new;
  
  # And before you go making any requests:
  $browser-&gt;env_proxy;
</pre>
<p>For more information on proxy parameters, see the LWP::UserAgent documentation, specifically the &quot;proxy&quot;, &quot;env_proxy&quot;, and &quot;no_proxy&quot; methods.</p> <h3>HTTP Authentication</h3>
<p>Many web sites restrict access to documents by using &quot;HTTP Authentication&quot;. This isn't just any form of &quot;enter your password&quot; restriction, but is a specific mechanism where the HTTP server sends the browser an HTTP code that says &quot;That document is part of a protected 'realm', and you can access it only if you re-request it and add some special authorization headers to your request&quot;.</p>
<p>For example, the Unicode.org admins stop email-harvesting bots from harvesting the contents of their mailing list archives, by protecting them with HTTP Authentication, and then publicly stating the username and password (at &quot;http://www.unicode.org/mail-arch/&quot;) -- namely username &quot;unicode-ml&quot; and password &quot;unicode&quot;.</p>
<p>For example, consider this URL, which is part of the protected area of the web site:</p>

<pre>  http://www.unicode.org/mail-arch/unicode-ml/y2002-m08/0067.html
</pre>
<p>If you access that with a browser, you'll get a prompt like &quot;Enter username and password for 'Unicode-MailList-Archives' at server 'www.unicode.org'&quot;.</p>
<p>In LWP, if you just request that URL, like this:</p>

<pre>  use LWP;
  my $browser = LWP::UserAgent-&gt;new;
  my $url =
   'http://www.unicode.org/mail-arch/unicode-ml/y2002-m08/0067.html';
  my $response = $browser-&gt;get($url);
  die &quot;Error: &quot;, $response-&gt;header('WWW-Authenticate') || 'Error accessing',
    #  ('WWW-Authenticate' is the realm-name)
    &quot;\n &quot;, $response-&gt;status_line, &quot;\n at $url\n Aborting&quot;
   unless $response-&gt;is_success;
</pre>
<p>Then you'll get this error:</p>

<pre>  Error: Basic realm=&quot;Unicode-MailList-Archives&quot;
   401 Authorization Required
   at http://www.unicode.org/mail-arch/unicode-ml/y2002-m08/0067.html
   Aborting at auth1.pl line 9.  [or wherever]
</pre>
<p>...because the $browser doesn't know any the username and password for that realm (&quot;Unicode-MailList-Archives&quot;) at that host (&quot;www.unicode.org&quot;). The simplest way to let the browser know about this is to use the &quot;credentials&quot; method to let it know about a username and password that it can try using for that realm at that host. The syntax is:</p>

<pre>  $browser-&gt;credentials(
    'servername:portnumber',
    'realm-name',
   'username' =&gt; 'password'
  );
</pre>
<p>In most cases, the port number is 80, the default TCP/IP port for HTTP; and you usually call the &quot;credentials&quot; method before you make any requests. For example:</p>

<pre>  $browser-&gt;credentials(
    'reports.mybazouki.com:80',
    'web_server_usage_reports',
    'plinky' =&gt; 'banjo123'
  );
</pre>
<p>So if we add the following to the program above, right after the &quot;$browser = LWP::UserAgent-&gt;new;&quot; line...</p>

<pre>  $browser-&gt;credentials(  # add this to our $browser 's &quot;key ring&quot;
    'www.unicode.org:80',
    'Unicode-MailList-Archives',
    'unicode-ml' =&gt; 'unicode'
  );
</pre>
<p>...then when we run it, the request succeeds, instead of causing the &quot;die&quot; to be called.</p> <h3>Accessing HTTPS URLs</h3>
<p>When you access an HTTPS URL, it'll work for you just like an HTTP URL would -- if your LWP installation has HTTPS support (via an appropriate Secure Sockets Layer library). For example:</p>

<pre>  use LWP;
  my $url = 'https://www.paypal.com/';   # Yes, HTTPS!
  my $browser = LWP::UserAgent-&gt;new;
  my $response = $browser-&gt;get($url);
  die &quot;Error at $url\n &quot;, $response-&gt;status_line, &quot;\n Aborting&quot;
   unless $response-&gt;is_success;
  print &quot;Whee, it worked!  I got that &quot;,
   $response-&gt;content_type, &quot; document!\n&quot;;
</pre>
<p>If your LWP installation doesn't have HTTPS support set up, then the response will be unsuccessful, and you'll get this error message:</p>

<pre>  Error at https://www.paypal.com/
   501 Protocol scheme 'https' is not supported
   Aborting at paypal.pl line 7.   [or whatever program and line]
</pre>
<p>If your LWP installation <i>does</i> have HTTPS support installed, then the response should be successful, and you should be able to consult $response just like with any normal HTTP response.</p>
<p>For information about installing HTTPS support for your LWP installation, see the helpful <i>README.SSL</i> file that comes in the libwww-perl distribution.</p> <h3>Getting Large Documents</h3>
<p>When you're requesting a large (or at least potentially large) document, a problem with the normal way of using the request methods (like &quot;$response = $browser-&gt;get($url)&quot;) is that the response object in memory will have to hold the whole document -- <i>in memory</i>. If the response is a thirty megabyte file, this is likely to be quite an imposition on this process's memory usage.</p>
<p>A notable alternative is to have LWP save the content to a file on disk, instead of saving it up in memory. This is the syntax to use:</p>

<pre>  $response = $ua-&gt;get($url,
                         ':content_file' =&gt; $filespec,
                      );
</pre>
<p>For example,</p>

<pre>  $response = $ua-&gt;get('http://search.cpan.org/',
                         ':content_file' =&gt; '/tmp/sco.html'
                      );
</pre>
<p>When you use this &quot;:content_file&quot; option, the $response will have all the normal header lines, but &quot;$response-&gt;content&quot; will be empty. Errors writing to the content file (for example due to permission denied or the filesystem being full) will be reported via the &quot;Client-Aborted&quot; or &quot;X-Died&quot; response headers, and not the &quot;is_success&quot; method:</p>

<pre>  if ($response-&gt;header('Client-Aborted') eq 'die') {
    # handle error ...
</pre>
<p>Note that this &quot;:content_file&quot; option isn't supported under older versions of LWP, so you should consider adding &quot;use LWP 5.66;&quot; to check the LWP version, if you think your program might run on systems with older versions.</p>
<p>If you need to be compatible with older LWP versions, then use this syntax, which does the same thing:</p>

<pre>  use HTTP::Request::Common;
  $response = $ua-&gt;request( GET($url), $filespec );
</pre> <h2>SEE ALSO</h2>
<p>Remember, this article is just the most rudimentary introduction to LWP -- to learn more about LWP and LWP-related tasks, you really must read from the following:</p>
<ul> <li>LWP::Simple -- simple functions for getting/heading/mirroring URLs</li> <li>LWP -- overview of the libwww-perl modules</li> <li>LWP::UserAgent -- the class for objects that represent &quot;virtual browsers&quot;</li> <li>HTTP::Response -- the class for objects that represent the response to a LWP response, as in &quot;$response = $browser-&gt;get(...)&quot;</li> <li>HTTP::Message and HTTP::Headers -- classes that provide more methods to HTTP::Response.</li> <li>URI -- class for objects that represent absolute or relative URLs</li> <li>URI::Escape -- functions for URL-escaping and URL-unescaping strings (like turning &quot;this &amp; that&quot; to and from &quot;this%20%26%20that&quot;).</li> <li>HTML::Entities -- functions for HTML-escaping and HTML-unescaping strings (like turning &quot;C. &amp; E. Brontë&quot; to and from &quot;C. &amp;amp; E. Bront&amp;euml;&quot;)</li> <li>HTML::TokeParser and HTML::TreeBuilder -- classes for parsing HTML</li> <li>HTML::LinkExtor -- class for finding links in HTML documents</li> <li>The book <i>Perl &amp; LWP</i> by Sean M. Burke. O'Reilly &amp; Associates, 2002. ISBN: 0-596-00178-9, &lt;http://oreilly.com/catalog/perllwp/&gt;. The whole book is also available free online: &lt;http://lwp.interglacial.com&gt;.</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2002, Sean M. Burke. You can redistribute this document and/or modify it, but only under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke &quot;sburke@cpan.org&quot;</p>
