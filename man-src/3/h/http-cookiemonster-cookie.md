---
title: "HTTP::CookieMonster::Cookie(3)"
name: "http-cookiemonster-cookie"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-cookiemonster-cookie/"
description: "HTTP::CookieMonster::Cookie – Cookie representation used by HTTP::CookieMonster"
---

<p>HTTP::CookieMonster::Cookie – Cookie representation used by HTTP::CookieMonster</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::CookieMonster::Cookie;
    my $cookie = HTTP::CookieMonster::Cookie-&gt;new(
        key       =&gt; 'cookie-name',
        val       =&gt; 'cookie-val',
        path      =&gt; '/',
        domain    =&gt; '.somedomain.org',
        path_spec =&gt; 1,
        secure    =&gt; 0,
        expires   =&gt; 1376081877
    );
    use WWW::Mechanize;
    use HTTP::CookieMonster;
    my $mech = WWW::Mechanize-&gt;new;
    my $monster = HTTP::CookieMonster-&gt;new( cookie_jar =&gt; $mech-&gt;cookie_jar );
    $monster-&gt;set_cookie( $cookie );
    $mech-&gt;get('https://example.com');    # passes $cookie in request</code></pre><h2>DESCRIPTION</h2>
<p>This module is intended to be used by HTTP::CookieMonster to represent cookies found in an HTTP::Cookies cookie_jar. To keep things familiar, I have chosen method names which reflect the positional parameter names laid out in the $cookie_jar-&gt;scan( \&amp;callback ) documentation.</p>
<p>Not being intimately familiar with the HTTP cookie spec, I haven't forced validation or default values on any attributes, so please be aware that the burden is on the user to provide &quot;correct&quot; data if you are using this module directly.</p>
<p>I have provided some sample values below. To get a better idea of what is required, try visiting a few sites and dumping their cookies.</p>

<pre>    use Data::Printer;
    my $mech = WWW::Mechanize-&gt;new;
    $mech-&gt;get( 'http://www.google.ca' );
    my $monster = HTTP::CookieMonster-&gt;new( cookie_jar =&gt; $mech-&gt;cookie_jar );
    p $monster-&gt;all_cookies;
</pre> <h3>version</h3>
<pre>    $cookie-&gt;version( 0 );
</pre> <h3>key</h3>
<p>The name of the cookie.</p>

<pre>    $cookie-&gt;key( &quot;session_id&quot; );
</pre> <h3>val</h3>
<p>The value of the cookie.</p>

<pre>    $cookie-&gt;val( &quot;random_stuff&quot; );
</pre>
<p>If you are creating a new cookie, you should escape the value first.</p>

<pre>    use URI::Escape qw( uri_escape );
    $cookie-&gt;value( uri_escape( 'random_stuff' ) );
</pre> <h3>path</h3>
<pre>    $cookie-&gt;path( &quot;/&quot; );
</pre> <h3>domain</h3>
<pre>    $cookie-&gt;domain( &quot;.google.ca&quot; );
</pre> <h3>port</h3> <h3>path_spec</h3>
<pre>    $cookie-&gt;path_spec( 1 );
</pre> <h3>secure</h3>
<pre>    $cookie-&gt;secure( 1 );
</pre> <h3>expires</h3>
<pre>    $cookie-&gt;expires( 1407696193 );
</pre> <h3>discard</h3> <h3>hash</h3>
<pre>    $cookie-&gt;hash( { HttpOnly =&gt; undef } );
</pre> <h2>SEE ALSO</h2>
<p>This is mainly useful for creating cookies to be used by LWP::UserAgent and WWW::Mechanize classes. If you need to create cookies to set via headers, have a look at Cookie::Baker.</p> <h2>AUTHOR</h2>
<p>Olaf Alders &lt;olaf@wundercounter.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Olaf Alders.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
