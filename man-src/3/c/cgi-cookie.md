---
title: "CGI::Cookie(3)"
name: "cgi-cookie"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-cookie/"
description: "CGI::Cookie – Interface to HTTP Cookies"
---

<p>CGI::Cookie – Interface to HTTP Cookies</p> <h2>SYNOPSIS</h2>
<pre><code>    use CGI qw/:standard/;
    use CGI::Cookie;
    # Create new cookies and send them
    $cookie1 = CGI::Cookie-&gt;new(-name=&gt;'ID',-value=&gt;123456);
    $cookie2 = CGI::Cookie-&gt;new(-name=&gt;'preferences',
                               -value=&gt;{ font =&gt; Helvetica,
                                         size =&gt; 12 } 
                               );
    print header(-cookie=&gt;[$cookie1,$cookie2]);
    # fetch existing cookies
    %cookies = CGI::Cookie-&gt;fetch;
    $id = $cookies{'ID'}-&gt;value;
    # create cookies returned from an external source
    %cookies = CGI::Cookie-&gt;parse($ENV{COOKIE});</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Cookie is an interface to HTTP/1.1 cookies, a mechanism that allows Web servers to store persistent information on the browser's side of the connection. Although CGI::Cookie is intended to be used in conjunction with CGI.pm (and is in fact used by it internally), you can use this module independently.</p>
<p>For full information on cookies see</p>

<pre>    https://tools.ietf.org/html/rfc6265
</pre> <h2>USING CGI::Cookie</h2>
<p>CGI::Cookie is object oriented. Each cookie object has a name and a value. The name is any scalar value. The value is any scalar or array value (associative arrays are also allowed). Cookies also have several optional attributes, including:</p>
<dl> 
<dt><b>1. expiration date</b></dt> 
<dd>The expiration date tells the browser how long to hang on to the cookie. If the cookie specifies an expiration date in the future, the browser will store the cookie information in a disk file and return it to the server every time the user reconnects (until the expiration date is reached). If the cookie species an expiration date in the past, the browser will remove the cookie from the disk file. If the expiration date is not specified, the cookie will persist only until the user quits the browser.</dd> 
<dt><b>2. domain</b></dt> 
<dd>This is a partial or complete domain name for which the cookie is valid. The browser will return the cookie to any host that matches the partial domain name. For example, if you specify a domain name of &quot;.capricorn.com&quot;, then the browser will return the cookie to Web servers running on any of the machines &quot;www.capricorn.com&quot;, &quot;ftp.capricorn.com&quot;, &quot;feckless.capricorn.com&quot;, etc. Domain names must contain at least two periods to prevent attempts to match on top level domains like &quot;.edu&quot;. If no domain is specified, then the browser will only return the cookie to servers on the host the cookie originated from.</dd> 
<dt><b>3. path</b></dt> 
<dd>If you provide a cookie path attribute, the browser will check it against your script's URL before returning the cookie. For example, if you specify the path &quot;/cgi-bin&quot;, then the cookie will be returned to each of the scripts &quot;/cgi-bin/tally.pl&quot;, &quot;/cgi-bin/order.pl&quot;, and &quot;/cgi-bin/customer_service/complain.pl&quot;, but not to the script &quot;/cgi-private/site_admin.pl&quot;. By default, the path is set to &quot;/&quot;, so that all scripts at your site will receive the cookie.</dd> 
<dt><b>4. secure flag</b></dt> 
<dd>If the &quot;secure&quot; attribute is set, the cookie will only be sent to your script if the CGI request is occurring on a secure channel, such as SSL.</dd> 
<dt><b>5. httponly flag</b></dt> 
<dd>If the &quot;httponly&quot; attribute is set, the cookie will only be accessible through HTTP Requests. This cookie will be inaccessible via JavaScript (to prevent XSS attacks). <p>This feature is supported by nearly all modern browsers.</p> <p>See these URLs for more information:</p>  <pre>    http://msdn.microsoft.com/en-us/library/ms533046.aspx
    http://www.browserscope.org/?category=security&amp;v=top
    </pre> </dd> 
