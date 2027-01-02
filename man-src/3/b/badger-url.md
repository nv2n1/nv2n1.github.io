---
title: "Badger::URL(3)"
name: "badger-url"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-url/"
description: "Badger::URL – representation of a Uniform Resource Locator (URL)"
---

<p>Badger::URL – representation of a Uniform Resource Locator (URL)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::URL;
    # all-in-one URL string
    my $url = Badger::URL-&gt;new(
        'http://abw@badgerpower.com:8080/under/ground?animal=badger#stripe'
    );
    # named parameters
    my $url = Badger::URL-&gt;new(
        scheme      =&gt; 'http',
        user        =&gt; 'abw',
        host        =&gt; 'badgerpower.com',
        port        =&gt; '8080',
        path        =&gt; '/under/ground',
        query       =&gt; 'animal=badger',
        fragment    =&gt; 'stripe',
    );
    # methods to access standard W3C parts of URL
    print $url-&gt;scheme;     # http
    print $url-&gt;authority;  # abw@badgerpower.com:8080
    print $url-&gt;user;       # abw
    print $url-&gt;host;       # badgerpower.com
    print $url-&gt;port;       # 8080
    print $url-&gt;path;       # /under/ground
    print $url-&gt;query;      # animal=badger
    print $uri-&gt;fragment;   # stripe
    # additional composite methods:
    print $url-&gt;server;
        # http://abw@badgerpower.com:8080
    print $url-&gt;service;
        # http://abw@badgerpower.com:8080/under/ground
    print $url-&gt;request;
        # http://abw@badgerpower.com:8080/under/ground?animal=badger
    # method to return the whole URL
    print $url-&gt;url();
        # http://abw@badgerpower.com:8080/under/ground?animal=badger#stripe
    # overloaded stringification operator calls url() method
    print $url;
        # http://abw@badgerpower.com:8080/under/ground?animal=badger#stripe</code></pre><h2>DESCRIPTION</h2>
<p>This module implements an object for representing URLs. It can parse existing URLs to break them down into their constituent parts, and also to generate new or modified URLs.</p>
<p>The emphasis is on simplicity and convenience for tasks related to web programming (e.g. dispatching web applications based on the URL, generating URLs for redirects or embedding as links in HTML pages). If you want more generic URI functionality then you should consider using the URI module.</p>
<p>A URL looks like this:</p>

<pre>     http://abw@badgerpower.com:8080/under/ground?animal=badger#stripe
     \__/   \______________________/\___________/ \___________/ \____/
      |                |                  |             |          |
    scheme         authority             path         query     fragment
</pre>
<p>The &quot;authority&quot; part can be broken down further:</p>

<pre>     abw@badgerpower.com:8080
     \_/ \_____________/ \__/
      |         |         |
     user      host      port
</pre>
<p>A Badger::URL object will parse a URL and store the component parts internally. You can then change any of the individual parts and regenerate the URL.</p>

<pre>    my $url = Badger::URL-&gt;new(
        'http://badgerpower.com/'
    );
    $url-&gt;port('8080');
    $url-&gt;path('/under/ground');
    $url-&gt;query('animal=badger');
    print $url;   # http://badgerpower.com:8080/under/ground?animal=badger
</pre> <h2>METHODS</h2> <h3>new($url)</h3>
<p>This constructor method is used to create a new URL object.</p>

<pre>    my $url = Badger::URL-&gt;new(
        'http://abw@badgerpower.com:8080/under/ground?animal=badger#stripe'
    );
</pre>
<p>You can also specify the individual parts of the URL using named parameters.</p>

<pre>    my $url = Badger::URL-&gt;new(
        scheme      =&gt; 'http',
        user        =&gt; 'abw',
        host        =&gt; 'badgerpower.com',
        port        =&gt; '8080',
        path        =&gt; '/under/ground',
        query       =&gt; 'animal=badger',
        fragment    =&gt; 'stripe',
    );
</pre> <h3><b>copy()</b></h3>
<p>This method creates and returns a new &quot;Badger::URL&quot; object as a copy of the current one.</p>

<pre>    my $copy = $url-&gt;copy;
</pre> <h3><b>url()</b></h3>
<p>Method to return the complete URL.</p>

<pre>    print $url-&gt;url;
        # http://abw@badgerpower.com:8080/under/ground?animal=badger#stripe
</pre>
<p>This method is called automatically whenever the URL object is stringified.</p>

<pre>    print $url;                 # same as above
</pre> <h3><b>text()</b></h3>
<p>An alias for the <b>url()</b> method.</p> <h3><b>scheme()</b></h3>
<p>Method to get or set the scheme part of the URL.</p>

