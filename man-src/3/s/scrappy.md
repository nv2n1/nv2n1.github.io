---
title: "Scrappy(3)"
name: "scrappy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scrappy/"
description: "Scrappy – The All Powerful Web Spidering, Scraping, Creeping Crawling Framework"
---

<p>Scrappy – The All Powerful Web Spidering, Scraping, Creeping Crawling Framework</p> <h2>VERSION</h2>
<p>version 0.94112090</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use Scrappy;
    my  $scraper = Scrappy-&gt;new;
    
        $scraper-&gt;crawl('http://search.cpan.org/recent',
            '/recent' =&gt; {
                '#cpansearch li a' =&gt; sub {
                    print $_[1]-&gt;{href}, "\n";
                }
            }
        );</code></pre><p>And now manually, ... without crawl, the above is similar to the following ...</p><pre><code>    #!/usr/bin/perl
    use Scrappy;
    my  $scraper = Scrappy-&gt;new;
        
        if ($scraper-&gt;get($url)-&gt;page_loaded) {
            $scraper-&gt;select('#cpansearch li a')-&gt;each(sub{
                print shift-&gt;{href}, "\n";
            });
        }</code></pre><h2>DESCRIPTION</h2>
<p>Scrappy is an easy (and hopefully fun) way of scraping, spidering, and/or harvesting information from web pages, web services, and more. Scrappy is a feature rich, flexible, intelligent web automation tool.</p>
<p>Scrappy (pronounced Scrap+Pee) == 'Scraper Happy' or 'Happy Scraper'; If you like you may call it Scrapy (pronounced Scrape+Pee) although Python has a web scraping framework by that name and this module is not a port of that one.</p> <h3>FEATURES</h3>
<p>Scrappy provides a framework containing all the tools necessary to create a simple yet powerful web scraper. At its core, Scrappy loads an array of features for access control, event logging, session handling, url matching, web request and response handling, proxy management, web scraping, and downloading.</p>
<p>Furthermore, Scrappy provides a simple Moose-based plugin system that allows Scrappy to be easily extended.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
    
        $scraper-&gt;control;      # Scrappy::Scraper::Control (access control)
        $scraper-&gt;parser;       # Scrappy::Scraper::Parser (web scraper)
        $scraper-&gt;user_agent;   # Scrappy::Scraper::UserAgent (user-agent tools)
        $scraper-&gt;logger;       # Scrappy::Logger (event logger)
        $scraper-&gt;queue;        # Scrappy::Queue (flow control for loops)
        $scraper-&gt;session;      # Scrappy::Session (session management)
</pre>
<p>Please see the METHODS section for a more in-depth look at all Scrappy functionality.</p> <h3>ATTRIBUTES</h3>
<p>The following is a list of object attributes available with every Scrappy instance, attributes always return an instance of the class they represent.</p>
<p><i>content</i></p>
<p>The content attribute holds the HTTP::Response object of the current request. Returns undef if no page has been successfully fetched.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;content;
</pre>
<p><i>control</i></p>
<p>The control attribute holds the Scrappy::Scraper::Control object which is used the provide access conrtol to the scraper.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;control;
        
        ... $scraper-&gt;control-&gt;restrict('google.com');
        ... $scraper-&gt;control-&gt;allow('cpan.org');
        ... if $scraper-&gt;control-&gt;is_allowed($url);
</pre>
<p><i>debug</i></p>
<p>The debug attribute holds a boolean which controls whether event logs are captured.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;debug(1);
</pre>
<p><i>logger</i></p>
<p>The logger attribute holds the Scrappy::Logger object which is used to provide event logging capabilities to the scraper.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;logger;
</pre>
<p><i>parser</i></p>
<p>The parser attribute holds the Scrappy::Scraper::Parser object which is used to scrape html data from the specified source material.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;parser;
</pre>
<p><i>plugins</i></p>
<p>The plugins attribute holds the Scrappy::Plugin object which is an interface used to load plugins.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;plugins;
</pre>
<p><i>queue</i></p>
<p>The queue attribute holds the Scrappy::Queue object which is used to provide flow-control for the standard loop approach to crawling.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;queue;
</pre>
<p><i>session</i></p>
<p>The session attribute holds the Scrappy::Session object which is used to provide session support and persistent data across executions.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;session;
</pre>
<p><i>user_agent</i></p>
<p>The user_agent attribute holds the Scrappy::Scraper::UserAgent object which is used to set and manipulate the user-agent header of the scraper.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;user_agent;
</pre>
<p><i>worker</i></p>
<p>The worker attribute holds the WWW::Mechanize object which is used navigate web pages and provide request and response header information.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;worker;
</pre> <h2>METHODS</h2> <h3>back</h3>
<p>The back method is the equivalent of hitting the &quot;back&quot; button in a browser, it returns the previous page (response) and returns that URL, it will not backtrack beyond the first request.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        
        $scraper-&gt;get(...);
        ...
        $scraper-&gt;get(...);
        ...
        my $last_url = $scraper-&gt;back;
