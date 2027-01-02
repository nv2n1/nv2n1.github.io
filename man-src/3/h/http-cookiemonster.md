---
title: "HTTP::CookieMonster(3)"
name: "http-cookiemonster"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-cookiemonster/"
description: "HTTP::CookieMonster – Easy read/write access to your jar of HTTP::Cookies"
---

<p>HTTP::CookieMonster – Easy read/write access to your jar of HTTP::Cookies</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    # Use the functional interface for quick read-only access
    use HTTP::CookieMonster qw( cookies );
    use WWW::Mechanize;
    my $mech = WWW::Mechanize-&gt;new;
    my $url = 'https://www.nytimes.com';
    $mech-&gt;get( $url );
    my @cookies = cookies( $mech-&gt;cookie_jar );
    my $cookie  = cookies( $mech-&gt;cookie_jar, 'RMID' );
    print $cookie-&gt;val;
    # Use the OO interface for read/write access
    use HTTP::CookieMonster;
    my $monster = HTTP::CookieMonster-&gt;new( $mech-&gt;cookie_jar );
    my $cookie = $monster-&gt;get_cookie('RMID');
    print $cookie-&gt;val;
    $cookie-&gt;val('random stuff');
    $monster-&gt;set_cookie( $cookie );
    # now fetch page using mangled cookie
    $mech-&gt;get( $url );</code></pre><h2>DESCRIPTION</h2>
<p>This module was created because messing around with HTTP::Cookies is non-trivial. HTTP::Cookies a very useful module, but using it is not always as easy and clean as it could be. For instance, if you want to find a particular cookie, you can't just ask for it by name. Instead, you have to use a callback:</p>

<pre>    $cookie_jar-&gt;scan( \&amp;callback )
</pre>
<p>The callback will be invoked with 11 positional parameters:</p>

<pre>    0 version
    1 key
    2 val
    3 path
    4 domain
    5 port
    6 path_spec
    7 secure
    8 expires
    9 discard
    10 hash
</pre>
<p>That's a lot to remember and it doesn't make for very readable code.</p>
<p>Now, let's say you want to save or update a cookie. Now you're back to the many positional params yet again:</p>

<pre>    $cookie_jar-&gt;set_cookie( $version, $key, $val, $path, $domain, $port, $path_spec, $secure, $maxage, $discard, \%rest )
</pre>
<p>Also not readable. Unless you have an amazing memory, you may find yourself checking the docs regularly to see if you did, in fact, get all those params in the correct order etc.</p>
<p>HTTP::CookieMonster gives you a simple interface for getting and setting cookies. You can fetch an ARRAY of all your cookies:</p>

<pre>    my @all_cookies = $monster-&gt;all_cookies;
    foreach my $cookie ( @all_cookies ) {
        print $cookie-&gt;key;
        print $cookie-&gt;val;
        print $cookie-&gt;secure;
        print $cookie-&gt;domain;
        # etc
    }
</pre>
<p>Or, if you know for a fact exactly what will be in your cookie jar, you can fetch a cookie by name.</p>

<pre>    my $cookie = $monster-&gt;get_cookie( 'plack_session' );
</pre>
<p>This gives you fast access to a cookie without a callback, iterating over a list etc. It's good for quick hacks and you can dump the cookie quite easily to inspect its contents in a highly readable way:</p>

<pre>    use Data::Printer;
    p $cookie;
</pre>
<p>If you want to mangle the cookie before the next request, that's easy too.</p>

<pre>    $cookie-&gt;val('woohoo');
    $monster-&gt;set_cookie( $cookie );
    $mech-&gt;get( $url );
</pre>
<p>Or, add an entirely new cookie to the jar:</p>

<pre>    use HTTP::CookieMonster::Cookie;
    my $cookie = HTTP::CookieMonster::Cookie-&gt;new(
        key       =&gt; 'cookie-name',
        val       =&gt; 'cookie-val',
        path      =&gt; '/',
        domain    =&gt; '.somedomain.org',
        path_spec =&gt; 1,
        secure    =&gt; 0,
        expires   =&gt; 1376081877
    );
    $monster-&gt;set_cookie( $cookie );
    $mech-&gt;get( $url );
</pre> <h3>new</h3>
<p><b>new()</b> takes just one required parameter, which is cookie_jar, a valid HTTP::Cookies object.</p>

<pre>    my $monster = HTTP::CookieMonster-&gt;new( $mech-&gt;cookie_jar );
</pre> <h3>cookie_jar</h3>
<p>A reader which returns an HTTP::Cookies object.</p> <h3>all_cookies</h3>
<p>Returns an ARRAY of all cookies in the cookie jar, represented as HTTP::CookieMonster::Cookie objects.</p>

<pre>    my @cookies = $monster-&gt;all_cookies;
    foreach my $cookie ( @cookies ) {
        print $cookie-&gt;key;
    }
</pre> <h3>set_cookie( $cookie )</h3>
<p>Sets a cookie and updates the cookie jar. Requires a HTTP::CookieMonster::Cookie object.</p>

<pre>    my $monster = HTTP::CookieMonster-&gt;new( $mech-&gt;cookie_jar );
    my $s = $monster-&gt;get_cookie('session');
    $s-&gt;val('random_string');
    $monster-&gt;set_cookie( $s );
    # You can also add an entirely new cookie to the jar via this method
    use HTTP::CookieMonster::Cookie;
    my $cookie = HTTP::CookieMonster::Cookie-&gt;new(
        key       =&gt; 'cookie-name',
        val       =&gt; 'cookie-val',
        path      =&gt; '/',
        domain    =&gt; '.somedomain.org',
        path_spec =&gt; 1,
        secure    =&gt; 0,
        expires   =&gt; 1376081877
    );
    $monster-&gt;set_cookie( $cookie );
</pre> <h3>delete_cookie( $cookie )</h3>
<p>Deletes a cookie and updates the cookie jar. Requires a HTTP::CookieMonster::Cookie object.</p> <h3>get_cookie( $name )</h3>
<p>Be aware that this method may surprise you by what it returns. When called in scalar context, <b>get_cookie()</b> returns the first cookie which exactly matches the name supplied. In many cases this will be exactly what you want, but that won't always be the case.</p>
<p>If you are spidering multiple web sites with the same UserAgent object, be aware that you'll likely have cookies from multiple sites in your cookie jar. In this case asking for get_cookie('session') in scalar context may not return the cookie which you were expecting. You will be safer calling <b>get_cookie()</b> in list context:</p>

<pre>    $monster = HTTP::CookieMonster-&gt;new( $mech-&gt;cookie_jar );
    # first cookie with this name
    my $first_session = $monster-&gt;get_cookie('session');
    # all cookies with this name
    my @all_sessions  = $monster-&gt;get_cookie('session');
</pre> <h2>FUNCTIONAL/PROCEDURAL INTERFACE</h2> <h3>cookies</h3>
<p>This function will DWIM. Here are some examples:</p>

<pre>    use HTTP::CookieMonster qw( cookies );
    # get all cookies in your jar
    my @cookies = cookies( $mech-&gt;cookie_jar );
    # get all cookies of a certain name/key
    my @session_cookies = cookies( $mech-&gt;cookie_jar, 'session_cookie_name' );
    # get the first cookie of a certain name/key
    my $first_session_cookie = cookies( $mech-&gt;cookie_jar, 'session_cookie_name' );
</pre> <h2>AUTHOR</h2>
<p>Olaf Alders &lt;olaf@wundercounter.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Olaf Alders.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
