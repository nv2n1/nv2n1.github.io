---
title: "WWW::Mechanize::FAQ(3)"
name: "www-mechanize-faq"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize-faq/"
description: "WWW::Mechanize::FAQ – Frequently Asked Questions about WWW::Mechanize"
---

<p>WWW::Mechanize::FAQ – Frequently Asked Questions about WWW::Mechanize</p> <h2>VERSION</h2>
<p>version 2.22</p> <h2>How to get help with WWW::Mechanize</h2>
<p>If your question isn't answered here in the FAQ, please turn to the communities at:</p>
<ul> <li>StackOverflow &lt;https://stackoverflow.com/questions/tagged/www-mechanize&gt;</li> <li>#lwp on irc.perl.org</li> <li>&lt;http://perlmonks.org&gt;</li> <li>The libwww-perl mailing list at &lt;http://lists.perl.org&gt;</li>
</ul> <h2>JavaScript</h2> <h3>I have this web page that has JavaScript on it, and my Mech program doesn't work.</h3>
<p>That's because WWW::Mechanize doesn't operate on the JavaScript. It only understands the HTML parts of the page.</p> <h3>I thought Mech was supposed to work like a web browser.</h3>
<p>It does pretty much, but it doesn't support JavaScript.</p>
<p>I added some basic attempts at picking up URLs in &quot;window.open()&quot; calls and return them in &quot;$mech-&gt;links&quot;. They work sometimes.</p>
<p>Since Javascript is completely visible to the client, it cannot be used to prevent a scraper from following links. But it can make life difficult. If you want to scrape specific pages, then a solution is always possible.</p>
<p>One typical use of Javascript is to perform argument checking before posting to the server. The URL you want is probably just buried in the Javascript function. Do a regular expression match on &quot;$mech-&gt;content()&quot; to find the link that you want and &quot;$mech-&gt;get&quot; it directly (this assumes that you know what you are looking for in advance).</p>
<p>In more difficult cases, the Javascript is used for URL mangling to satisfy the needs of some middleware. In this case you need to figure out what the Javascript is doing (why are these URLs always really long?). There is probably some function with one or more arguments which calculates the new URL. Step one: using your favorite browser, get the before and after URLs and save them to files. Edit each file, converting the argument separators ('?', '&amp;' or ';') into newlines. Now it is easy to use diff or comm to find out what Javascript did to the URL. Step 2 - find the function call which created the URL - you will need to parse and interpret its argument list. The Javascript Debugger in the Firebug extension for Firefox helps with the analysis. At this point, it is fairly trivial to write your own function which emulates the Javascript for the pages you want to process.</p>
<p>Here's another approach that answers the question, &quot;It works in Firefox, but why not Mech?&quot; Everything the web server knows about the client is present in the HTTP request. If two requests are identical, the results should be identical. So the real question is &quot;What is different between the mech request and the Firefox request?&quot;</p>
<p>The Firefox extension &quot;Tamper Data&quot; is an effective tool for examining the headers of the requests to the server. Compare that with what LWP is sending. Once the two are identical, the action of the server should be the same as well.</p>
<p>I say &quot;should&quot;, because this is an oversimplification - some values are naturally unique, e.g. a SessionID, but if a SessionID is present, that is probably sufficient, even though the value will be different between the LWP request and the Firefox request. The server could use the session to store information which is troublesome, but that's not the first place to look (and highly unlikely to be relevant when you are requesting the login page of your site).</p>
<p>Generally the problem is to be found in missing or incorrect POSTDATA arguments, Cookies, User-Agents, Accepts, etc. If you are using mech, then redirects and cookies should not be a problem, but are listed here for completeness. If you are missing headers, &quot;$mech-&gt;add_header&quot; can be used to add the headers that you need.</p> <h3>Which modules work like Mechanize and have JavaScript support?</h3>
<p>In no particular order: Gtk2::WebKit::Mechanize, WWW::Mechanize::Firefox, WWW::Mechanize::Chrome, WWW::Scripter, WWW::Selenium</p> <h2>How do I do X?</h2> <h3>Can I do [such-and-such] with WWW::Mechanize?</h3>
<p>If it's possible with LWP::UserAgent, then yes. WWW::Mechanize is a subclass of LWP::UserAgent, so all the wondrous magic of that class is inherited.</p> <h3>How do I use WWW::Mechanize through a proxy server?</h3>
<p>See the docs in LWP::UserAgent on how to use the proxy. Short version:</p>

<pre>    $mech-&gt;proxy(['http', 'ftp'], 'http://proxy.example.com:8000/');
</pre>
<p>or get the specs from the environment:</p>