</pre> <h3>cookies</h3>
<p>The cookies method returns an HTTP::Cookie object. Note! Cookies can be made persistent by enabling session-support. Session-support is enable by simply specifying a file to be used.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
    
        $scraper-&gt;session-&gt;write('session.yml'); # enable session support
        $scraper-&gt;get(...);
    my  $cookies = $scraper-&gt;cookies;
</pre> <h3>crawl</h3>
<p>The crawl method is very useful when it is desired to crawl an entire website or at-least partially, it automates the tasks of creating a queue, fetching and parsing html pages, and establishing simple flow-control. See the SYNOPSIS for a simplified example, ... the following is a more complex example.</p>

<pre>    my  $scrappy = Scrappy-&gt;new;
    
        $scrappy-&gt;crawl('http://search.cpan.org/recent',
            '/recent' =&gt; {
                '#cpansearch li a' =&gt; sub {
                    my ($self, $item) = @_;
                    # follow all recent modules from search.cpan.org
                    $self-&gt;queue-&gt;add($item-&gt;{href});
                }
            },
            '/~:author/:name-:version/' =&gt; {
                'body' =&gt; sub {
                    my ($self, $item, $args) = @_;
                    
                    my $reviews = $self
                    -&gt;select('.box table tr')-&gt;focus(3)-&gt;select('td.cell small a')
                    -&gt;data-&gt;[0]-&gt;{text};
                    
                    $reviews = $reviews =~ /\d+ Reviews/ ?
                        $reviews : '0 reviews';
                    
                    print &quot;found $args-&gt;{name} version $args-&gt;{version} &quot;.
                        &quot;[$reviews] by $args-&gt;{author}\n&quot;;
                }
            }
        );
</pre> <h3>domain</h3>
<p>The domain method returns the domain host of the current page. Local pages, e.g. file:///this/that/the_other will return undef.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
    
        $scraper-&gt;get('http://www.google.com');
        print $scraper-&gt;domain; # print www.google.com
</pre> <h3>download</h3>
<p>The download method is passed a URL, a Download Directory Path and a optionally a File Path, then it will follow the link and store the response contents into the specified file without leaving the current page. Basically it downloads the contents of the request (especially when the request pushes a file download). If a File Path is not specified, Scrappy will attempt to name the file automatically resorting to a random 6-charater string only if all else fails, then returns to the originating page.</p>

<pre>    my  $scaper = Scrappy-&gt;new;
    my  $requested_url = '...';
    
        $scraper-&gt;download($requested_url, '/tmp');
    
        # supply your own file name
        $scraper-&gt;download($requested_url, '/tmp', 'somefile.txt');
</pre> <h3>dumper</h3>
<p>The dumper method is a convenience feature that passes the passed-in objects to Data::Dumper which in turn returns a stringified representation of that object/data-structure.</p>

<pre>    my  $scaper = Scrappy-&gt;new;
    my  $requested_url = '...';
    
        $scraper-&gt;get($requested_url);
    
    my  $data = $scraper-&gt;select('//a[@href]')-&gt;data;
    
    # print out the scraped data
    print $scraper-&gt;dumper($data);
</pre> <h3>form</h3>
<p>The form method is used to submit a form on the current page.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
    
        $scraper-&gt;form(fields =&gt; {
            username =&gt; 'mrmagoo',
            password =&gt; 'foobarbaz'
        });
        
        # or more specifically, for pages with multiple forms
        
        $scraper-&gt;form(form_name =&gt; 'login_form', fields =&gt; {
            username =&gt; 'mrmagoo',
            password =&gt; 'foobarbaz'
        });
        
        $scraper-&gt;form(form_number =&gt; 1, fields =&gt; {
            username =&gt; 'mrmagoo',
            password =&gt; 'foobarbaz'
        });
</pre> <h3>get</h3>
<p>The get method takes a URL or URI object, fetches a web page and returns the Scrappy object.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
    
    if ($scraper-&gt;get($new_url)-&gt;page_loaded) {
        ...
    }
    
    # $self-&gt;content has the HTTP::Response object
</pre> <h3>log</h3>
<p>The log method logs an event with the event logger.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        
        $scraper-&gt;debug(1); # unnecessary, on by default
        $scraper-&gt;logger-&gt;verbose(1); # more detailed log
        
        $scraper-&gt;log('error', 'Somthing bad happened');
        
        ...
        
        $scraper-&gt;log('info', 'Somthing happened');
        $scraper-&gt;log('warn', 'Somthing strange happened');
        $scraper-&gt;log('coolness', 'Somthing cool happened');
