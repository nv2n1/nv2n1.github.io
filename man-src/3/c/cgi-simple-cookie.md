---
title: "CGI::Simple::Cookie(3)"
name: "cgi-simple-cookie"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-simple-cookie/"
description: "CGI::Simple::Cookie – Interface to HTTP cookies"
---

<p>CGI::Simple::Cookie – Interface to HTTP cookies</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI::Simple::Standard qw(header);
    use CGI::Simple::Cookie;
    # Create new cookies and send them
    $cookie1 = CGI::Simple::Cookie-&gt;new( -name=&gt;'ID', -value=&gt;123456 );
    $cookie2 = CGI::Simple::Cookie-&gt;new( -name=&gt;'preferences',
                                        -value=&gt;{ font =&gt; Helvetica,
                                                  size =&gt; 12 }
                                      );
    print header( -cookie=&gt;[$cookie1,$cookie2] );
    # fetch existing cookies
    %cookies = CGI::Simple::Cookie-&gt;fetch;
    $id = $cookies{'ID'}-&gt;value;
    # create cookies returned from an external source
    %cookies = CGI::Simple::Cookie-&gt;parse($ENV{COOKIE});</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Simple::Cookie is an interface to HTTP/1.1 cookies, a mechanism that allows Web servers to store persistent information on the browser's side of the connection. Although CGI::Simple::Cookie is intended to be used in conjunction with CGI::Simple (and is in fact used by it internally), you can use this module independently.</p>
<p>For full information on cookies see:</p>

<pre>    http://tools.ietf.org/html/rfc2109
    http://tools.ietf.org/html/rfc2965
    https://dcthetall.github.io/CHIPS-spec/draft-cutler-httpbis-partitioned-cookies.html
</pre> <h2>USING CGI::Simple::Cookie</h2>
<p>CGI::Simple::Cookie is object oriented. Each cookie object has a name and a value. The name is any scalar value. The value is any scalar or array value (associative arrays are also allowed). Cookies also have several optional attributes, including:</p>
<dl> 
<dt><b>1. expiration date</b></dt> 
<dd>The expiration date tells the browser how long to hang on to the cookie. If the cookie specifies an expiration date in the future, the browser will store the cookie information in a disk file and return it to the server every time the user reconnects (until the expiration date is reached). If the cookie species an expiration date in the past, the browser will remove the cookie from the disk file. If the expiration date is not specified, the cookie will persist only until the user quits the browser.</dd> 
<dt><b>2. domain</b></dt> 
<dd>This is a partial or complete domain name for which the cookie is valid. The browser will return the cookie to any host that matches the partial domain name. For example, if you specify a domain name of &quot;.capricorn.com&quot;, then the browser will return the cookie to web servers running on any of the machines &quot;www.capricorn.com&quot;, &quot;ftp.capricorn.com&quot;, &quot;feckless.capricorn.com&quot;, etc. Domain names must contain at least two periods to prevent attempts to match on top level domains like &quot;.edu&quot;. If no domain is specified, then the browser will only return the cookie to servers on the host the cookie originated from.</dd> 
<dt><b>3. path</b></dt> 
<dd>If you provide a cookie path attribute, the browser will check it against your script's URL before returning the cookie. For example, if you specify the path &quot;/cgi-bin&quot;, then the cookie will be returned to each of the scripts &quot;/cgi-bin/tally.pl&quot;, &quot;/cgi-bin/order.pl&quot;, and &quot;/cgi-bin/customer_service/complain.pl&quot;, but not to the script &quot;/cgi-private/site_admin.pl&quot;. By default, the path is set to &quot;/&quot;, so that all scripts at your site will receive the cookie.</dd> 
<dt><b>4. secure flag</b></dt> 
<dd>If the &quot;secure&quot; attribute is set, the cookie will only be sent to your script if the CGI request is occurring on a secure channel, such as SSL.</dd> 
<dt><b>5. HttpOnly flag</b></dt> 
<dd>If the &quot;httponly&quot; attribute is set, the cookie will only be accessible through HTTP Requests. This cookie will be inaccessible via JavaScript (to prevent XSS attacks). <p>See this URL for more information including supported browsers:</p> <p>&lt;http://www.owasp.org/index.php/HTTPOnly&gt;</p> </dd> 
<dt><b>6. samesite flag</b></dt> 
<dd>Allowed settings are &quot;Strict&quot;, &quot;Lax&quot; and &quot;None&quot;. <p>As of April 2018, support is limited mostly to recent releases of Chrome and Opera.</p> <p>&lt;https://tools.ietf.org/html/draft-west-first-party-cookies-07&gt;</p> </dd> 
<dt><b>7. priority flag</b></dt> 
<dd>This attribute allows servers to specify a retention priority for HTTP cookies that will be respected by user agents during cookie eviction. <p>Allowed settings are &quot;Low&quot;, &quot;Medium&quot; and &quot;High&quot;.</p> </dd> 
<dt><b>8. partitioned flag</b></dt> 
<dd>If the &quot;partitioned&quot; attribute is set, the cookie is restricted to the contexts in which a cookie is available to only those whose top-level document is same-site with the top-level document that initiated the request that created the cookie. <p>&lt;https://dcthetall.github.io/CHIPS-spec/draft-cutler-httpbis-partitioned-cookies.html&gt;</p> </dd>
</dl> <h3>Creating New Cookies</h3>
<pre>    $c = CGI::Simple::Cookie-&gt;new( -name    =&gt;  'foo',
                                  -value    =&gt;  'bar',
                                  -expires  =&gt;  '+3M',
                                  -max-age  =&gt;  '+3M',
                                  -domain   =&gt;  '.capricorn.com',
                                  -path     =&gt;  '/cgi-bin/database',
                                  -secure   =&gt;  1,
                                  -samesite =&gt;  'Lax',
                                );