<pre>    $mech-&gt;env_proxy();
    # Environment set like so:
    gopher_proxy=http://proxy.my.place/
    wais_proxy=http://proxy.my.place/
    no_proxy=&quot;localhost,my.domain&quot;
    export gopher_proxy wais_proxy no_proxy
</pre> <h3>How can I see what fields are on the forms?</h3>
<p>Use the mech-dump utility, optionally installed with Mechanize.</p>

<pre>    $ mech-dump --forms http://search.cpan.org
    Dumping forms
    GET http://search.cpan.org/search
      query=
      mode=all                        (option)  [*all|module|dist|author]
      &lt;NONAME&gt;=CPAN Search            (submit)
</pre> <h3>How do I get Mech to handle authentication?</h3>
<pre>    use MIME::Base64;
    my $agent = WWW::Mechanize-&gt;new();
    my @args = (
        Authorization =&gt; &quot;Basic &quot; .
            MIME::Base64::encode( USER . ':' . PASS )
    );
    $agent-&gt;credentials( ADDRESS, REALM, USER, PASS );
    $agent-&gt;get( URL, @args );
</pre>
<p>If you want to use the credentials for all future requests, you can also use the LWP::UserAgent default_header() method instead of the extra arguments to get()</p>

<pre>    $mech-&gt;default_header(
        Authorization =&gt; 'Basic ' . encode_base64( USER . ':' . PASSWORD ) );
</pre> <h3>How can I get WWW::Mechanize to execute this JavaScript?</h3>
<p>You can't. JavaScript is entirely client-based, and WWW::Mechanize is a client that doesn't understand JavaScript. See the top part of this FAQ.</p> <h3>How do I check a checkbox that doesn't have a value defined?</h3>
<p>Set it to the value of &quot;on&quot;.</p>

<pre>    $mech-&gt;field( my_checkbox =&gt; 'on' );
</pre> <h3>How do I handle frames?</h3>
<p>You don't deal with them as frames, per se, but as links. Extract them with</p>

<pre>    my @frame_links = $mech-&gt;find_link( tag =&gt; &quot;frame&quot; );
</pre> <h3>How do I get a list of HTTP headers and their values?</h3>
<p>All HTTP::Headers methods work on a HTTP::Response object which is returned by the get(), reload(), &quot;response()/res()&quot;, click(), submit_form(), and request() methods.</p>

<pre>    my $mech = WWW::Mechanize-&gt;new( autocheck =&gt; 1 );
    $mech-&gt;get( 'http://my.site.com' );
    my $response = $mech-&gt;response();
    for my $key ( $response-&gt;header_field_names() ) {
        print $key, &quot; : &quot;, $response-&gt;header( $key ), &quot;\n&quot;;
    }
</pre> <h3>How do I enable keep-alive?</h3>
<p>Since WWW::Mechanize is a subclass of LWP::UserAgent, you can use the same mechanism to enable keep-alive:</p>

<pre>    use LWP::ConnCache;
    ...
    $mech-&gt;conn_cache(LWP::ConnCache-&gt;new);
</pre> <h3>How can I change/specify the action parameter of an HTML form?</h3>
<p>You can access the action of the form by utilizing the HTML::Form object returned from one of the specifying form methods.</p>
<p>Using &quot;$mech-&gt;form_number($number)&quot;:</p>

<pre>    my $mech = WWW::mechanize-&gt;new;
    $mech-&gt;get('http://someurlhere.com');
    # Access the form using its Zero-Based Index by DOM order
    $mech-&gt;form_number(0)-&gt;action('http://newAction'); #ABS URL
</pre>
<p>Using &quot;$mech-&gt;form_name($number)&quot;:</p>

<pre>    my $mech = WWW::mechanize-&gt;new;
    $mech-&gt;get('http://someurlhere.com');
    #Access the form using its Zero-Based Index by DOM order
    $mech-&gt;form_name('trgForm')-&gt;action('http://newAction'); #ABS URL
</pre> <h3>How do I save an image? How do I save a large tarball?</h3>
<p>An image is just content. You get the image and save it.</p>

<pre>    $mech-&gt;get( 'photo.jpg' );
    $mech-&gt;save_content( '/path/to/my/directory/photo.jpg' );
</pre>
<p>You can also save any content directly to disk using the &quot;:content_file&quot; flag to get(), which is part of LWP::UserAgent.</p>

<pre>    $mech-&gt;get( 'http://www.cpan.org/src/stable.tar.gz',
                ':content_file' =&gt; 'stable.tar.gz' );
</pre> <h3>How do I pick a specific value from a &quot;&lt;select&gt;&quot; list?</h3>
<p>Find the &quot;HTML::Form::ListInput&quot; in the page.</p>