</pre>
<p>Note! Event logs are always recorded but never automatically written to a file unless explicitly told to do so using the following:</p>

<pre>        $scraper-&gt;logger-&gt;write('log.yml');
</pre> <h3>page_content_type</h3>
<p>The page_content_type method returns the content_type of the current page.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;get('http://www.google.com/');
        print $scraper-&gt;page_content_type; # prints text/html
</pre> <h3>page_data</h3>
<p>The page_data method returns the HTML content of the current page, additionally this method when passed a string with HTML markup, updates the content of the current page with that data and returns the modified content.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;get(...);
    my  $html = $scraper-&gt;page_data;
</pre> <h3>page_ishtml</h3>
<p>The page_ishtml method returns true/false based on whether our content is HTML, according to the HTTP headers.</p>

<pre>    my $scraper = Scrappy-&gt;new;
    
        $scraper-&gt;get($requested_url);
        if ($scraper-&gt;is_html) {
            ...
        }
</pre> <h3>page_loaded</h3>
<p>The page_loaded method returns true/false based on whether the last request was successful.</p>

<pre>    my $scraper = Scrappy-&gt;new;
    
        $scraper-&gt;get($requested_url);
        if ($scraper-&gt;page_loaded) {
            ...
        }
</pre> <h3>page_match</h3>
<p>The page_match method checks the passed-in URL (or URL of the current page if left empty) against the URL pattern (route) defined. If URL is a match, it will return the parameters of that match much in the same way a modern web application framework processes URL routes.</p>

<pre>    my $url = 'http://somesite.com/tags/awesomeness';
    
    ...
    
    my $scraper = Scrappy-&gt;new;
    
    # match against the current page
    my $this = $scraper-&gt;page_match('/tags/:tag');
    if ($this) {
        print $this-&gt;{'tag'};
        # ... prints awesomeness
    }
    
    .. or ..
    
    # match against a passed url
    my $this = $scraper-&gt;page_match('/tags/:tag', $url, {
        host =&gt; 'somesite.com'
    });
    
    if ($this) {
        print &quot;This is the &quot;, $this-&gt;{tag}, &quot; page&quot;;
        # ... prints this is the awesomeness page
    }
</pre> <h3>page_reload</h3>
<p>The page_reload method acts like the refresh button in a browser, it simply repeats the current request.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        
        $scraper-&gt;get(...);
        ...
        $scraper-&gt;reload;
</pre> <h3>page_status</h3>
<p>The page_status method returns the 3-digit HTTP status code of the response.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;get(...);
        
        if ($scraper-&gt;page_status == 200) {
            ...
        }
</pre> <h3>page_text</h3>
<p>The page_text method returns a text representation of the last page having all HTML markup stripped.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;get(...);
        
    my  $text = $scraper-&gt;page_text;
</pre> <h3>page_title</h3>
<p>The page_title method returns the content of the title tag if the current page is HTML, otherwise returns undef.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;get('http://www.google.com/');
        
    my  $title = $scraper-&gt;page_title;
        print $title; # print Google
</pre> <h3>pause</h3>
<p>This method sets breaks between your requests in an attempt to simulate human interaction.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;pause(20);
    
        $scraper-&gt;get($request_1);
        $scraper-&gt;get($request_2);
        $scraper-&gt;get($request_3);
</pre>
<p>Given the above example, there will be a 20 sencond break between each request made, get, post, request, etc., You can also specify a range to have the pause method select from at random...</p>

<pre>        $scraper-&gt;pause(5,20);
    
        $scraper-&gt;get($request_1);
        $scraper-&gt;get($request_2);
    
        # reset/turn it off
        $scraper-&gt;pause(0);
    
        print &quot;I slept for &quot;, ($scraper-&gt;pause), &quot; seconds&quot;;
</pre>
<p>Note! The download method is exempt from any automatic pausing.</p> <h3>plugin</h3>
<p>The plugin method allow you to load a plugin. Using the appropriate case is recommended but not necessary. See Scrappy::Plugin for more information.</p>

<pre>    my $scraper = Scrappy-&gt;new;
    
    $scraper-&gt;plugin('foo_bar');    # will load Scrappy::Plugin::FooBar
    $scraper-&gt;plugin('foo-bar');    # will load Scrappy::Plugin::Foo::Bar
    $scraper-&gt;plugin('Foo::Bar');   # will load Scrappy::Plugin::Foo::Bar
    
    # more pratically
    $scraper-&gt;plugin('whois', 'spammer_check');
    
    ... somewhere in code
    
    my $var = $scraper-&gt;plugin_method();
    # example using core plugin Scrappy::Plugin::RandomProxy
    
    my  $s = Scrappy-&gt;new;
        
        $s-&gt;plugin('random_proxy');
        $s-&gt;use_random_proxy;
        
        $s-&gt;get(...);