</pre>
<p>Create cookies from scratch with the <b>new</b> method. The <b>-name</b> and <b>-value</b> parameters are required. The name must be a scalar value. The value can be a scalar, an array reference, or a hash reference. (At some point in the future cookies will support one of the Perl object serialization protocols for full generality).</p>
<p><b>-expires</b> accepts any of the relative or absolute date formats recognized by CGI::Simple, for example &quot;+3M&quot; for three months in the future. See CGI::Simple's documentation for details.</p>
<p><b>-max-age</b> accepts the same data formats as <b>-expires</b>, but sets a relative value instead of an absolute like <b>-expires</b>. This is intended to be more secure since a clock could be changed to fake an absolute time. In practice, as of 2011, &quot;-max-age&quot; still does not enjoy the widespread support that &quot;-expires&quot; has. You can set both, and browsers that support &quot;-max-age&quot; should ignore the &quot;Expires&quot; header. The drawback to this approach is the bit of bandwidth for sending an extra header on each cookie.</p>
<p><b>-domain</b> points to a domain name or to a fully qualified host name. If not specified, the cookie will be returned only to the Web server that created it.</p>
<p><b>-path</b> points to a partial URL on the current server. The cookie will be returned to all URLs beginning with the specified path. If not specified, it defaults to '/', which returns the cookie to all pages at your site.</p>
<p><b>-secure</b> if set to a true value instructs the browser to return the cookie only when a cryptographic protocol is in use.</p>
<p><b>-httponly</b> if set to a true value, the cookie will not be accessible via JavaScript.</p>
<p><b>-samesite</b> may be &quot;Lax&quot;, &quot;Strict&quot; or &quot;None&quot; and is an evolving part of the standards for cookies. Please refer to current documentation regarding it.</p> <h3>Sending the Cookie to the Browser</h3>
<p>Within a CGI script you can send a cookie to the browser by creating one or more Set-Cookie: fields in the HTTP header. Here is a typical sequence:</p>

<pre>    $c = CGI::Simple::Cookie-&gt;new( -name    =&gt;  'foo',
                                   -value   =&gt;  ['bar','baz'],
                                   -expires =&gt;  '+3M'
                                  );
    print &quot;Set-Cookie: $c\n&quot;;
    print &quot;Content-Type: text/html\n\n&quot;;
</pre>
<p>To send more than one cookie, create several Set-Cookie: fields. Alternatively, you may concatenate the cookies together with &quot;; &quot; and send them in one field.</p>
<p>If you are using CGI::Simple, you send cookies by providing a -cookie argument to the <b>header()</b> method:</p>

