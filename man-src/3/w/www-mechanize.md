---
title: "WWW::Mechanize(3)"
name: "www-mechanize"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize/"
description: "WWW::Mechanize – Handy web browsing in a Perl object"
---

<p>WWW::Mechanize – Handy web browsing in a Perl object</p> <h2>VERSION</h2>
<p>version 2.22</p> <h2>SYNOPSIS</h2>
<p>WWW::Mechanize supports performing a sequence of page fetches including following links and submitting forms. Each fetched page is parsed and its links and forms are extracted. A link or a form can be selected, form fields can be filled and the next page can be fetched. Mech also stores a history of the URLs you've visited, which can be queried and revisited.</p><pre><code>    use WWW::Mechanize ();
    my $mech = WWW::Mechanize-&gt;new();
    $mech-&gt;get( $url );
    $mech-&gt;follow_link( n =&gt; 3 );
    $mech-&gt;follow_link( text_regex =&gt; qr/download this/i );
    $mech-&gt;follow_link( url =&gt; 'http://host.com/index.html' );
    $mech-&gt;submit_form(
        form_number =&gt; 3,
        fields      =&gt; {
            username    =&gt; 'mungo',
            password    =&gt; 'lost-and-alone',
        }
    );
    $mech-&gt;submit_form(
        form_name =&gt; 'search',
        fields    =&gt; { query  =&gt; 'pot of gold', },
        button    =&gt; 'Search Now'
    );
    # Enable strict form processing to catch typos and non-existent form fields.
    my $strict_mech = WWW::Mechanize-&gt;new( strict_forms =&gt; 1);
    $strict_mech-&gt;get( $url );
    # This method call will die, saving you lots of time looking for the bug.
    $strict_mech-&gt;submit_form(
        form_number =&gt; 3,
        fields      =&gt; {
            usernaem     =&gt; 'mungo',           # typo in field name
            password     =&gt; 'lost-and-alone',
            extra_field  =&gt; 123,               # field does not exist
        }
    );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;WWW::Mechanize&quot;, or Mech for short, is a Perl module for stateful programmatic web browsing, used for automating interaction with websites.</p>
<p>Features include:</p>
<ul> <li>All HTTP methods</li> <li>High-level hyperlink and HTML form support, without having to parse HTML yourself</li> <li>SSL support</li> <li>Automatic cookies</li> <li>Custom HTTP headers</li> <li>Automatic handling of redirections</li> <li>Proxies</li> <li>HTTP authentication</li>
</ul>
<p>Mech is well suited for use in testing web applications. If you use one of the Test::*, like Test::HTML::Lint modules, you can check the fetched content and use that as input to a test call.</p>

<pre>    use Test::More;
    like( $mech-&gt;content(), qr/$expected/, &quot;Got expected content&quot; );
</pre>
<p>Each page fetch stores its URL in a history stack which you can traverse.</p>

<pre>    $mech-&gt;back();
</pre>
<p>If you want finer control over your page fetching, you can use these methods. follow_link() and submit_form() are just high level wrappers around them.</p>

<pre>    $mech-&gt;find_link( n =&gt; $number );
    $mech-&gt;form_number( $number );
    $mech-&gt;form_name( $name );
    $mech-&gt;field( $name, $value );
    $mech-&gt;set_fields( %field_values );
    $mech-&gt;set_visible( @criteria );
    $mech-&gt;click( $button );
</pre>
<p>WWW::Mechanize is a proper subclass of LWP::UserAgent and you can also use any of LWP::UserAgent's methods.</p>

<pre>    $mech-&gt;add_header($name =&gt; $value);
</pre>
<p>Please note that Mech does NOT support JavaScript, you need additional software for that. Please check &quot;JavaScript&quot; in WWW::Mechanize::FAQ for more.</p> <h2>IMPORTANT LINKS</h2>
<ul> <li>&lt;https://github.com/libwww-perl/WWW-Mechanize/issues&gt; <p>The queue for bugs &amp; enhancements in WWW::Mechanize. Please note that the queue at &lt;http://rt.cpan.org&gt; is no longer maintained.</p> </li> <li>&lt;https://metacpan.org/pod/WWW::Mechanize&gt; <p>The CPAN documentation page for Mechanize.</p> </li> <li>&lt;https://metacpan.org/pod/distribution/WWW-Mechanize/lib/WWW/Mechanize/FAQ.pod&gt; <p>Frequently asked questions. Make sure you read here FIRST.</p> </li>
</ul> <h2>INSTALLATION</h2> <h3>Packaged for Different Operating Systems</h3>
<p>WWW-Mechanize is readily packaged for several Linux distributions. The operating system packages are maintained and updated when WWW-Mechanize is released. Please check for your own OS at the bottom of this page.</p> <h3>Manual Installation</h3>
<pre>    cpan install WWW::Mechanize
    # or
    cpanm WWW::Mechanize
</pre> <h2>CONSTRUCTOR AND STARTUP</h2> <h3><b>new()</b></h3>
<p>Creates and returns a new WWW::Mechanize object, hereafter referred to as the &quot;agent&quot;.</p>

<pre>    my $mech = WWW::Mechanize-&gt;new()
</pre>
<p>The constructor for WWW::Mechanize overrides two of the params to the LWP::UserAgent constructor:</p>

<pre>    agent =&gt; 'WWW-Mechanize/#.##'
    cookie_jar =&gt; {}    # an empty, memory-only HTTP::Cookies object
</pre>
<p>You can override these overrides by passing params to the constructor, as in:</p>

<pre>    my $mech = WWW::Mechanize-&gt;new( agent =&gt; 'wonderbot 1.01' );
</pre>
<p>If you want none of the overhead of a cookie jar, or don't want your bot accepting cookies, you have to explicitly disallow it, like so:</p>

