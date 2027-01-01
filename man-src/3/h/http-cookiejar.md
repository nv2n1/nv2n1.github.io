---
title: "HTTP::CookieJar(3)"
name: "http-cookiejar"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-cookiejar/"
description: "HTTP::CookieJar – A minimalist HTTP user agent cookie jar"
---

<p>HTTP::CookieJar – A minimalist HTTP user agent cookie jar</p> <h2>VERSION</h2>
<p>version 0.014</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::CookieJar;
  my $jar = HTTP::CookieJar-&gt;new;
  # add cookie received from a request
  $jar-&gt;add( "http://www.example.com/", "CUSTOMER=WILE_E_COYOTE; Path=/; Domain=example.com" );
  # extract cookie header for a given request
  my $cookie = $jar-&gt;cookie_header( "http://www.example.com/" );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a minimalist HTTP user agent cookie jar in conformance with RFC 6265 &lt;http://tools.ietf.org/html/rfc6265&gt;.</p>
<p>Unlike the commonly used HTTP::Cookies module, this module does not require use of HTTP::Request and HTTP::Response objects. An LWP-compatible adapter is available as HTTP::CookieJar::LWP.</p> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre>    my $jar = HTTP::CookieJar-&gt;new;
</pre>
<p>Return a new, empty cookie jar</p> <h2>METHODS</h2> <h3>add</h3>
<pre>    $jar-&gt;add(
        &quot;http://www.example.com/&quot;, &quot;lang=en-US; Path=/; Domain=example.com&quot;
    );
</pre>
<p>Given a request URL and a &quot;Set-Cookie&quot; header string, attempts to adds the cookie to the jar. If the cookie is expired, instead it deletes any matching cookie from the jar. A &quot;Max-Age&quot; attribute will be converted to an absolute &quot;Expires&quot; attribute.</p>
<p>It will throw an exception if the request URL is missing or invalid. Returns true if successful cookie processing or undef/empty-list on failure.</p> <h3>clear</h3>
<pre>    $jar-&gt;clear
</pre>
<p>Empties the cookie jar.</p> <h3>cookies_for</h3>
<pre>    my @cookies = $jar-&gt;cookies_for(&quot;http://www.example.com/foo/bar&quot;);
</pre>
<p>Given a request URL, returns a list of hash references representing cookies that should be sent. The hash references are copies -- changing values will not change the cookies in the jar.</p>
<p>Cookies set &quot;secure&quot; will only be returned if the request scheme is &quot;https&quot;. Expired cookies will not be returned.</p>
<p>Keys of a cookie hash reference might include:</p>
<ul> <li>name -- the name of the cookie</li> <li>value -- the value of the cookie</li> <li>domain -- the domain name to which the cookie applies</li> <li>path -- the path to which the cookie applies</li> <li>expires -- if present, when the cookie expires in epoch seconds</li> <li>secure -- if present, the cookie was set &quot;Secure&quot;</li> <li>httponly -- if present, the cookie was set &quot;HttpOnly&quot;</li> <li>hostonly -- if present, the cookie may only be used with the domain as a host</li> <li>creation_time -- epoch time when the cookie was first stored</li> <li>last_access_time -- epoch time when the cookie was last accessed (i.e. &quot;now&quot;)</li>
</ul>
<p>Keep in mind that &quot;httponly&quot; means it should only be used in requests and not made available via Javascript, etc. This is pretty meaningless for Perl user agents.</p>
<p>Generally, user agents should use the &quot;cookie_header&quot; method instead.</p>
<p>It will throw an exception if the request URL is missing or invalid.</p> <h3>cookie_header</h3>
<pre>    my $header = $jar-&gt;cookie_header(&quot;http://www.example.com/foo/bar&quot;);
</pre>
<p>Given a request URL, returns a correctly-formatted string with all relevant cookies for the request. This string is ready to be used in a &quot;Cookie&quot; header in an HTTP request. E.g.:</p>

<pre>    SID=31d4d96e407aad42; lang=en-US
</pre>
<p>It follows the same exclusion rules as &quot;cookies_for&quot;.</p>
<p>If the request is invalid or no cookies apply, it will return an empty string.</p> <h3>dump_cookies</h3>
<pre>    my @list = $jar-&gt;dump_cookies;
    my @list = $jar-&gt;dump_cookies( { persistent =&gt; 1 } );
</pre>
<p>Returns a list of raw cookies in string form. The strings resemble what would be received from &quot;Set-Cookie&quot; headers, but with additional internal fields. The list is only intended for use with &quot;load_cookies&quot; to allow cookie jar persistence.</p>
<p>If a hash reference with a true &quot;persistent&quot; key is given as an argument, cookies without an &quot;Expires&quot; time (i.e. &quot;session cookies&quot;) will be omitted.</p>
<p>Here is a trivial example of saving a cookie jar file with Path::Tiny:</p>

<pre>    path(&quot;jar.txt&quot;)-&gt;spew( join &quot;\n&quot;, $jar-&gt;dump_cookies );
</pre> <h3>load_cookies</h3>
<pre>    $jar-&gt;load_cookies( @cookies );
</pre>
<p>Given a list of cookie strings from &quot;dump_cookies&quot;, it adds them to the cookie jar. Cookies added in this way will supersede any existing cookies with similar domain, path and name.</p>
<p>It returns the jar object for convenience when loading a new object:</p>

<pre>    my $jar = HTTP::CookieJar-&gt;new-&gt;load_cookies( @cookies );
</pre>
<p>Here is a trivial example of loading a cookie jar file with Path::Tiny:</p>

<pre>    my $jar = HTTP::CookieJar-&gt;new-&gt;load_cookies(
        path(&quot;jar.txt&quot;)-&gt;lines
    );
</pre> <h2>LIMITATIONS AND CAVEATS</h2> <h3>RFC 6265 vs prior standards</h3>
<p>This modules adheres as closely as possible to the user-agent rules of RFC 6265. Therefore, it does not handle nor generate &quot;Set-Cookie2&quot; and &quot;Cookie2&quot; headers, implement &quot;.local&quot; suffixes, or do path/domain matching in accord with prior RFC's.</p> <h3>Internationalized domain names</h3>
<p>Internationalized domain names given in requests must be properly encoded in ASCII form.</p> <h3>Public suffixes</h3>
<p>If Mozilla::PublicSuffix is installed, cookie domains will be checked against the public suffix list. Public suffix cookies are only allowed as host-only cookies.</p> <h3>Third-party cookies</h3>
<p>According to RFC 6265, a cookie may be accepted only if has no &quot;Domain&quot; attribute (in which case it is &quot;host-only&quot;) or if the &quot;Domain&quot; attribute is a suffix of the request URL. This effectively prohibits Site A from setting a cookie for unrelated Site B, which is one potential third-party cookie vector.</p> <h2>SEE ALSO</h2>
<ul> <li>HTTP::Cookies</li> <li>Mojo::UserAgent::CookieJar</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/HTTP-CookieJar/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/HTTP-CookieJar&gt;</p>

<pre>  git clone https://github.com/dagolden/HTTP-CookieJar.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Dan Book &lt;grinnz@grinnz.com&gt;</li> <li>David Golden &lt;xdg@xdg.me&gt;</li> <li>jvolkening &lt;jdv@base2bio.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