<pre>    $url = Badger::URL-&gt;new('http://badgerpower.com/);
    print $url-&gt;scheme();       # http
    $url-&gt;scheme('ftp');
    print $url-&gt;scheme();       # ftp
</pre> <h3><b>authority()</b></h3>
<p>Method to get or set the authority part of the URL. This is comprised of a host with optional user and/or port.</p>

<pre>    $url-&gt;authority('badgerpower.com');
    $url-&gt;authority('abw@badgerpower.com');
    $url-&gt;authority('badgerpower.com:8080');
    $url-&gt;authority('abw@badgerpower.com:8080');
    print $url-&gt;authority();    # abw@badgerpower.com:8080
</pre> <h3><b>user()</b></h3>
<p>Method to get or set the optional user in the authority part of the URL.</p>

<pre>    $url-&gt;user('fred');
    print $url-&gt;user();         # fred
    print $url-&gt;authority();    # fred@badgerpower.com:8080
</pre> <h3><b>host()</b></h3>
<p>Get or set the host in the authority part of the URL.</p>

<pre>    $url-&gt;host('example.org');
    print $url-&gt;host();         # example.org
    print $url-&gt;authority();    # fred@example.org:8080
</pre> <h3><b>port()</b></h3>
<p>Get or set the port in the authority part of the URL.</p>

<pre>    $url-&gt;port(1234);
    print $url-&gt;port();         # 1234
    print $url-&gt;authority();    # fred@example.org:1234
</pre> <h3><b>path()</b></h3>
<p>Get or set the path part of the URL.</p>

<pre>    $url-&gt;path('/right/here');
    print $url-&gt;path();         # /right/here
</pre> <h3><b>query()</b></h3>
<p>Get or set the query part of the URL. The leading '&quot;?&quot;' is not considered part of the query and should be should not be included when setting a new query.</p>

<pre>    $url-&gt;query('animal=ferret');
    print $url-&gt;query();        # animal=ferret
</pre> <h3><b>params()</b></h3>
<p>Get or set the query parameters.</p>

<pre>    # get params
    my $params = $url-&gt;params;
    # set params
    $url-&gt;params(
        x =&gt; 10
    );
</pre> <h3><b>fragment()</b></h3>
<p>Get or set the fragment part of the URL. The leading '#' is not considered part of the fragment and should be should not be included when setting a new fragment.</p>

<pre>    $url-&gt;fragment('feet');
    print $url-&gt;fragment();     # feet
</pre> <h3><b>server()</b></h3>
<p>Returns a composite of the scheme and authority.</p>

<pre>    print $url-&gt;server();
        # http://fred@example.org:1234
</pre> <h3><b>service()</b></h3>
<p>Returns a composite of the server (scheme and authority) and path (in other words, everything up to the query or fragment).</p>

<pre>    print $url-&gt;server();
        # http://fred@example.org:1234/right/here
</pre> <h3><b>request()</b></h3>
<p>Returns a composite of the service (scheme, authority and path) and query (in other words, everything except the fragment).</p>

<pre>    print $url-&gt;request();
        # http://fred@example.org:1234/right/here?animal=badger
</pre> <h3>relative($path)</h3>
<p>Returns a new URL with the relative path specified.</p>

<pre>    my $base = Badger::URL-&gt;new('http://badgerpower.com/example');
    my $rel  = $base-&gt;relative('foo/bar');
    print $rel;     # http://badgerpower.com/example/foo/bar
</pre> <h3>absolute($path)</h3>
<p>Returns a new URL with the absolute path specified. The leading &quot;/&quot; on the path provided as an argument is option. It will be assumed if not present.</p>

<pre>    my $base = Badger::URL-&gt;new('http://badgerpower.com/example');
    my $rel  = $base-&gt;absolute('foo/bar');
    print $rel;     # http://badgerpower.com/foo/bar
</pre> <h2>INTERNAL METHODS</h2> <h3>set($items)</h3>
<p>This method is used to set internal values.</p> <h3><b>join_authority()</b></h3>
<p>This method reconstructs the &quot;authority&quot; from the &quot;host&quot;, &quot;port&quot; and &quot;user&quot;.</p> <h3><b>join_query()</b></h3>
<p>This method reconstructs the &quot;query&quot; from the query parameters.</p> <h3><b>join_url()</b></h3>
<p>This method reconstructs the complete URL from its constituent parts.</p> <h3><b>split_authority()</b></h3>
<p>This method splits the &quot;authority&quot; into &quot;host&quot;, &quot;port&quot; and &quot;user&quot;.</p> <h3><b>split_query()</b></h3>
<p>This method splits the &quot;query&quot; string into query parameters.</p> <h3><b>dump()</b></h3>
<p>Return a text representation of the structure of the URL object, for debugging purposes.</p> <h2>EXPORTABLE SUBROUTINES</h2> <h3>URL($url)</h3>
<p>This constructor function can be used to create a new URL. If the argument is already a &quot;Badger::URL&quot; object then it is copied to create a new object. Otherwise a new &quot;Badger::URL&quot; object is created from scratch.</p>

<pre>    use Badger::URL 'URL';
    my $url1 = URL('http://example.com/foo');
    my $url2 = URL($url1);
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2010 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>URI</p>