<dt><b>6. samesite flag</b></dt> 
<dd>Allowed settings are &quot;Strict&quot;, &quot;Lax&quot; and &quot;None&quot;. <p>As of June 2016, support is limited to recent releases of Chrome and Opera.</p> <p>&lt;https://tools.ietf.org/html/draft-west-first-party-cookies-07&gt;</p> </dd> 
<dt><b>7. priority flag</b></dt> 
<dd>Allowed settings are &quot;Low&quot;, &quot;Medium&quot; and &quot;High&quot;. <p>Support is limited to recent releases of Chrome.</p> </dd>
</dl> <h3>Creating New Cookies</h3>
<pre>        my $c = CGI::Cookie-&gt;new(-name    =&gt;  'foo',
                             -value   =&gt;  'bar',
                             -expires =&gt;  '+3M',
                           '-max-age' =&gt;  '+3M',
                             -domain  =&gt;  '.capricorn.com',
                             -path    =&gt;  '/cgi-bin/database',
                             -secure  =&gt;  1,
                             -samesite=&gt;  &quot;Lax&quot;,
                             -priority=&gt;  &quot;High&quot;,
                            );
</pre>
<p>Create cookies from scratch with the <b>new</b> method. The <b>-name</b> and <b>-value</b> parameters are required. The name must be a scalar value. The value can be a scalar, an array reference, or a hash reference. (At some point in the future cookies will support one of the Perl object serialization protocols for full generality).</p>
<p><b>-expires</b> accepts any of the relative or absolute date formats recognized by CGI.pm, for example &quot;+3M&quot; for three months in the future. See CGI.pm's documentation for details.</p>
<p><b>-max-age</b> accepts the same data formats as <b>-expires</b>, but sets a relative value instead of an absolute like <b>-expires</b>. This is intended to be more secure since a clock could be changed to fake an absolute time. In practice, as of 2011, &quot;-max-age&quot; still does not enjoy the widespread support that &quot;-expires&quot; has. You can set both, and browsers that support &quot;-max-age&quot; should ignore the &quot;Expires&quot; header. The drawback to this approach is the bit of bandwidth for sending an extra header on each cookie.</p>
<p><b>-domain</b> points to a domain name or to a fully qualified host name. If not specified, the cookie will be returned only to the Web server that created it.</p>
<p><b>-path</b> points to a partial URL on the current server. The cookie will be returned to all URLs beginning with the specified path. If not specified, it defaults to '/', which returns the cookie to all pages at your site.</p>
<p><b>-secure</b> if set to a true value instructs the browser to return the cookie only when a cryptographic protocol is in use.</p>
<p><b>-httponly</b> if set to a true value, the cookie will not be accessible via JavaScript.</p>
<p><b>-samesite</b> may be &quot;Lax&quot;, &quot;Strict&quot;, or &quot;None&quot; and is an evolving part of the standards for cookies. Please refer to current documentation regarding it.</p>
<p>For compatibility with Apache::Cookie, you may optionally pass in a mod_perl request object as the first argument to new(). It will simply be ignored:</p>

<pre>  my $c = CGI::Cookie-&gt;new($r,
                          -name    =&gt;  'foo',
                          -value   =&gt;  ['bar','baz']);
</pre> <h3>Sending the Cookie to the Browser</h3>
<p>The simplest way to send a cookie to the browser is by calling the <b>bake()</b> method:</p>

<pre>  $c-&gt;bake;
</pre>
<p>This will print the Set-Cookie HTTP header to STDOUT using CGI.pm. CGI.pm will be loaded for this purpose if it is not already. Otherwise CGI.pm is not required or used by this module.</p>
<p>Under mod_perl, pass in an Apache request object:</p>

<pre>  $c-&gt;bake($r);
</pre>
<p>If you want to set the cookie yourself, Within a CGI script you can send a cookie to the browser by creating one or more Set-Cookie: fields in the HTTP header. Here is a typical sequence:</p>

<pre>  my $c = CGI::Cookie-&gt;new(-name    =&gt;  'foo',
                          -value   =&gt;  ['bar','baz'],
                          -expires =&gt;  '+3M');
  print &quot;Set-Cookie: $c\n&quot;;
  print &quot;Content-Type: text/html\n\n&quot;;
</pre>
<p>To send more than one cookie, create several Set-Cookie: fields.</p>
<p>If you are using CGI.pm, you send cookies by providing a -cookie argument to the <b>header()</b> method:</p>

<pre>  print header(-cookie=&gt;$c);
</pre>
<p>Mod_perl users can set cookies using the request object's <b>header_out()</b> method:</p>