<pre>  print header( -cookie=&gt;$c );
</pre>
<p>Mod_perl users can set cookies using the request object's <b>header_out()</b> method:</p>

<pre>  $r-&gt;header_out('Set-Cookie',$c);
</pre>
<p>Internally, Cookie overloads the &quot;&quot; operator to call its <b>as_string()</b> method when incorporated into the HTTP header. <b>as_string()</b> turns the Cookie's internal representation into an RFC-compliant text representation. You may call <b>as_string()</b> yourself if you prefer:</p>

<pre>    print &quot;Set-Cookie: &quot;,$c-&gt;as_string,&quot;\n&quot;;
</pre> <h3>Recovering Previous Cookies</h3>
<pre>    %cookies = CGI::Simple::Cookie-&gt;fetch;
</pre>
<p><b>fetch</b> returns an associative array consisting of all cookies returned by the browser. The keys of the array are the cookie names. You can iterate through the cookies this way:</p>

<pre>    %cookies = CGI::Simple::Cookie-&gt;fetch;
    foreach (keys %cookies) {
        do_something($cookies{$_});
    }
</pre>
<p>In a scalar context, <b>fetch()</b> returns a hash reference, which may be more efficient if you are manipulating multiple cookies.</p>
<p>CGI::Simple uses the URL escaping methods to save and restore reserved characters in its cookies. If you are trying to retrieve a cookie set by a foreign server, this escaping method may trip you up. Use <b>raw_fetch()</b> instead, which has the same semantics as <b>fetch()</b>, but performs no unescaping.</p>
<p>You may also retrieve cookies that were stored in some external form using the <b>parse()</b> class method:</p>

<pre>       $COOKIES = `cat /usr/tmp/Cookie_stash`;
       %cookies = CGI::Simple::Cookie-&gt;parse($COOKIES);
</pre> <h3>Manipulating Cookies</h3>
<p>Cookie objects have a series of accessor methods to get and set cookie attributes. Each accessor has a similar syntax. Called without arguments, the accessor returns the current value of the attribute. Called with an argument, the accessor changes the attribute and returns its new value.</p>
<dl> 
<dt><b>name()</b></dt> 
<dd>Get or set the cookie's name. Example:  <pre>    $name = $c-&gt;name;
    $new_name = $c-&gt;name('fred');
    </pre> </dd> 
<dt><b>value()</b></dt> 
<dd>Get or set the cookie's value. Example:  <pre>    $value = $c-&gt;value;
    @new_value = $c-&gt;value(['a','b','c','d']);
    </pre> <p><b>value()</b> is context sensitive. In a list context it will return the current value of the cookie as an array. In a scalar context it will return the <b>first</b> value of a multivalued cookie.</p> </dd> 
<dt><b>domain()</b></dt> 
<dd>Get or set the cookie's domain.</dd> 
<dt><b>path()</b></dt> 
<dd>Get or set the cookie's path.</dd> 
<dt><b>expires()</b></dt> 
<dd>Get or set the cookie's expiration time.</dd> 
<dt><b>max_age()</b></dt> 
<dd>Get or set the cookie's maximum age.</dd> 
<dt><b>secure()</b></dt> 
<dd>Get or set the cookie's secure flag.</dd> 
<dt><b>httponly()</b></dt> 
<dd>Get or set the cookie's HttpOnly flag.</dd> 
<dt><b>samesite()</b></dt> 
<dd>Get or set the cookie's samesite value.</dd> 
<dt><b>priority()</b></dt> 
<dd>Get or set the cookie's priority value.</dd> 
<dt><b>partitioned()</b></dt> 
<dd>Get or set the cookies partitioned flag.</dd>
</dl> <h2>AUTHOR INFORMATION</h2>
<p>Original version copyright 1997-1998, Lincoln D. Stein. All rights reserved. Originally copyright 2001 Dr James Freeman &lt;jfreeman@tassie.net.au&gt; This release by Andy Armstrong &lt;andy@hexten.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Address bug reports and comments to: andy@hexten.net</p> <h2>BUGS</h2>
<p>This section intentionally left blank :-)</p> <h2>SEE ALSO</h2>
<p>CGI::Carp, CGI::Simple</p>