<pre>    my ($listbox) = $mech-&gt;find_all_inputs( name =&gt; 'listbox' );
</pre>
<p>Then create a hash for the lookup:</p>

<pre>    my %name_lookup;
    @name_lookup{ $listbox-&gt;value_names } = $listbox-&gt;possible_values;
    my $value = $name_lookup{ 'Name I want' };
</pre>
<p>If you have duplicate names, this method won't work, and you'll have to loop over &quot;$listbox-&gt;value_names&quot; and &quot;$listbox-&gt;possible_values&quot; in parallel until you find a matching name.</p> <h3>How do I get Mech to not follow redirects?</h3>
<p>You use functionality in LWP::UserAgent, not Mech itself.</p>

<pre>    $mech-&gt;requests_redirectable( [] );
</pre>
<p>Or you can set &quot;max_redirect&quot;:</p>

<pre>    $mech-&gt;max_redirect( 0 );
</pre>
<p>Both these options can also be set in the constructor. Mech doesn't understand them, so will pass them through to the LWP::UserAgent constructor.</p> <h2>Why doesn't this work: Debugging your Mechanize program</h2> <h3>My Mech program doesn't work, but it works in the browser.</h3>
<p>Mechanize acts like a browser, but apparently something you're doing is not matching the browser's behavior. Maybe it's expecting a certain web client, or maybe you've not handling a field properly. For some reason, your Mech problem isn't doing exactly what the browser is doing, and when you find that, you'll have the answer.</p> <h3>My Mech program gets these 500 errors.</h3>
<p>A 500 error from the web server says that the program on the server side died. Probably the web server program was expecting certain inputs that you didn't supply, and instead of handling it nicely, the program died.</p>
<p>Whatever the cause of the 500 error, if it works in the browser, but not in your Mech program, you're not acting like the browser. See the previous question.</p> <h3>Why doesn't my program handle this form correctly?</h3>
<p>Run <i>mech-dump</i> on your page and see what it says.</p>
<p><i>mech-dump</i> is a marvelous diagnostic tool for figuring out what forms and fields are on the page. <br/> Say you're scraping CNN.com, you'd get this:</p>

<pre>    $ mech-dump http://www.cnn.com/
    GET http://search.cnn.com/cnn/search
      source=cnn                     (hidden readonly)
      invocationType=search/top      (hidden readonly)
      sites=web                      (radio)    [*web/The Web ??|cnn/CNN.com ??]
      query=                         (text)
      &lt;NONAME&gt;=Search                (submit)
    POST http://cgi.money.cnn.com/servlets/quote_redirect
      query=                         (text)
      &lt;NONAME&gt;=GET                   (submit)
    POST http://polls.cnn.com/poll
      poll_id=2112                   (hidden readonly)
      question_1=&lt;UNDEF&gt;             (radio)    [1/Simplistic option|2/VIEW RESULTS]
      &lt;NONAME&gt;=VOTE                  (submit)
    GET http://search.cnn.com/cnn/search
      source=cnn                     (hidden readonly)
      invocationType=search/bottom   (hidden readonly)
      sites=web                      (radio)    [*web/??CNN.com|cnn/??]
      query=                         (text)
      &lt;NONAME&gt;=Search                (submit)
</pre>
<p>Four forms, including the first one duplicated at the end. All the fields, all their defaults, lovingly generated by HTML::Form's &quot;dump&quot; method.</p>
<p>If you want to run <i>mech-dump</i> on something that doesn't lend itself to a quick URL fetch, then use the save_content() method to write the HTML to a file, and run <i>mech-dump</i> on the file.</p> <h3>Why don't https:// URLs work?</h3>
<p>You need either IO::Socket::SSL or Crypt::SSLeay installed.</p> <h3>Why don't file:// URLs to files with a question mark in the name work?</h3>
<p>If you have a local file named &quot;how-are-you?&quot;, the URL for that file is &quot;file:how-are-you%3f&quot;. That's because URI::file is required to be url-encoded, just like any URL pointing to somewhere on the internet has to be if it contains reserved characters such as &quot;?&quot;, &quot;/&quot; or &quot;@&quot;. This is specified in RFC 3986. See URI::Escape for a full list of reserved characters.</p> <h3>Why do I get &quot;Input 'fieldname' is readonly&quot;?</h3>
<p>You're trying to change the value of a hidden field and you have warnings on.</p>
<p>First, make sure that you actually mean to change the field that you're changing, and that you don't have a typo. Usually, hidden variables are set by the site you're working on for a reason. If you change the value, you might be breaking some functionality by faking it out.</p>
<p>If you really do want to change a hidden value, make the changes in a scope that has warnings turned off:</p>

<pre>    {
    local $^W = 0;
    $agent-&gt;field( name =&gt; $value );
    }