<pre>  $r-&gt;err_headers_out-&gt;add('Set-Cookie' =&gt; $c);
</pre>
<p>Internally, Cookie overloads the &quot;&quot; operator to call its <b>as_string()</b> method when incorporated into the HTTP header. <b>as_string()</b> turns the Cookie's internal representation into an RFC-compliant text representation. You may call <b>as_string()</b> yourself if you prefer:</p>

<pre>  print &quot;Set-Cookie: &quot;,$c-&gt;as_string,&quot;\n&quot;;
</pre> <h3>Recovering Previous Cookies</h3>
<pre>        %cookies = CGI::Cookie-&gt;fetch;
</pre>
<p><b>fetch</b> returns an associative array consisting of all cookies returned by the browser. The keys of the array are the cookie names. You can iterate through the cookies this way:</p>

<pre>        %cookies = CGI::Cookie-&gt;fetch;
        for (keys %cookies) {
           do_something($cookies{$_});
        }
</pre>
<p>In a scalar context, <b>fetch()</b> returns a hash reference, which may be more efficient if you are manipulating multiple cookies.</p>
<p>CGI.pm uses the URL escaping methods to save and restore reserved characters in its cookies. If you are trying to retrieve a cookie set by a foreign server, this escaping method may trip you up. Use <b>raw_fetch()</b> instead, which has the same semantics as <b>fetch()</b>, but performs no unescaping.</p>
<p>You may also retrieve cookies that were stored in some external form using the <b>parse()</b> class method:</p>

<pre>       $COOKIES = `cat /usr/tmp/Cookie_stash`;
       %cookies = CGI::Cookie-&gt;parse($COOKIES);
</pre>
<p>If you are in a mod_perl environment, you can save some overhead by passing the request object to <b>fetch()</b> like this:</p>

<pre>   CGI::Cookie-&gt;fetch($r);
</pre>
<p>If the value passed to <b>parse()</b> is undefined, an empty array will returned in list context, and an empty hashref will be returned in scalar context.</p> <h3>Manipulating Cookies</h3>
<p>Cookie objects have a series of accessor methods to get and set cookie attributes. Each accessor has a similar syntax. Called without arguments, the accessor returns the current value of the attribute. Called with an argument, the accessor changes the attribute and returns its new value.</p>
<dl> 
<dt><b>name()</b></dt> 
<dd>Get or set the cookie's name. Example:  <pre>        $name = $c-&gt;name;
        $new_name = $c-&gt;name('fred');
    </pre> </dd> 
<dt><b>value()</b></dt> 
<dd>Get or set the cookie's value. Example:  <pre>        $value = $c-&gt;value;
        @new_value = $c-&gt;value(['a','b','c','d']);
    </pre> <p><b>value()</b> is context sensitive. In a list context it will return the current value of the cookie as an array. In a scalar context it will return the <b>first</b> value of a multivalued cookie.</p> </dd> 
<dt><b>domain()</b></dt> 
<dd>Get or set the cookie's domain.</dd> 
<dt><b>path()</b></dt> 
<dd>Get or set the cookie's path.</dd> 
<dt><b>expires()</b></dt> 
<dd>Get or set the cookie's expiration time.</dd> 
<dt><b>max_age()</b></dt> 
<dd>Get or set the cookie's max_age value.</dd>
</dl> <h2>AUTHOR INFORMATION</h2>
<p>The CGI.pm distribution is copyright 1995-2007, Lincoln D. Stein. It is distributed under the Artistic License 2.0. It is currently maintained by Lee Johnson with help from many contributors.</p>
<p>Address bug reports and comments to: https://github.com/leejo/CGI.pm/issues</p>
<p>The original bug tracker can be found at: https://rt.cpan.org/Public/Dist/Display.html?Queue=CGI.pm</p>
<p>When sending bug reports, please provide the version of CGI.pm, the version of Perl, the name and version of your Web server, and the name and version of the operating system you are using. If the problem is even remotely browser dependent, please provide information about the affected browsers as well.</p> <h2>BUGS</h2>
<p>This section intentionally left blank.</p> <h2>SEE ALSO</h2>
<p>CGI::Carp, CGI</p>
<p>RFC 2109 &lt;http://www.ietf.org/rfc/rfc2109.txt&gt;, RFC 2695 &lt;http://www.ietf.org/rfc/rfc2965.txt&gt;</p>