</pre> <h3>post</h3>
<p>The post method takes a URL, a hashref of key/value pairs, and optionally an array of key/value pairs, and posts that data to the specified URL, then returns an HTTP::Response object.</p>

<pre>    my $scraper = Scrappy-&gt;new;
    $scraper-&gt;post($requested_url, {
        input_a =&gt; 'value_a',
        input_b =&gt; 'value_b'
    });
    
    # w/additional headers
    my %headers = ('Content-Type' =&gt; 'multipart/form-data');
    $scraper-&gt;post($requested_url, {
        input_a =&gt; 'value_a',
        input_b =&gt; 'value_b'
    },  %headers);
</pre>
<p>Note! The most common post headers for content-type are application/x-www-form-urlencoded and multipart/form-data.</p> <h3>proxy</h3>
<p>The proxy method will set the proxy for the next request to be tunneled through.</p>

<pre>    my $scraper = Scrappy-&gt;new;
    
    $scraper-&gt;proxy('http', 'http://proxy1.example.com:8000/');
    $scraper-&gt;get($requested_url);
    
    $scraper-&gt;proxy('http', 'ftp', 'http://proxy2.example.com:8000/');
    $scraper-&gt;get($requested_url);
    
    # best practice when using proxies
    
    use Tiny::Try;
    
    my $proxie = Scrappy-&gt;new;
    
    $proxie-&gt;proxy('http', 'http://proxy.example.com:8000/');
    
    try {
        $proxie-&gt;get($requested_url);
    } catch {
        die &quot;Proxy failed\n&quot;;
    };
</pre>
<p>Note! When using a proxy to perform requests, be aware that if they fail your program will die unless you wrap your code in an eval statement or use a try/catch mechanism. In the example above we use Tiny::Try to trap any errors that might occur when using proxy.</p> <h3>request_denied</h3>
<p>The request_denied method is a simple shortcut to determine if the page you requested got loaded or redirected. This method is very useful on systems that require authentication and redirect if not authorized. This function return boolean, 1 if the current page doesn't match the requested page.</p>

<pre>    my $scraper = Scrappy-&gt;new;
    $scraper-&gt;get($url_to_dashboard);
    
    if ($scraper-&gt;request_denied) {
        # do login, again
    }
    else {
        # resume ...
    }
</pre> <h3>response</h3>
<p>The response method returns the HTTP::Repsonse object of the current page.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;get(...);
    my  $res = $scraper-&gt;response;
</pre> <h3>select</h3>
<p>The select method takes XPATH or CSS selectors and returns a Scrappy::Scraper::Parser object which contains the matching elements.</p>

<pre>    my $scraper = Scrappy-&gt;new;
    
    # return a list of links
    my $list = $scraper-&gt;select('#profile li a')-&gt;data; # see Scrappy::Scraper::Parser
    
    foreach my $link (@{$list}) {
        print $link-&gt;{href}, &quot;\n&quot;;
    }
    
    # Zoom in on specific chunks of html code using the following ...
    my $list = $scraper
    -&gt;select('#container table tr') # select all rows
    -&gt;focus(4) # focus on the 5th row
    -&gt;select('div div')-&gt;data;
    
    # The code above selects the div &gt; div inside of the 5th tr in #container table
    # Access attributes html, text and other attributes as follows...
    
    $element = $scraper-&gt;select('table')-&gt;data-&gt;[0];
    $element-&gt;{html}; # HTML representation of the table
    $element-&gt;{text}; # Table stripped of all HTML
    $element-&gt;{cellpadding}; # cellpadding
    $element-&gt;{height}; # ...
</pre> <h3>stash</h3>
<p>The stash method sets a stash (shared) variable or returns a reference to the entire stash object.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;stash(age =&gt; 31);
        
        print 'stash access works'
            if $scraper-&gt;stash('age') == $scraper-&gt;stash-&gt;{age};
    
    my  @array = (1..20);
        $scraper-&gt;stash(integers =&gt; [@array]);
</pre> <h3>store</h3>
<p>The store method stores the contents of the current page into the specified file. If the content-type does not begin with 'text', the content is saved as binary data.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
    
        $scraper-&gt;get($requested_url);
        $scraper-&gt;store('/tmp/foo.html');
</pre> <h3>url</h3>
<p>The url method returns the complete URL for the current page.</p>

<pre>    my  $scraper = Scrappy-&gt;new;
        $scraper-&gt;get('http://www.google.com/');
        print $scraper-&gt;url; # prints http://www.google.com/
</pre> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;awncorp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by awncorp.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