</pre> <h3>I tried to [such-and-such] and I got this weird error.</h3>
<p>Are you checking your errors?</p>
<p>Are you sure?</p>
<p>Are you checking that your action succeeded after every action?</p>
<p>Are you sure?</p>
<p>For example, if you try this:</p>

<pre>    $mech-&gt;get( &quot;http://my.site.com&quot; );
    $mech-&gt;follow_link( &quot;foo&quot; );
</pre>
<p>and the &quot;get&quot; call fails for some reason, then the Mech internals will be unusable for the &quot;follow_link&quot; and you'll get a weird error. You <b>must</b>, after every action that GETs or POSTs a page, check that Mech succeeded, or all bets are off.</p>

<pre>    $mech-&gt;get( &quot;http://my.site.com&quot; );
    die &quot;Can't even get the home page: &quot;, $mech-&gt;response-&gt;status_line
        unless $mech-&gt;success;
    $mech-&gt;follow_link( &quot;foo&quot; );
    die &quot;Foo link failed: &quot;, $mech-&gt;response-&gt;status_line
        unless $mech-&gt;success;
</pre> <h3>How do I figure out why &quot;$mech-&gt;get($url)&quot; doesn't work?</h3>
<p>There are many reasons why a get() can fail. The server can take you to someplace you didn't expect. It can generate redirects which are not properly handled. You can get time-outs. Servers are down more often than you think! etc, etc, etc. A couple of places to start:</p>
<dl> 
<dt>1 Check &quot;$mech-&gt;status()&quot; after each call</dt> 
 
<dt>2 Check the URL with &quot;$mech-&gt;uri()&quot; to see where you ended up</dt> 
 
<dt>3 Try debugging with &quot;LWP::ConsoleLogger&quot;.</dt> 

</dl>
<p>If things are really strange, turn on debugging with &quot;use LWP::ConsoleLogger::Everywhere;&quot; Just put this in the main program. This causes LWP to print out a trace of the HTTP traffic between client and server and can be used to figure out what is happening at the protocol level.</p>
<p>It is also useful to set many traps to verify that processing is proceeding as expected. A Mech program should always have an &quot;I didn't expect to get here&quot; or &quot;I don't recognize the page that I am processing&quot; case and bail out.</p>
<p>Since errors can be transient, by the time you notice that the error has occurred, it might not be possible to reproduce it manually. So for automated processing it is useful to email yourself the following information:</p>
<ul> <li>where processing is taking place</li> <li>An Error Message</li> <li>$mech-&gt;uri</li> <li>$mech-&gt;content</li>
</ul>
<p>You can also save the content of the page with &quot;$mech-&gt;save_content( 'filename.html' );&quot;</p> <h3>I submitted a form, but the server ignored everything! I got an empty form back!</h3>
<p>The post is handled by application software. It is common for PHP programmers to use the same file both to display a form and to process the arguments returned. So the first task of the application programmer is to decide whether there are arguments to processes. The program can check whether a particular parameter has been set, whether a hidden parameter has been set, or whether the submit button has been clicked. (There are probably other ways that I haven't thought of).</p>
<p>In any case, if your form is not setting the parameter (e.g. the submit button) which the web application is keying on (and as an outsider there is no way to know what it is keying on), it will not notice that the form has been submitted. Try using &quot;$mech-&gt;click()&quot; instead of &quot;$mech-&gt;submit()&quot; or vice-versa.</p> <h3>I've logged in to the server, but I get 500 errors when I try to get to protected content.</h3>
<p>Some web sites use distributed databases for their processing. It can take a few seconds for the login/session information to percolate through to all the servers. For human users with their slow reaction times, this is not a problem, but a Perl script can outrun the server. So try adding a sleep(5) between logging in and actually doing anything (the optimal delay must be determined experimentally).</p> <h3>Mech is a big memory pig! I'm running out of RAM!</h3>
<p>Mech keeps a history of every page, and the state it was in. It actually keeps a clone of the full Mech object at every step along the way.</p>
<p>You can limit this stack size with the &quot;stack_depth&quot; param in the new() constructor. If you set stack_size to 0, Mech will not keep any history.</p> <h3>How do I find all the links in a sub-section of a page?</h3>
<p>If you want to find all the links between two specific parts of content in page, you need to modify the content to remove everything else. This is a bit unorthodox, but it works.</p>

<pre>    my $html = $mech-&gt;content;
    $html =~ s/.*(\n[^n]+foo.*bar[^\n]+).*/$1/ms;
    $mech-&gt;update_html( $html );
    $mech-&gt;dump_links;
</pre> <h2>AUTHOR</h2>
<p>Andy Lester &lt;andy at petdance.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Andy Lester.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