<pre>    my $mech = WWW::Mechanize-&gt;new( cookie_jar =&gt; undef );
</pre>
<p>Here are the params that WWW::Mechanize recognizes. These do not include params that LWP::UserAgent recognizes.</p>
<ul> <li>&quot;autocheck =&gt; [0|1]&quot; <p>Checks each request made to see if it was successful. This saves you the trouble of manually checking yourself. Any errors found are errors, not warnings.</p> <p>The default value is ON, unless it's being subclassed, in which case it is OFF. This means that standalone WWW::Mechanize instances have autocheck turned on, which is protective for the vast majority of Mech users who don't bother checking the return value of get() and post() and can't figure why their code fails. However, if WWW::Mechanize is subclassed, such as for Test::WWW::Mechanize or Test::WWW::Mechanize::Catalyst, this may not be an appropriate default, so it's off.</p> </li> <li>&quot;noproxy =&gt; [0|1]&quot; <p>Turn off the automatic call to the LWP::UserAgent &quot;env_proxy&quot; function.</p> <p>This needs to be explicitly turned off if you're using Crypt::SSLeay to access a https site via a proxy server. Note: you still need to set your HTTPS_PROXY environment variable as appropriate.</p> </li> <li>&quot;onwarn =&gt; \&amp;func&quot; <p>Reference to a &quot;warn&quot;-compatible function, such as &quot;Carp::carp&quot;, that is called when a warning needs to be shown.</p> <p>If this is set to &quot;undef&quot;, no warnings will ever be shown. However, it's probably better to use the &quot;quiet&quot; method to control that behavior.</p> <p>If this value is not passed, Mech uses &quot;Carp::carp&quot; if Carp is installed, or &quot;CORE::warn&quot; if not.</p> </li> <li>&quot;onerror =&gt; \&amp;func&quot; <p>Reference to a &quot;die&quot;-compatible function, such as &quot;Carp::croak&quot;, that is called when there's a fatal error.</p> <p>If this is set to &quot;undef&quot;, no errors will ever be shown.</p> <p>If this value is not passed, Mech uses &quot;Carp::croak&quot; if Carp is installed, or &quot;CORE::die&quot; if not.</p> </li> <li>&quot;quiet =&gt; [0|1]&quot; <p>Don't complain on warnings. Setting &quot;quiet =&gt; 1&quot; is the same as calling &quot;$mech-&gt;quiet(1)&quot;. Default is off.</p> </li> <li>&quot;stack_depth =&gt; $value&quot; <p>Sets the depth of the page stack that keeps track of all the downloaded pages. Default is effectively infinite stack size. If the stack is eating up your memory, then set this to a smaller number, say 5 or 10. Setting this to zero means Mech will keep no history.</p> </li>
</ul>
<p>In addition, WWW::Mechanize also allows you to globally enable strict and verbose mode for form handling, which is done with HTML::Form.</p>
<ul> <li>&quot;strict_forms =&gt; [0|1]&quot; <p>Globally sets the HTML::Form strict flag which causes form submission to croak if any of the passed fields don't exist in the form, and/or a value doesn't exist in a select element. This can still be disabled in individual calls to submit_form().</p> <p>Default is off.</p> </li> <li>&quot;verbose_forms =&gt; [0|1]&quot; <p>Globally sets the HTML::Form verbose flag which causes form submission to warn about any bad HTML form constructs found. This cannot be disabled later.</p> <p>Default is off.</p> </li> <li>&quot;marked_sections =&gt; [0|1]&quot; <p>Globally sets the HTML::Parser marked sections flag which causes HTML &quot;CDATA[[&quot; sections to be honoured. This cannot be disabled later.</p> <p>Default is on.</p> </li>
</ul>
<p>To support forms, WWW::Mechanize's constructor pushes POST on to the agent's &quot;requests_redirectable&quot; list (see also LWP::UserAgent.)</p> <h3>$mech-&gt;agent_alias( $alias )</h3>
<p>Sets the user agent string to the expanded version from a table of actual user strings. $alias can be one of the following:</p>
<ul> <li>Windows IE 6</li> <li>Windows Mozilla</li> <li>Mac Safari</li> <li>Mac Mozilla</li> <li>Linux Mozilla</li> <li>Linux Konqueror</li>
</ul>
<p>then it will be replaced with a more interesting one. For instance,</p>

<pre>    $mech-&gt;agent_alias( 'Windows IE 6' );
</pre>
<p>sets your User-Agent to</p>

<pre>    Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1)
</pre>
<p>The list of valid aliases can be returned from known_agent_aliases(). The current list is:</p>
<ul> <li>Windows IE 6</li> <li>Windows Mozilla</li> <li>Mac Safari</li> <li>Mac Mozilla</li> <li>Linux Mozilla</li> <li>Linux Konqueror</li>
</ul> <h3>$mech-&gt;<b>known_agent_aliases()</b></h3>
<p>Returns a list of all the agent aliases that Mech knows about. This can also be called as a package or class method.</p>

<pre>    @aliases = WWW::Mechanize::known_agent_aliases();
    @aliases = WWW::Mechanize-&gt;known_agent_aliases();
    @aliases = $mech-&gt;known_agent_aliases();
</pre> <h2>PAGE-FETCHING METHODS</h2> <h3>$mech-&gt;get( $uri )</h3>
<p>Given a URL/URI, fetches it. Returns an HTTP::Response object. $uri can be a well-formed URL string, a URI object, or a WWW::Mechanize::Link object.</p>
<p>The results are stored internally in the agent object, but you don't know that. Just use the accessors listed below. Poking at the internals is deprecated and subject to change in the future.</p>
<p>get() is a well-behaved overloaded version of the method in LWP::UserAgent. This lets you do things like</p>

<pre>    $mech-&gt;get( $uri, ':content_file' =&gt; $filename );
</pre>
<p>and you can rest assured that the params will get filtered down appropriately. See &quot;get&quot; in LWP::UserAgent for more details.</p>
<p><b>NOTE:</b> The file in &quot;:content_file&quot; will contain the raw content of the response. If the response content is encoded (e.g. gzip encoded), the file will be encoded as well. Use $mech-&gt;save_content if you need the decoded content.</p>
<p><b>NOTE:</b> Because &quot;:content_file&quot; causes the page contents to be stored in a file instead of the response object, some Mech functions that expect it to be there won't work as expected. Use with caution.</p>
<p>Here is a non-complete list of methods that do not work as expected with &quot;:content_file&quot;: forms() ,  current_form() , links() ,  title() , content(...) ,  text() , all content-handling methods, all link methods, all image methods, all form methods, all field methods,  save_content(...) , dump_links(...) ,  dump_images(...) ,  dump_forms(...) , dump_text(...) </p> <h3>$mech-&gt;post( $uri, content =&gt; $content )</h3>
<p>POSTs $content to $uri. Returns an HTTP::Response object. $uri can be a well-formed URI string, a URI object, or a WWW::Mechanize::Link object.</p> <h3>$mech-&gt;put( $uri, content =&gt; $content )</h3>
<p>PUTs $content to $uri. Returns an HTTP::Response object. $uri can be a well-formed URI string, a URI object, or a WWW::Mechanize::Link object.</p>

<pre>    my $res = $mech-&gt;put( $uri );
    my $res = $mech-&gt;put( $uri , $field_name =&gt; $value, ... );
</pre> <h3>$mech-&gt;head ($uri )</h3>
<p>Performs a HEAD request to $uri. Returns an HTTP::Response object. $uri can be a well-formed URI string, a URI object, or a WWW::Mechanize::Link object.</p> <h3>$mech-&gt;delete ($uri )</h3>
<p>Performs a DELETE request to $uri. Returns an HTTP::Response object. $uri can be a well-formed URI string, a URI object, or a WWW::Mechanize::Link object.</p> <h3>$mech-&gt;<b>reload()</b></h3>
<p>Acts like the reload button in a browser: repeats the current request. The history (as per the <b>back()</b> method) is not altered.</p>
<p>Returns the HTTP::Response object from the reload, or &quot;undef&quot; if there's no current request.</p> <h3>$mech-&gt;<b>back()</b></h3>
<p>The equivalent of hitting the &quot;back&quot; button in a browser. Returns to the previous page. Won't go back past the first page. (Really, what would it do if it could?)</p>
<p>Returns true if it could go back, or false if not.</p> <h3>$mech-&gt;<b>clear_history()</b></h3>
<p>This deletes all the history entries and returns true.</p> <h3>$mech-&gt;<b>history_count()</b></h3>
<p>This returns the number of items in the browser history. This number <i>does</i> include the most recently made request.</p> <h3>$mech-&gt;history($n)</h3>
<p>This returns the <i>n</i>th item in history. The 0th item is the most recent request and response, which would be acted on by methods like find_link(). The 1st item is the state you'd return to if you called back().</p>
<p>The maximum useful value for $n is &quot;$mech-&gt;history_count - 1&quot;. Requests beyond that bound will return &quot;undef&quot;.</p>
<p>History items are returned as hash references, in the form:</p>

<pre>  { req =&gt; $http_request, res =&gt; $http_response }
</pre> <h2>STATUS METHODS</h2> <h3>$mech-&gt;<b>success()</b></h3>
<p>Returns a boolean telling whether the last request was successful. If there hasn't been an operation yet, returns false.</p>
<p>This is a convenience function that wraps &quot;$mech-&gt;res-&gt;is_success&quot;.</p> <h3>$mech-&gt;<b>uri()</b></h3>
<p>Returns the current URI as a URI object. This object stringifies to the URI itself.</p> <h3>$mech-&gt;<b>response()</b> / $mech-&gt;<b>res()</b></h3>
<p>Return the current response as an HTTP::Response object.</p>
<p>Synonym for &quot;$mech-&gt;response()&quot;.</p> <h3>$mech-&gt;<b>status()</b></h3>
<p>Returns the HTTP status code of the response. This is a 3-digit number like 200 for OK, 404 for not found, and so on.</p> <h3>$mech-&gt;<b>ct()</b> / $mech-&gt;<b>content_type()</b></h3>
<p>Returns the content type of the response.</p> <h3>$mech-&gt;<b>base()</b></h3>
<p>Returns the base URI for the current response</p> <h3>$mech-&gt;<b>forms()</b></h3>
<p>When called in a list context, returns a list of the forms found in the last fetched page. In a scalar context, returns a reference to an array with those forms. The forms returned are all HTML::Form objects.</p> <h3>$mech-&gt;<b>current_form()</b></h3>
<p>Returns the current form as an HTML::Form object.</p> <h3>$mech-&gt;<b>links()</b></h3>
<p>When called in a list context, returns a list of the links found in the last fetched page. In a scalar context it returns a reference to an array with those links. Each link is a WWW::Mechanize::Link object.</p> <h3>$mech-&gt;<b>is_html()</b></h3>
<p>Returns true/false on whether our content is HTML, according to the HTTP headers.</p> <h3>$mech-&gt;<b>title()</b></h3>
<p>Returns the contents of the &quot;&lt;TITLE&gt;&quot; tag, as parsed by HTML::HeadParser. Returns &quot;undef&quot; if the content is not HTML.</p> <h3>$mech-&gt;<b>redirects()</b></h3>
<p>Convenience method to get the redirects from the most recent HTTP::Response.</p>
<p>Note that you can also use is_redirect to see if the most recent response was a redirect like this.</p>

<pre>    $mech-&gt;get($url);
    do_stuff() if $mech-&gt;res-&gt;is_redirect;
</pre> <h2>CONTENT-HANDLING METHODS</h2> <h3>$mech-&gt;content(...)</h3>
<p>Returns the content that the mech uses internally for the last page fetched. Ordinarily this is the same as &quot;$mech-&gt;response()-&gt;decoded_content()&quot;, but this may differ for HTML documents if &quot;update_html&quot; is overloaded (in which case the value passed to the base-class implementation of same will be returned), and/or extra named arguments are passed to content():</p>
<dl> 
<dt><i>$mech</i><i>-&gt;content( format =&gt; 'text' )</i></dt> 
<dd>Returns a text-only version of the page, with all HTML markup stripped. This feature requires HTML::TreeBuilder version 5 or higher to be installed, or a fatal error will be thrown. This works only if the contents are HTML.</dd> 
<dt><i>$mech</i><i>-&gt;content( base_href =&gt; [$base_href|undef] )</i></dt> 
<dd>Returns the HTML document, modified to contain a &quot;&lt;base href=&quot;$base_href&quot;&gt;&quot; mark-up in the header. $base_href is &quot;$mech-&gt;base()&quot; if not specified. This is handy to pass the HTML to e.g. HTML::Display. This works only if the contents are HTML.</dd> 
<dt><i>$mech</i><i>-&gt;content( raw =&gt; 1 )</i></dt> 
<dd>Returns &quot;$self-&gt;response()-&gt;content()&quot;, i.e. the raw contents from the response.</dd> 
<dt><i>$mech</i><i>-&gt;content( decoded_by_headers =&gt; 1 )</i></dt> 
<dd>Returns the content after applying all &quot;Content-Encoding&quot; headers but with not additional mangling.</dd> 
<dt><i>$mech</i><i>-&gt;content( charset =&gt; </i><i>$charset</i><i> )</i></dt> 
<dd>Returns &quot;$self-&gt;response()-&gt;decoded_content(charset =&gt; $charset)&quot; (see HTTP::Response for details).</dd>
</dl>
<p>To preserve backwards compatibility, additional parameters will be ignored unless none of &quot;raw | decoded_by_headers | charset&quot; is specified and the text is HTML, in which case an error will be triggered.</p>
<p>A fresh instance of WWW::Mechanize will return &quot;undef&quot; when &quot;$mech-&gt;content()&quot; is called, because no content is present before a request has been made.</p> <h3>$mech-&gt;<b>text()</b></h3>
<p>Returns the text of the current HTML content. If the content isn't HTML, $mech will die.</p>
<p>The text is extracted by parsing the content, and then the extracted text is cached, so don't worry about performance of calling this repeatedly.</p> <h2>LINK METHODS</h2> <h3>$mech-&gt;<b>links()</b></h3>
<p>Lists all the links on the current page. Each link is a WWW::Mechanize::Link object. In list context, returns a list of all links. In scalar context, returns an array reference of all links.</p> <h3>$mech-&gt;follow_link(...)</h3>
<p>Follows a specified link on the page. You specify the match to be found using the same params that find_link() uses.</p>
<p>Here some examples:</p>
<ul> <li>3rd link called &quot;download&quot;  <pre>    $mech-&gt;follow_link( text =&gt; 'download', n =&gt; 3 );
    </pre> </li> <li>first link where the URL has &quot;download&quot; in it, regardless of case:  <pre>    $mech-&gt;follow_link( url_regex =&gt; qr/download/i );
    </pre> <p>or</p>  <pre>    $mech-&gt;follow_link( url_regex =&gt; qr/(?i:download)/ );
    </pre> </li> <li>3rd link on the page  <pre>    $mech-&gt;follow_link( n =&gt; 3 );
    </pre> </li> <li>the link with the url  <pre>    $mech-&gt;follow_link( url =&gt; '/other/page' );
    </pre> <p>or</p>  <pre>    $mech-&gt;follow_link( url =&gt; 'http://example.com/page' );
    </pre> </li>
</ul>
<p>Returns the result of the &quot;GET&quot; method (an HTTP::Response object) if a link was found.</p>
<p>If the page has no links, or the specified link couldn't be found, returns &quot;undef&quot;. If &quot;autocheck&quot; is enabled an exception will be thrown instead.</p> <h3>$mech-&gt;find_link( ... )</h3>
<p>Finds a link in the currently fetched page. It returns a WWW::Mechanize::Link object which describes the link. (You'll probably be most interested in the url() property.) If it fails to find a link it returns &quot;undef&quot;.</p>
<p>You can take the URL part and pass it to the get() method. If that's your plan, you might as well use the follow_link() method directly, since it does the get() for you automatically.</p>
<p>Note that &quot;&lt;FRAME SRC=&quot;...&quot;&gt;&quot; tags are parsed out of the HTML and treated as links so this method works with them.</p>
<p>You can select which link to find by passing in one or more of these key/value pairs:</p>
<ul> <li>&quot;text =&gt; 'string',&quot; and &quot;text_regex =&gt; qr/regex/,&quot; <p>&quot;text&quot; matches the text of the link against <i>string</i>, which must be an exact match. To select a link with text that is exactly &quot;download&quot;, use</p>  <pre>    $mech-&gt;find_link( text =&gt; 'download' );
    </pre> <p>&quot;text_regex&quot; matches the text of the link against <i>regex</i>. To select a link with text that has &quot;download&quot; anywhere in it, regardless of case, use</p>  <pre>    $mech-&gt;find_link( text_regex =&gt; qr/download/i );
    </pre> <p>Note that the text extracted from the page's links are trimmed. For example, &quot;&lt;a&gt; foo &lt;/a&gt;&quot; is stored as 'foo', and searching for leading or trailing spaces will fail.</p> </li> <li>&quot;url =&gt; 'string',&quot; and &quot;url_regex =&gt; qr/regex/,&quot; <p>Matches the URL of the link against <i>string</i> or <i>regex</i>, as appropriate. The URL may be a relative URL, like <i>foo/bar.html</i>, depending on how it's coded on the page.</p> </li> <li>&quot;url_abs =&gt; string&quot; and &quot;url_abs_regex =&gt; regex&quot; <p>Matches the absolute URL of the link against <i>string</i> or <i>regex</i>, as appropriate. The URL will be an absolute URL, even if it's relative in the page.</p> </li> <li>&quot;name =&gt; string&quot; and &quot;name_regex =&gt; regex&quot; <p>Matches the name of the link against <i>string</i> or <i>regex</i>, as appropriate.</p> </li> <li>&quot;rel =&gt; string&quot; and &quot;rel_regex =&gt; regex&quot; <p>Matches the rel of the link against <i>string</i> or <i>regex</i>, as appropriate. This can be used to find stylesheets, favicons, or links the author of the page does not want bots to follow.</p> </li> <li>&quot;id =&gt; string&quot; and &quot;id_regex =&gt; regex&quot; <p>Matches the attribute 'id' of the link against <i>string</i> or <i>regex</i>, as appropriate.</p> </li> <li>&quot;class =&gt; string&quot; and &quot;class_regex =&gt; regex&quot; <p>Matches the attribute 'class' of the link against <i>string</i> or <i>regex</i>, as appropriate.</p> </li> <li>&quot;tag =&gt; string&quot; and &quot;tag_regex =&gt; regex&quot; <p>Matches the tag that the link came from against <i>string</i> or <i>regex</i>, as appropriate. The &quot;tag_regex&quot; is probably most useful to check for more than one tag, as in:</p>  <pre>    $mech-&gt;find_link( tag_regex =&gt; qr/^(a|frame)$/ );
    </pre> <p>The tags and attributes looked at are defined below.</p> </li>
</ul>
<p>If &quot;n&quot; is not specified, it defaults to 1. Therefore, if you don't specify any params, this method defaults to finding the first link on the page.</p>
<p>Note that you can specify multiple text or URL parameters, which will be ANDed together. For example, to find the first link with text of &quot;News&quot; and with &quot;cnn.com&quot; in the URL, use:</p>

<pre>    $mech-&gt;find_link( text =&gt; 'News', url_regex =&gt; qr/cnn\.com/ );
</pre>
<p>The return value is a reference to an array containing a WWW::Mechanize::Link object for every link in &quot;$self-&gt;content&quot;.</p>
<p>The links come from the following:</p>
<dl> 
<dt>&quot;&lt;a href=...&gt;&quot;</dt> 
 
<dt>&quot;&lt;area href=...&gt;&quot;</dt> 
 
<dt>&quot;&lt;frame src=...&gt;&quot;</dt> 
 
<dt>&quot;&lt;iframe src=...&gt;&quot;</dt> 
 
<dt>&quot;&lt;link href=...&gt;&quot;</dt> 
 
<dt>&quot;&lt;meta content=...&gt;&quot;</dt> 

</dl> <h3>$mech-&gt;find_all_links( ... )</h3>
<p>Returns all the links on the current page that match the criteria. The method for specifying link criteria is the same as in find_link(). Each of the links returned is a WWW::Mechanize::Link object.</p>
<p>In list context, find_all_links() returns a list of the links. Otherwise, it returns a reference to the list of links.</p>
<p>find_all_links() with no parameters returns all links in the page.</p> <h3>$mech-&gt;find_all_inputs( ... criteria ... )</h3>
<p>find_all_inputs() returns an array of all the input controls in the current form whose properties match all of the regexes passed in. The controls returned are all descended from HTML::Form::Input. See &quot;INPUTS&quot; in HTML::Form for details.</p>
<p>If no criteria are passed, all inputs will be returned.</p>
<p>If there is no current page, there is no form on the current page, or there are no submit controls in the current form then the return will be an empty array.</p>
<p>You may use a regex or a literal string:</p>

<pre>    # get all textarea controls whose names begin with &quot;customer&quot;
    my @customer_text_inputs = $mech-&gt;find_all_inputs(
        type       =&gt; 'textarea',
        name_regex =&gt; qr/^customer/,
    );
    # get all text or textarea controls called &quot;customer&quot;
    my @customer_text_inputs = $mech-&gt;find_all_inputs(
        type_regex =&gt; qr/^(text|textarea)$/,
        name       =&gt; 'customer',
    );
</pre> <h3>$mech-&gt;find_all_submits( ... criteria ... )</h3>
<p>find_all_submits() does the same thing as find_all_inputs() except that it only returns controls that are submit controls, ignoring other types of input controls like text and checkboxes.</p> <h2>IMAGE METHODS</h2> <h3>$mech-&gt;images</h3>
<p>Lists all the images on the current page. Each image is a WWW::Mechanize::Image object. In list context, returns a list of all images. In scalar context, returns an array reference of all images.</p> <h3>$mech-&gt;<b>find_image()</b></h3>
<p>Finds an image in the current page. It returns a WWW::Mechanize::Image object which describes the image. If it fails to find an image it returns &quot;undef&quot;.</p>
<p>You can select which image to find by passing in one or more of these key/value pairs:</p>
<ul> <li>&quot;alt =&gt; 'string'&quot; and &quot;alt_regex =&gt; qr/regex/&quot; <p>&quot;alt&quot; matches the ALT attribute of the image against <i>string</i>, which must be an exact match. To select a image with an ALT tag that is exactly &quot;download&quot;, use</p>  <pre>    $mech-&gt;find_image( alt =&gt; 'download' );
    </pre> <p>&quot;alt_regex&quot; matches the ALT attribute of the image against a regular expression. To select an image with an ALT attribute that has &quot;download&quot; anywhere in it, regardless of case, use</p>  <pre>    $mech-&gt;find_image( alt_regex =&gt; qr/download/i );
    </pre> </li> <li>&quot;url =&gt; 'string'&quot; and &quot;url_regex =&gt; qr/regex/&quot; <p>Matches the URL of the image against <i>string</i> or <i>regex</i>, as appropriate. The URL may be a relative URL, like <i>foo/bar.html</i>, depending on how it's coded on the page.</p> </li> <li>&quot;url_abs =&gt; string&quot; and &quot;url_abs_regex =&gt; regex&quot; <p>Matches the absolute URL of the image against <i>string</i> or <i>regex</i>, as appropriate. The URL will be an absolute URL, even if it's relative in the page.</p> </li> <li>&quot;tag =&gt; string&quot; and &quot;tag_regex =&gt; regex&quot; <p>Matches the tag that the image came from against <i>string</i> or <i>regex</i>, as appropriate. The &quot;tag_regex&quot; is probably most useful to check for more than one tag, as in:</p>  <pre>    $mech-&gt;find_image( tag_regex =&gt; qr/^(img|input)$/ );
    </pre> <p>The tags supported are &quot;&lt;img&gt;&quot; and &quot;&lt;input&gt;&quot;.</p> </li> <li>&quot;id =&gt; string&quot; and &quot;id_regex =&gt; regex&quot; <p>&quot;id&quot; matches the id attribute of the image against <i>string</i>, which must be an exact match. To select an image with the exact id &quot;download-image&quot;, use</p>  <pre>    $mech-&gt;find_image( id =&gt; 'download-image' );
    </pre> <p>&quot;id_regex&quot; matches the id attribute of the image against a regular expression. To select the first image with an id that contains &quot;download&quot; anywhere in it, use</p>  <pre>    $mech-&gt;find_image( id_regex =&gt; qr/download/ );
    </pre> </li> <li>&quot;classs =&gt; string&quot; and &quot;class_regex =&gt; regex&quot; <p>&quot;class&quot; matches the class attribute of the image against <i>string</i>, which must be an exact match. To select an image with the exact class &quot;img-fuid&quot;, use</p>  <pre>    $mech-&gt;find_image( class =&gt; 'img-fluid' );
    </pre> <p>To select an image with the class attribute &quot;rounded float-left&quot;, use</p>  <pre>    $mech-&gt;find_image( class =&gt; 'rounded float-left' );
    </pre> <p>Note that the classes have to be matched as a complete string, in the exact order they appear in the website's source code.</p> <p>&quot;class_regex&quot; matches the class attribute of the image against a regular expression. Use this if you want a partial class name, or if an image has several classes, but you only care about one.</p> <p>To select the first image with the class &quot;rounded&quot;, where there are multiple images that might also have either class &quot;float-left&quot; or &quot;float-right&quot;, use</p>  <pre>    $mech-&gt;find_image( class_regex =&gt; qr/\brounded\b/ );
    </pre> <p>Selecting an image with multiple classes where you do not care about the order they appear in the website's source code is not currently supported.</p> </li>
</ul>
<p>If &quot;n&quot; is not specified, it defaults to 1. Therefore, if you don't specify any params, this method defaults to finding the first image on the page.</p>
<p>Note that you can specify multiple ALT or URL parameters, which will be ANDed together. For example, to find the first image with ALT text of &quot;News&quot; and with &quot;cnn.com&quot; in the URL, use:</p>

<pre>    $mech-&gt;find_image( image =&gt; 'News', url_regex =&gt; qr/cnn\.com/ );
</pre>
<p>The return value is a reference to an array containing a WWW::Mechanize::Image object for every image in &quot;$mech-&gt;content&quot;.</p> <h3>$mech-&gt;find_all_images( ... )</h3>
<p>Returns all the images on the current page that match the criteria. The method for specifying image criteria is the same as in find_image(). Each of the images returned is a WWW::Mechanize::Image object.</p>
<p>In list context, find_all_images() returns a list of the images. Otherwise, it returns a reference to the list of images.</p>
<p>find_all_images() with no parameters returns all images in the page.</p> <h2>FORM METHODS</h2>
<p>These methods let you work with the forms on a page. The idea is to choose a form that you'll later work with using the field methods below.</p> <h3>$mech-&gt;forms</h3>
<p>Lists all the forms on the current page. Each form is an HTML::Form object. In list context, returns a list of all forms. In scalar context, returns an array reference of all forms.</p> <h3>$mech-&gt;form_number($number)</h3>
<p>Selects the <i>number</i>th form on the page as the target for subsequent calls to field() and click(). Also returns the form that was selected.</p>
<p>If it is found, the form is returned as an HTML::Form object and set internally for later use with Mech's form methods such as field() and click(). When called in a list context, the number of the found form is also returned as a second value.</p>
<p>Emits a warning and returns &quot;undef&quot; if no form is found.</p>
<p>The first form is number 1, not zero.</p> <h3>$mech-&gt;form_action( $action )</h3>
<p>Selects a form by action, using a regex containing $action. If there is more than one form on the page matching that action, then the first one is used, and a warning is generated.</p>
<p>If it is found, the form is returned as an HTML::Form object and set internally for later use with Mech's form methods such as field() and click().</p>
<p>Returns &quot;undef&quot; if no form is found.</p> <h3>$mech-&gt;form_name( $name [, \%args ] )</h3>
<p>Selects a form by name.</p>
<p>By default, the first form that has this name will be returned.</p>

<pre>    my $form = $mech-&gt;form_name(&quot;order_form&quot;);
</pre>
<p>If you want the second, third or nth match, pass an optional arguments hash reference as the final parameter with a key &quot;n&quot; to pick which instance you want. The numbering starts at 1.</p>

<pre>    my $third_product_form = $mech-&gt;form_name(&quot;buy_now&quot;, { n =&gt; 3 });
</pre>
<p>If the &quot;n&quot; parameter is not passed, and there is more than one form on the page with that name, then the first one is used, and a warning is generated.</p>
<p>If it is found, the form is returned as an HTML::Form object and set internally for later use with Mech's form methods such as field() and click().</p>
<p>Returns &quot;undef&quot; if no form is found.</p> <h3>$mech-&gt;form_id( $id [, \%args ] )</h3>
<p>Selects a form by ID.</p>
<p>By default, the first form that has this ID will be returned.</p>

<pre>    my $form = $mech-&gt;form_id(&quot;order_form&quot;);
</pre>
<p>Although the HTML specification requires the ID to be unique within a page, some pages might not adhere to that. If you want the second, third or nth match, pass an optional arguments hash reference as the final parameter with a key &quot;n&quot; to pick which instance you want. The numbering starts at 1.</p>

<pre>    my $third_product_form = $mech-&gt;form_id(&quot;buy_now&quot;, { n =&gt; 3 });
</pre>
<p>If the &quot;n&quot; parameter is not passed, and there is more than one form on the page with that ID, then the first one is used, and a warning is generated.</p>
<p>If it is found, the form is returned as an HTML::Form object and set internally for later use with Mech's form methods such as field() and click().</p>
<p>If no form is found it returns &quot;undef&quot;. This will also trigger a warning, unless &quot;quiet&quot; is enabled.</p> <h3>$mech-&gt;all_forms_with_fields( @fields )</h3>
<p>Selects a form by passing in a list of field names it must contain. All matching forms (perhaps none) are returned as a list of HTML::Form objects.</p> <h3>$mech-&gt;form_with_fields( @fields, [ \%args ] )</h3>
<p>Selects a form by passing in a list of field names it must contain. By default, the first form that matches all of these field names will be returned.</p>

<pre>    my $form = $mech-&gt;form_with_fields( qw/sku quantity add_to_cart/ );
</pre>
<p>If you want the second, third or nth match, pass an optional arguments hash reference as the final parameter with a key &quot;n&quot; to pick which instance you want. The numbering starts at 1.</p>

<pre>    my $form = $mech-&gt;form_with_fields( 'sky', 'qty', { n =&gt; 2 } );
</pre>
<p>If the &quot;n&quot; parameter is not passed, and there is more than one form on the page with that ID, then the first one is used, and a warning is generated.</p>
<p>If it is found, the form is returned as an HTML::Form object and set internally for later used with Mech's form methods such as field() and click().</p>
<p>Returns &quot;undef&quot; and emits a warning if no form is found.</p>
<p>Note that this functionality requires libwww-perl 5.69 or higher.</p> <h3>$mech-&gt;all_forms_with( $attr1 =&gt; $value1, $attr2 =&gt; $value2, ... )</h3>
<p>Searches for forms with arbitrary attribute/value pairs within the &lt;form&gt; tag. When given more than one pair, all criteria must match. Using &quot;undef&quot; as value means that the attribute in question must not be present.</p>
<p>All matching forms (perhaps none) are returned as a list of HTML::Form objects.</p> <h3>$mech-&gt;form_with( $attr1 =&gt; $value1, $attr2 =&gt; $value2, ..., [ \%args ] )</h3>
<p>Searches for forms with arbitrary attribute/value pairs within the &lt;form&gt; tag. When given more than one pair, all criteria must match. Using &quot;undef&quot; as value means that the attribute in question must not be present.</p>
<p>By default, the first form that matches all criteria will be returned.</p>

<pre>    my $form = $mech-&gt;form_with( name =&gt; 'order_form', method =&gt; 'POST' );
</pre>
<p>If you want the second, third or nth match, pass an optional arguments hash reference as the final parameter with a key &quot;n&quot; to pick which instance you want. The numbering starts at 1.</p>

<pre>    my $form = $mech-&gt;form_with( method =&gt; 'POST', { n =&gt; 4 } );
</pre>
<p>If the &quot;n&quot; parameter is not passed, and there is more than one form on the page matching these criteria, then the first one is used, and a warning is generated.</p>
<p>If it is found, the form is returned as an HTML::Form object and set internally for later used with Mech's form methods such as field() and click().</p>
<p>Returns &quot;undef&quot; if no form is found.</p> <h2>FIELD METHODS</h2>
<p>These methods allow you to set the values of fields in a given form.</p> <h3>$mech-&gt;field( $name, $value, $number )</h3> <h3>$mech-&gt;field( $name, \@values, $number )</h3> <h3>$mech-&gt;field( $name, \@file_upload_values, $number )</h3>
<p>Given the name of a field, set its value to the value specified. This applies to the current form (as set by the form_name() or form_number() method or defaulting to the first form on the page).</p>
<p>If the field is of type &quot;file&quot;, its value should be an arrayref. Example:</p>

<pre>    $mech-&gt;field( $file_input, ['/tmp/file.txt'] );
</pre>
<p>Value examples for &quot;file&quot; inputs, followed by explanation of what each index mean:</p>

<pre>    # 0: filepath      1: filename    3: headers
    ['/tmp/file.txt']
    ['/tmp/file.txt', 'filename.txt']
    ['/tmp/file.txt', 'filename.txt', @headers]
    ['/tmp/file.txt', 'filename.txt', Content =&gt; 'some content']
    [undef,           'filename.txt', Content =&gt; 'content here']
</pre>
<p>Index 0 is the <i>filepath</i> that will be read from disk. Index 1 is the filename which will be used in the HTTP request body; if not given, filepath (index 0) is used instead. If Content =&gt; 'content here' is used as shown, then <i>filepath</i> will be ignored.</p>
<p>The optional $number parameter is used to distinguish between two fields with the same name. The fields are numbered from 1.</p> <h3>$mech-&gt;select($name, $new_or_additional_single_value)</h3> <h3>$mech-&gt;select($name, $new_or_additional_single_value, $number)</h3> <h3>$mech-&gt;select($name, \%new_single_value_by_number)</h3> <h3>$mech-&gt;select($name, \@new_list_of_values)</h3> <h3>$mech-&gt;select($name, \%new_list_of_values_by_number)</h3>
<p>Given the name of a &quot;select&quot; field, set its value to the value specified.</p>

<pre>    # select 'foo'
    $mech-&gt;select($name, 'foo');
</pre>
<p>The optional $number parameter is used to distinguish between two fields with the same name. The fields are numbered from 1. Note that this only works for selecting simple values, not for selecting multiple values as once.</p>

<pre>    # select the second field with the name 'foo'
    $mech-&gt;select($name, 'foo', 2);
</pre>
<p>If the field is not &quot;&lt;select multiple&gt;&quot; and the $value is an array reference, only the <b>first</b> value will be set. [Note: until version 1.05_03 the documentation claimed that only the last value would be set, but this was incorrect.]</p>

<pre>    # select 'bar'
    $mech-&gt;select($name, ['bar', 'ignored', 'ignored']);
</pre>
<p>Passing $value as a hash reference with an &quot;n&quot; key selects an item by number.</p>

<pre>    # select the third value
    $mech-&gt;select($name, {n =&gt; 3});
</pre>
<p>The numbering starts at 1. This applies to the current form.</p>
<p>If you have a field with &quot;&lt;select multiple&gt;&quot; and you pass a single $value, then $value will be added to the list of fields selected, without clearing the others.</p>

<pre>    # add 'bar' to the list of selected values
    $mech-&gt;select($name, 'bar');
</pre>
<p>However, if you pass an array reference, then all previously selected values will be cleared and replaced with all values inside the array reference.</p>

<pre>    # replace the selection with 'foo' and 'bar'
    $mech-&gt;select($name, ['foo', 'bar']);
</pre>
<p>This also works when selecting by numbers, in which case the value of the &quot;n&quot; key will be an array reference of value numbers you want to replace the selection with.</p>

<pre>    # replace the selection with the 2nd and 4th element
    $mech-&gt;select($name, {n =&gt; [2, 4]});
</pre>
<p>To add multiple additional values to the list of selected fields without clearing, call &quot;select&quot; in the simple $value form with each single value in a loop.</p>

<pre>    # add all values in the array to the selection
    $mech-&gt;select($name, $_) for @additional_values;
</pre>
<p>Returns true on successfully setting the value. On failure, returns false and calls &quot;$self-&gt;warn()&quot; with an error message.</p> <h3>$mech-&gt;set_fields( $name =&gt; $value ... )</h3> <h3>$mech-&gt;set_fields( $name =&gt; \@value_and_instance_number )</h3> <h3>$mech-&gt;set_fields( $name =&gt; \$value_instance_number )</h3> <h3>$mech-&gt;set_fields( $name =&gt; \@file_upload )</h3>
<p>This method sets multiple fields of the current form. It takes a list of field name and value pairs. If there is more than one field with the same name, the first one found is set. If you want to select which of the duplicate field to set, use a value which is an anonymous array which has the field value and its number as the 2 elements.</p>

<pre>        # set the second $name field to 'foo'
        $mech-&gt;set_fields( $name =&gt; [ 'foo', 2 ] );
</pre>
<p>The value of a field of type &quot;file&quot; should be an arrayref as described in field(). Examples:</p>

<pre>        $mech-&gt;set_fields( $file_field =&gt; ['/tmp/file.txt'] );
        $mech-&gt;set_fields( $file_field =&gt; ['/tmp/file.txt', 'filename.txt'] );
</pre>
<p>The value for a &quot;file&quot; input can also be an arrayref containing an arrayref and a number, as documented in submit_form(). The number will be used to find the field in the form. Example:</p>

<pre>        $mech-&gt;set_fields( $file_field =&gt; [['/tmp/file.txt'], 1] );
</pre>
<p>The fields are numbered from 1.</p>
<p>For fields that have a predefined set of values, you may also provide a reference to an integer, if you don't know the options for the field, but you know you just want (e.g.) the first one.</p>

<pre>        # select the first value in the $name select box
        $mech-&gt;set_fields( $name =&gt; \0 );
        # select the last value in the $name select box
        $mech-&gt;set_fields( $name =&gt; \-1 );
</pre>
<p>This applies to the current form.</p> <h3>$mech-&gt;set_visible( @criteria )</h3>
<p>This method sets fields of the current form without having to know their names. So if you have a login screen that wants a username and password, you do not have to fetch the form and inspect the source (or use the <i>mech-dump</i> utility, installed with WWW::Mechanize) to see what the field names are; you can just say</p>

<pre>    $mech-&gt;set_visible( $username, $password );
</pre>
<p>and the first and second fields will be set accordingly. The method is called set_<i>visible</i> because it acts only on visible fields; hidden form inputs are not considered. The order of the fields is the order in which they appear in the HTML source which is nearly always the order anyone viewing the page would think they are in, but some creative work with tables could change that; caveat user.</p>
<p>Each element in @criteria is either a field value or a field specifier. A field value is a scalar. A field specifier allows you to specify the <i>type</i> of input field you want to set and is denoted with an arrayref containing two elements. So you could specify the first radio button with</p>

<pre>    $mech-&gt;set_visible( [ radio =&gt; 'KCRW' ] );
</pre>
<p>Field values and specifiers can be intermixed, hence</p>

<pre>    $mech-&gt;set_visible( 'fred', 'secret', [ option =&gt; 'Checking' ] );
</pre>
<p>would set the first two fields to &quot;fred&quot; and &quot;secret&quot;, and the <i>next</i> &quot;OPTION&quot; menu field to &quot;Checking&quot;.</p>
<p>The possible field specifier types are: &quot;text&quot;, &quot;password&quot;, &quot;hidden&quot;, &quot;textarea&quot;, &quot;file&quot;, &quot;image&quot;, &quot;submit&quot;, &quot;radio&quot;, &quot;checkbox&quot; and &quot;option&quot;.</p>
<p>&quot;set_visible&quot; returns the number of values set.</p> <h3>$mech-&gt;tick( $name, $value [, $set] )</h3>
<p>&quot;Ticks&quot; the first checkbox that has both the name and value associated with it on the current form. <br/> If there is no value to the input, just pass an empty string as the value. Dies if there is no named checkbox for the value given, if a value is given. Passing in a false value as the third optional argument will cause the checkbox to be unticked. The third value does not need to be set if you wish to merely tick the box.</p>

<pre>    $mech-&gt;tick('extra', 'cheese');
    $mech-&gt;tick('extra', 'mushrooms');
    $mech-&gt;tick('no_value', ''); # &lt;input type=&quot;checkbox&quot; name=&quot;no_value&quot;&gt;
</pre> <h3>$mech-&gt;untick($name, $value)</h3>
<p>Causes the checkbox to be unticked. Shorthand for &quot;tick($name,$value,undef)&quot;</p> <h3>$mech-&gt;value( $name [, $number] )</h3>
<p>Given the name of a field, return its value. This applies to the current form.</p>
<p>The optional $number parameter is used to distinguish between two fields with the same name. The fields are numbered from 1.</p>
<p>If the field is of type file (file upload field), the value is always cleared to prevent remote sites from downloading your local files. To upload a file, specify its file name explicitly.</p> <h3>$mech-&gt;click( $button [, $x, $y] )</h3>
<p>Has the effect of clicking a button on the current form. The first argument is the name of the button to be clicked. The second and third arguments (optional) allow you to specify the (x,y) coordinates of the click.</p>
<p>If there is only one button on the form, &quot;$mech-&gt;click()&quot; with no arguments simply clicks that one button.</p>
<p>Returns an HTTP::Response object.</p> <h3>$mech-&gt;click_button( ... )</h3>
<p>Has the effect of clicking a button on the current form by specifying its attributes. The arguments are a list of key/value pairs. Only one of name, id, number, input or value must be specified in the keys.</p>
<p>Dies if no button is found.</p>
<ul> <li>&quot;name =&gt; name&quot; <p>Clicks the button named <i>name</i> in the current form.</p> </li> <li>&quot;id =&gt; id&quot; <p>Clicks the button with the id <i>id</i> in the current form.</p> </li> <li>&quot;number =&gt; n&quot; <p>Clicks the <i>n</i>th button with type <i>submit</i> in the current form. Numbering starts at 1.</p> </li> <li>&quot;value =&gt; value&quot; <p>Clicks the button with the value <i>value</i> in the current form.</p> </li> <li>&quot;input =&gt; $inputobject&quot; <p>Clicks on the button referenced by $inputobject, an instance of HTML::Form::SubmitInput obtained e.g. from</p>  <pre>    $mech-&gt;current_form()-&gt;find_input( undef, 'submit' )
    </pre> <p>$inputobject must belong to the current form.</p> </li> <li>&quot;x =&gt; x&quot;</li> <li>&quot;y =&gt; y&quot; <p>These arguments (optional) allow you to specify the (x,y) coordinates of the click.</p> </li>
</ul> <h3>$mech-&gt;<b>submit()</b></h3>
<p>Submits the current form, without specifying a button to click. Actually, no button is clicked at all.</p>
<p>Returns an HTTP::Response object.</p>
<p>This used to be a synonym for &quot;$mech-&gt;click( 'submit' )&quot;, but is no longer so.</p> <h3>$mech-&gt;submit_form( ... )</h3>
<p>This method lets you select a form from the previously fetched page, fill in its fields, and submit it. It combines the &quot;form_number&quot;/&quot;form_name&quot;, &quot;set_fields&quot; and &quot;click&quot; methods into one higher level call. Its arguments are a list of key/value pairs, all of which are optional.</p>
<ul> <li>&quot;fields =&gt; \%fields&quot; <p>Specifies the fields to be filled in the current form.</p> </li> <li>&quot;with_fields =&gt; \%fields&quot; <p>Probably all you need for the common case. It combines a smart form selector and data setting in one operation. It selects the first form that contains all fields mentioned in &quot;\%fields&quot;. This is nice because you don't need to know the name or number of the form to do this.</p> <p>(calls form_with_fields() and set_fields()).</p> <p>If you choose &quot;with_fields&quot;, the &quot;fields&quot; option will be ignored. The &quot;form_number&quot;, &quot;form_name&quot; and &quot;form_id&quot; options will still be used. An exception will be thrown unless exactly one form matches all of the provided criteria.</p> </li> <li>&quot;form_number =&gt; n&quot; <p>Selects the <i>n</i>th form (calls form_number(). If this param is not specified, the currently-selected form is used.</p> </li> <li>&quot;form_name =&gt; name&quot; <p>Selects the form named <i>name</i> (calls form_name())</p> </li> <li>&quot;form_id =&gt; ID&quot; <p>Selects the form with ID <i>ID</i> (calls form_id())</p> </li> <li>&quot;button =&gt; button&quot; <p>Clicks on button <i>button</i> (calls click())</p> </li> <li>&quot;x =&gt; x, y =&gt; y&quot; <p>Sets the x or y values for click()</p> </li> <li>&quot;strict_forms =&gt; bool&quot; <p>Sets the HTML::Form strict flag which causes form submission to croak if any of the passed fields don't exist on the page, and/or a value doesn't exist in a select element. By default HTML::Form sets this value to false.</p> <p>This behavior can also be turned on globally by passing &quot;strict_forms =&gt; 1&quot; to &quot;WWW::Mechanize-&gt;new&quot;. If you do that, you can still disable it for individual calls by passing &quot;strict_forms =&gt; 0&quot; here.</p> </li>
</ul>
<p>If no form is selected, the first form found is used.</p>
<p>If <i>button</i> is not passed, then the submit() method is used instead.</p>
<p>If you want to submit a file and get its content from a scalar rather than a file in the filesystem, you can use:</p>

<pre>    $mech-&gt;submit_form(with_fields =&gt; { logfile =&gt; [ [ undef, 'whatever', Content =&gt; $content ], 1 ] } );
</pre>
<p>Returns an HTTP::Response object.</p> <h2>MISCELLANEOUS METHODS</h2> <h3>$mech-&gt;add_header( name =&gt; $value [, name =&gt; $value... ] )</h3>
<p>Sets HTTP headers for the agent to add or remove from the HTTP request.</p>

<pre>    $mech-&gt;add_header( Encoding =&gt; 'text/klingon' );
</pre>
<p>If a <i>value</i> is &quot;undef&quot;, then that header will be removed from any future requests. For example, to never send a Referer header:</p>

<pre>    $mech-&gt;add_header( Referer =&gt; undef );
</pre>
<p>If you want to delete a header, use &quot;delete_header&quot;.</p>
<p>Returns the number of name/value pairs added.</p>
<p><b>NOTE</b>: This method was very different in WWW::Mechanize before 1.00. Back then, the headers were stored in a package hash, not as a member of the object instance. Calling add_header() would modify the headers for every WWW::Mechanize object, even after your object no longer existed.</p> <h3>$mech-&gt;delete_header( name [, name ... ] )</h3>
<p>Removes HTTP headers from the agent's list of special headers. For instance, you might need to do something like:</p>

<pre>    # Don't send a Referer for this URL
    $mech-&gt;add_header( Referer =&gt; undef );
    # Get the URL
    $mech-&gt;get( $url );
    # Back to the default behavior
    $mech-&gt;delete_header( 'Referer' );
</pre> <h3>$mech-&gt;quiet(true/false)</h3>
<p>Allows you to suppress warnings to the screen.</p>

<pre>    $mech-&gt;quiet(0); # turns on warnings (the default)
    $mech-&gt;quiet(1); # turns off warnings
    $mech-&gt;quiet();  # returns the current quietness status
</pre> <h3>$mech-&gt;autocheck(true/false)</h3>
<p>Allows you to enable and disable autochecking.</p>
<p>Autocheck checks each request made to see if it was successful. This saves you the trouble of manually checking yourself. Any errors found are errors, not warnings. Please see &quot;new&quot; for more details.</p>

<pre>    $mech-&gt;autocheck(1); # turns on automatic request checking (the default)
    $mech-&gt;autocheck(0); # turns off automatic request checking
    $mech-&gt;autocheck();  # returns the current autocheck status
</pre> <h3>$mech-&gt;stack_depth( $max_depth )</h3>
<p>Get or set the page stack depth. Use this if you're doing a lot of page scraping and running out of memory.</p>
<p>A value of 0 means &quot;no history at all.&quot; By default, the max stack depth is humongously large, effectively keeping all history.</p> <h3>$mech-&gt;save_content( $filename, %opts )</h3>
<p>Dumps the contents of &quot;$mech-&gt;content&quot; into $filename. $filename will be overwritten. Dies if there are any errors.</p>
<p>If the content type does not begin with &quot;text/&quot;, then the content is saved in binary mode (i.e. binmode() is set on the output filehandle).</p>
<p>Additional arguments can be passed as <i>key</i>/<i>value</i> pairs:</p>
<dl> 
<dt><i>$mech</i><i>-&gt;save_content( </i><i>$filename</i><i>, binary =&gt; 1 )</i></dt> 
<dd>Filehandle is set with &quot;binmode&quot; to &quot;:raw&quot; and contents are taken calling &quot;$self-&gt;content(decoded_by_headers =&gt; 1)&quot;. Same as calling:  <pre>    $mech-&gt;save_content( $filename, binmode =&gt; ':raw',
                         decoded_by_headers =&gt; 1 );
    </pre> <p>This <i>should</i> be the safest way to save contents verbatim.</p> </dd> 
<dt><i>$mech</i><i>-&gt;save_content( </i><i>$filename</i><i>, binmode =&gt; </i><i>$binmode</i><i> )</i></dt> 
<dd>Filehandle is set to binary mode. If $binmode begins with ':', it is passed as a parameter to &quot;binmode&quot;:  <pre>    binmode $fh, $binmode;
    </pre> <p>otherwise the filehandle is set to binary mode if $binmode is true:</p>  <pre>    binmode $fh;
    </pre> </dd> 
<dt><i>all other arguments</i></dt> 
<dd>are passed as-is to &quot;$mech-&gt;content(%opts)&quot;. In particular, &quot;decoded_by_headers&quot; might come handy if you want to revert the effect of line compression performed by the web server but without further interpreting the contents (e.g. decoding it according to the charset).</dd>
</dl> <h3>$mech-&gt;dump_headers( [$fh] )</h3>
<p>Prints a dump of the HTTP response headers for the most recent response. If $fh is not specified or is &quot;undef&quot;, it dumps to STDOUT.</p>
<p>Unlike the rest of the &quot;dump_*&quot; methods, $fh can be a scalar. It will be used as a file name.</p> <h3>$mech-&gt;dump_links( [[$fh], $absolute] )</h3>
<p>Prints a dump of the links on the current page to $fh. If $fh is not specified or is &quot;undef&quot;, it dumps to STDOUT.</p>
<p>If $absolute is true, links displayed are absolute, not relative.</p> <h3>$mech-&gt;dump_images( [[$fh], $absolute] )</h3>
<p>Prints a dump of the images on the current page to $fh. If $fh is not specified or is &quot;undef&quot;, it dumps to STDOUT.</p>
<p>If $absolute is true, links displayed are absolute, not relative.</p>
<p>The output will include empty lines for images that have no &quot;src&quot; attribute and therefore no URL.</p> <h3>$mech-&gt;dump_forms( [$fh] )</h3>
<p>Prints a dump of the forms on the current page to $fh. If $fh is not specified or is &quot;undef&quot;, it dumps to STDOUT. Running the following:</p>

<pre>    my $mech = WWW::Mechanize-&gt;new();
    $mech-&gt;get(&quot;https://www.google.com/&quot;);
    $mech-&gt;dump_forms;
</pre>
<p>will print:</p>

<pre>    GET https://www.google.com/search [f]
      ie=ISO-8859-1                  (hidden readonly)
      hl=en                          (hidden readonly)
      source=hp                      (hidden readonly)
      biw=                           (hidden readonly)
      bih=                           (hidden readonly)
      q=                             (text)
      btnG=Google Search             (submit)
      btnI=I'm Feeling Lucky         (submit)
      gbv=1                          (hidden readonly)
</pre> <h3>$mech-&gt;dump_text( [$fh] )</h3>
<p>Prints a dump of the text on the current page to $fh. If $fh is not specified or is &quot;undef&quot;, it dumps to STDOUT.</p> <h2>OVERRIDDEN LWP::UserAgent METHODS</h2> <h3>$mech-&gt;<b>clone()</b></h3>
<p>Clone the mech object. The clone will be using the same cookie jar as the original mech.</p> <h3>$mech-&gt;<b>redirect_ok()</b></h3>
<p>An overloaded version of redirect_ok() in LWP::UserAgent. This method is used to determine whether a redirection in the request should be followed.</p>
<p>Note that WWW::Mechanize's constructor pushes POST on to the agent's &quot;requests_redirectable&quot; list.</p> <h3>$mech-&gt;request( $request [, $arg [, $size]])</h3>
<p>Overloaded version of request() in LWP::UserAgent. Performs the actual request. Normally, if you're using WWW::Mechanize, it's because you don't want to deal with this level of stuff anyway.</p>
<p>Note that $request will be modified.</p>
<p>Returns an HTTP::Response object.</p> <h3>$mech-&gt;update_html( $html )</h3>
<p>Allows you to replace the HTML that the mech has found. Updates the forms and links parse-trees that the mech uses internally.</p>
<p>Say you have a page that you know has malformed output, and you want to update it so the links come out correctly:</p>

<pre>    my $html = $mech-&gt;content;
    $html =~ s[&lt;/option&gt;.{0,3}&lt;/td&gt;][&lt;/option&gt;&lt;/select&gt;&lt;/td&gt;]isg;
    $mech-&gt;update_html( $html );
</pre>
<p>This method is also used internally by the mech itself to update its own HTML content when loading a page. This means that if you would like to <i>systematically</i> perform the above HTML substitution, you would overload &quot;update_html&quot; in a subclass thusly:</p>

<pre>   package MyMech;
   use parent 'WWW::Mechanize';
   sub update_html {
       my ($self, $html) = @_;
       $html =~ s[&lt;/option&gt;.{0,3}&lt;/td&gt;][&lt;/option&gt;&lt;/select&gt;&lt;/td&gt;]isg;
       $self-&gt;WWW::Mechanize::update_html( $html );
   }
</pre>
<p>If you do this, then the mech will use the tidied-up HTML instead of the original both when parsing for its own needs, and for returning to you through content().</p>
<p>Overloading this method is also the recommended way of implementing extra validation steps (e.g. link checkers) for every HTML page received. &quot;warn&quot; and &quot;warn&quot; would then come in handy to signal validation errors.</p> <h3>$mech-&gt;credentials( $username, $password )</h3>
<p>Provide credentials to be used for HTTP Basic authentication for all sites and realms until further notice.</p>
<p>The four argument form described in LWP::UserAgent is still supported.</p>
<p><b>Security note:</b> The two-argument form is not scoped to a host. The credentials are stored on the object and sent to every host this object contacts, including the targets of cross-domain redirects. When the same object may contact more than one host, prefer the host-scoped four-argument form &quot;$mech-&gt;credentials($host_port, $realm, $username, $password)&quot; described in LWP::UserAgent, which limits the credentials to a single host. The two-argument form emits a warning on first use.</p> <h3>$mech-&gt;get_basic_credentials( $realm, $uri, $isproxy )</h3>
<p>Returns the credentials for the realm and URI.</p> <h3>$mech-&gt;<b>clear_credentials()</b></h3>
<p>Remove any credentials set up with credentials().</p> <h2>INHERITED UNCHANGED LWP::UserAgent METHODS</h2>
<p>As a subclass of LWP::UserAgent, WWW::Mechanize inherits all of LWP::UserAgent's methods. Many of which are overridden or extended. The following methods are inherited unchanged. View the LWP::UserAgent documentation for their implementation descriptions.</p>
<p>This is not meant to be an inclusive list. LWP::UA may have added others.</p> <h3>$mech-&gt;<b>head()</b></h3>
<p>Inherited from LWP::UserAgent.</p> <h3>$mech-&gt;<b>mirror()</b></h3>
<p>Inherited from LWP::UserAgent.</p> <h3>$mech-&gt;<b>simple_request()</b></h3>
<p>Inherited from LWP::UserAgent.</p> <h3>$mech-&gt;<b>is_protocol_supported()</b></h3>
<p>Inherited from LWP::UserAgent.</p> <h3>$mech-&gt;<b>prepare_request()</b></h3>
<p>Inherited from LWP::UserAgent.</p> <h3>$mech-&gt;<b>progress()</b></h3>
<p>Inherited from LWP::UserAgent.</p> <h2>INTERNAL-ONLY METHODS</h2>
<p>These methods are only used internally. You probably don't need to know about them.</p> <h3>$mech-&gt;_update_page($request, $response)</h3>
<p>Updates all internal variables in $mech as if $request was just performed, and returns $response. The page stack is <b>not</b> altered by this method, it is up to caller (e.g. &quot;request&quot;) to do that.</p> <h3>$mech-&gt;_modify_request( $req )</h3>
<p>Modifies a HTTP::Request before the request is sent out, for both GET and POST requests.</p>
<p>We add a &quot;Referer&quot; header, as well as header to note that we can accept gzip encoded content, if Compress::Zlib is installed.</p> <h3>$mech-&gt;<b>_make_request()</b></h3>
<p>Convenience method to make it easier for subclasses like WWW::Mechanize::Cached to intercept the request.</p> <h3>$mech-&gt;<b>_reset_page()</b></h3>
<p>Resets the internal fields that track page parsed stuff.</p> <h3>$mech-&gt;<b>_extract_links()</b></h3>
<p>Extracts links from the content of a webpage, and populates the &quot;{links}&quot; property with WWW::Mechanize::Link objects.</p> <h3>$mech-&gt;<b>_push_page_stack()</b></h3>
<p>The agent keeps a stack of visited pages, which it can pop when it needs to go BACK and so on.</p>
<p>The current page needs to be pushed onto the stack before we get a new page, and the stack needs to be popped when BACK occurs.</p>
<p>Neither of these take any arguments, they just operate on the $mech object.</p> <h3>warn( @messages )</h3>
<p>Centralized warning method, for diagnostics and non-fatal problems. Defaults to calling &quot;CORE::warn&quot;, but may be overridden by setting &quot;onwarn&quot; in the constructor.</p> <h3>die( @messages )</h3>
<p>Centralized error method. Defaults to calling &quot;CORE::die&quot;, but may be overridden by setting &quot;onerror&quot; in the constructor.</p> <h2>BEST PRACTICES</h2>
<p>The default settings can get you up and running quickly, but there are settings you can change in order to make your life easier.</p>
<dl> 
<dt>autocheck</dt> 
<dd>&quot;autocheck&quot; can save you the overhead of checking status codes for success. You may outgrow it as your needs get more sophisticated, but it's a safe option to start with.  <pre>    my $agent = WWW::Mechanize-&gt;new( autocheck =&gt; 1 );
    </pre> </dd> 
<dt>cookie_jar</dt> 
<dd>You are encouraged to install Mozilla::PublicSuffix and use HTTP::CookieJar::LWP as your cookie jar. HTTP::CookieJar::LWP provides a better security model matching that of current Web browsers when Mozilla::PublicSuffix is installed.  <pre>    use HTTP::CookieJar::LWP ();
    my $jar = HTTP::CookieJar::LWP-&gt;new;
    my $agent = WWW::Mechanize-&gt;new( cookie_jar =&gt; $jar );
    </pre> </dd> 
<dt>protocols_allowed</dt> 
<dd>This option is inherited directly from LWP::UserAgent. It may be used to allow arbitrary protocols.  <pre>    my $agent = WWW::Mechanize-&gt;new(
        protocols_allowed =&gt; [ 'http', 'https' ]
    );
    </pre> <p>This will prevent you from inadvertently following URLs like &quot;file:///etc/passwd&quot;</p> </dd> 
<dt>protocols_forbidden</dt> 
<dd>This option is also inherited directly from LWP::UserAgent. It may be used to deny arbitrary protocols.  <pre>    my $agent = WWW::Mechanize-&gt;new(
        protocols_forbidden =&gt; [ 'file', 'mailto', 'ssh', ]
    );
    </pre> <p>This will prevent you from inadvertently following URLs like &quot;file:///etc/passwd&quot;</p> </dd> 
<dt>strict_forms</dt> 
<dd>Consider turning on the &quot;strict_forms&quot; option when you create a new Mech. This will perform a helpful sanity check on form fields every time you are submitting a form, which can save you a lot of debugging time.  <pre>    my $agent = WWW::Mechanize-&gt;new( strict_forms =&gt; 1 );
    </pre> <p>If you do not want to have this option globally, you can still turn it on for individual forms.</p>  <pre>    $agent-&gt;submit_form( fields =&gt; { foo =&gt; 'bar' } , strict_forms =&gt; 1 );
    </pre> </dd>
</dl> <h2>WWW::MECHANIZE'S GIT REPOSITORY</h2>
<p>WWW::Mechanize is hosted at GitHub.</p>
<p>Repository: &lt;https://github.com/libwww-perl/WWW-Mechanize&gt;. Bugs: &lt;https://github.com/libwww-perl/WWW-Mechanize/issues&gt;.</p> <h2>OTHER DOCUMENTATION</h2> <h3><i>Spidering Hacks</i>, by Kevin Hemenway and Tara Calishain</h3>
<p><i>Spidering Hacks</i> from O'Reilly (&lt;http://www.oreilly.com/catalog/spiderhks/&gt;) is a great book for anyone wanting to know more about screen-scraping and spidering.</p>
<p>There are six hacks that use Mech or a Mech derivative:</p>
<dl> 
<dt>#21 WWW::Mechanize 101</dt> 
 
<dt>#22 Scraping with WWW::Mechanize</dt> 
 
<dt>#36 Downloading Images from Webshots</dt> 
 
<dt>#44 Archiving Yahoo! Groups Messages with WWW::Yahoo::Groups</dt> 
 
<dt>#64 Super Author Searching</dt> 
 
<dt>#73 Scraping TV Listings</dt> 

</dl>
<p>The book was also positively reviewed on Slashdot: &lt;http://books.slashdot.org/article.pl?sid=03/12/11/2126256&gt;</p> <h2>ONLINE RESOURCES AND SUPPORT</h2>
<ul> <li>WWW::Mechanize mailing list <p>The Mech mailing list is at &lt;http://groups.google.com/group/www-mechanize-users&gt; and is specific to Mechanize, unlike the LWP mailing list below. Although it is a users list, all development discussion takes place here, too.</p> </li> <li>LWP mailing list <p>The LWP mailing list is at &lt;http://lists.perl.org/showlist.cgi?name=libwww&gt;, and is more user-oriented and well-populated than the WWW::Mechanize list.</p> </li> <li>Perlmonks <p>&lt;http://perlmonks.org&gt; is an excellent community of support, and many questions about Mech have already been answered there.</p> </li> <li>WWW::Mechanize::Examples <p>A random array of examples submitted by users, included with the Mechanize distribution.</p> </li>
</ul> <h2>ARTICLES ABOUT WWW::MECHANIZE</h2>
<ul> <li>&lt;http://www.ibm.com/developerworks/linux/library/wa-perlsecure/&gt; <p>IBM article &quot;Secure Web site access with Perl&quot;</p> </li> <li>&lt;http://www.oreilly.com/catalog/googlehks2/chapter/hack84.pdf&gt; <p>Leland Johnson's hack #84 in <i>Google Hacks, 2nd Edition</i> is an example of a production script that uses WWW::Mechanize and HTML::TableContentParser. It takes in keywords and returns the estimated price of these keywords on Google's AdWords program.</p> </li> <li>&lt;http://www.perl.com/pub/a/2004/06/04/recorder.html&gt; <p>Linda Julien writes about using HTTP::Recorder to create WWW::Mechanize scripts.</p> </li> <li>&lt;http://www.developer.com/lang/other/article.php/3454041&gt; <p>Jason Gilmore's article on using WWW::Mechanize for scraping sales information from Amazon and eBay.</p> </li> <li>&lt;http://www.perl.com/pub/a/2003/01/22/mechanize.html&gt; <p>Chris Ball's article about using WWW::Mechanize for scraping TV listings.</p> </li> <li>&lt;http://www.stonehenge.com/merlyn/LinuxMag/col47.html&gt; <p>Randal Schwartz's article on scraping Yahoo News for images. It's already out of date: He manually walks the list of links hunting for matches, which wouldn't have been necessary if the find_link() method existed at press time.</p> </li> <li>&lt;http://www.perladvent.org/2002/16th/&gt; <p>WWW::Mechanize on the Perl Advent Calendar, by Mark Fowler.</p> </li> <li>&lt;http://www.linux-magazin.de/ausgaben/2004/03/datenruessel/&gt; <p>Michael Schilli's article on Mech and WWW::Mechanize::Shell for the German magazine <i>Linux</i> <i>Magazin</i>.</p> </li>
</ul> <h3>Other modules that use Mechanize</h3>
<p>Here are modules that use or subclass Mechanize. Let me know of any others:</p>
<ul> <li>Finance::Bank::LloydsTSB</li> <li>HTTP::Recorder <p>Acts as a proxy for web interaction, and then generates WWW::Mechanize scripts.</p> </li> <li>Win32::IE::Mechanize <p>Just like Mech, but using Microsoft Internet Explorer to do the work.</p> </li> <li>WWW::Bugzilla</li> <li>WWW::Google::Groups</li> <li>WWW::Hotmail</li> <li>WWW::Mechanize::Cached</li> <li>WWW::Mechanize::Cached::GZip</li> <li>WWW::Mechanize::FormFiller</li> <li>WWW::Mechanize::Shell</li> <li>WWW::Mechanize::Sleepy</li> <li>WWW::Mechanize::SpamCop</li> <li>WWW::Mechanize::Timed</li> <li>WWW::SourceForge</li> <li>WWW::Yahoo::Groups</li> <li>WWW::Scripter</li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to the numerous people who have helped out on WWW::Mechanize in one way or another, including Kirrily Robert for the original &quot;WWW::Automate&quot;, Lyle Hopkins, Damien Clark, Ansgar Burchardt, Gisle Aas, Jeremy Ary, Hilary Holz, Rafael Kitover, Norbert Buchmuller, Dave Page, David Sainty, H.Merijn Brand, Matt Lawrence, Michael Schwern, Adriano Ferreira, Miyagawa, Peteris Krumins, Rafael Kitover, David Steinbrunner, Kevin Falcone, Mike O'Regan, Mark Stosberg, Uri Guttman, Peter Scott, Philippe Bruhat, Ian Langworth, John Beppu, Gavin Estey, Jim Brandt, Ask Bjoern Hansen, Greg Davies, Ed Silva, Mark-Jason Dominus, Autrijus Tang, Mark Fowler, Stuart Children, Max Maischein, Meng Wong, Prakash Kailasa, Abigail, Jan Pazdziora, Dominique Quatravaux, Scott Lanning, Rob Casey, Leland Johnson, Joshua Gatcomb, Julien Beasley, Abe Timmerman, Peter Stevens, Pete Krawczyk, Tad McClellan, and the late great Iain Truskett.</p>  <h2>AUTHOR</h2>
<p>Andy Lester &lt;andy at petdance.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Andy Lester.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
