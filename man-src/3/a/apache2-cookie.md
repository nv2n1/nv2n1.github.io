---
title: "Apache2::Cookie(3)"
name: "apache2-cookie"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-cookie/"
description: "Apache2::Cookie, Apache2::Cookie::Jar – HTTP Cookies Class"
---

<p>Apache2::Cookie, Apache2::Cookie::Jar – HTTP Cookies Class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Apache2::Cookie;
    $j = Apache2::Cookie::Jar-&gt;new($r);
    $c_in = $j-&gt;cookies("foo");         # get cookie from request headers
    $c_out = Apache2::Cookie-&gt;new($r,
                                  -name  =&gt; "mycookie",
                                  -value =&gt; $c_in-&gt;name );
    $c_out-&gt;path("/bar");               # set path to "/bar"
    $c_out-&gt;bake($r);                   # send cookie in response headers</code></pre><h2>DESCRIPTION</h2>
<p>The Apache2::Cookie module is based on the original 1.X versions, which mimic the CGI::Cookie API. The current version of this module includes several packages and methods which are patterned after Apache2::Request, yet remain largely backwards-compatible with the original 1.X API (see the &quot;PORTING from 1.X&quot; section below for known issues).</p>
<p>This manpage documents the Apache2::Cookie and Apache2::Cookie::Jar packages.</p> <h2>Apache2::Cookie::Jar</h2>
<p>This class collects Apache2::Cookie objects into a lookup table. It plays the same role for accessing the incoming cookies as Apache2::Request does for accessing the incoming params and file uploads.</p> <h3>new</h3>
<pre>    Apache2::Cookie::Jar-&gt;new($env)
</pre>
<p>Class method that retrieves the parsed cookie jar from the current environment.</p> <h3>cookies</h3>
<pre>    $jar-&gt;cookies()
    $jar-&gt;cookies($key)
</pre>
<p>Retrieve cookies named $key with from the jar object. In scalar context the first such cookie is returned, and in list context the full list of such cookies are returned.</p>
<p>If the $key argument is omitted, &quot;scalar $jar-&gt;cookies()&quot; will return an APR::Request::Cookie::Table object containing all the cookies in the jar. Modifications to the this object will affect the jar's internal <i>cookies</i> table in &quot;apreq_jar_t&quot;, so their impact will be noticed by all libapreq2 applications during this request.</p>
<p>In list context &quot;$jar-&gt;cookies()&quot; returns the list of names for all the cookies in the jar. The order corresponds to the order in which the cookies appeared in the incoming &quot;Cookie&quot; header.</p>
<p>This method will throw an &quot;APR::Request::Error&quot; object into $@ if the returned value(s) could be unreliable. In particular, note that &quot;scalar $jar-&gt;cookies(&quot;foo&quot;)&quot; will not croak if it can locate the a &quot;foo&quot; cookie within the jar's parsed cookie table, even if the cookie parser has failed (the cookies are parsed in the same order as they appeared in the &quot;Cookie&quot; header). In all other circumstances &quot;cookies&quot; will croak if the parser failed to successfully parse the &quot;Cookie&quot; header.</p>

<pre>    $c = Apache2::Cookie-&gt;new($r, name =&gt; &quot;foo&quot;, value =&gt; 3);
    $j-&gt;cookies-&gt;add($c);
    $cookie = $j-&gt;cookies(&quot;foo&quot;);  # first foo cookie
    @cookies = $j-&gt;cookies(&quot;foo&quot;); # all foo cookies
    @names = $j-&gt;cookies();        # all cookie names
</pre> <h3>status</h3>
<pre>    $jar-&gt;status()
</pre>
<p>Get the <i>APR</i> status code of the cookie parser: APR_SUCCESS on success, error otherwise.</p> <h2>Apache2::Cookie</h2> <h3>new</h3>
<pre>    Apache2::Cookie-&gt;new($env, %args)
</pre>
<p>Just like CGI::Cookie::new, but requires an additional environment argument:</p>

<pre>    $cookie = Apache2::Cookie-&gt;new($r,
                             -name    =&gt;  'foo',
                             -value   =&gt;  'bar',
                             -expires =&gt;  '+3M',
                             -domain  =&gt;  '.capricorn.com',
                             -path    =&gt;  '/cgi-bin/database',
                             -secure  =&gt;  1
                            );
</pre>
<p>The &quot;-value&quot; argument may be either an arrayref, a hashref, or a string. &quot;Apache2::Cookie::freeze&quot; encodes this argument into the cookie's raw value.</p> <h3>freeze</h3>
<pre>    Apache2::Cookie-&gt;freeze($value)
</pre>
<p>Helper function (for &quot;new&quot;) that serializes a new cookie's value in a manner compatible with CGI::Cookie (and Apache2::Cookie 1.X). This class method accepts an arrayref, hashref, or normal perl string in $value.</p>

<pre>    $value = Apache2::Cookie-&gt;freeze([&quot;2+2&quot;, &quot;=4&quot;]);
</pre> <h3>thaw</h3>
<pre>    Apache2::Cookie-&gt;thaw($value)
    $cookie-&gt;thaw()
</pre>
<p>This is the helper method (for &quot;value&quot;) responsible for decoding the raw value of a cookie. An optional argument $value may be used in place of the cookie's raw value. This method can also decode cookie values created using CGI::Cookie or Apache2::Cookie 1.X.</p>

<pre>    print $cookie-&gt;thaw;                    # prints &quot;bar&quot;
    @values = Apache2::Cookie-&gt;thaw($value); # ( &quot;2+2&quot;, &quot;=4&quot; )
</pre> <h3>as_string</h3>
<pre>    $cookie-&gt;as_string()
</pre>
<p>Format the cookie object as a string. The quote-operator for Apache2::Cookie is overloaded to run this method whenever a cookie appears in quotes.</p>

<pre>    ok &quot;$cookie&quot; eq $cookie-&gt;as_string;
</pre> <h3>name</h3>
<pre>    $cookie-&gt;name()
</pre>
<p>Get the name of the cookie.</p> <h3>value</h3>
<pre>    $cookie-&gt;value()
</pre>
<p>Get the (unswizzled) value of the cookie:</p>

<pre>    my $value = $cookie-&gt;value;
    my @values = $cookie-&gt;value;
</pre>
<p>Note: if the cookie's value was created using a &quot;freeze&quot; method, one way to reconstitute the object is by subclassing Apache2::Cookie with a package that provides the associated &quot;thaw&quot; sub:</p>

<pre>    {
        package My::COOKIE;
        @ISA = 'Apache2::Cookie';
        sub thaw { my $val = shift-&gt;raw_value; $val =~ tr/a-z/A-Z/; $val }
    }
    bless $cookie, &quot;My::COOKIE&quot;;
    ok $cookie-&gt;value eq &quot;BAR&quot;;
</pre> <h3>raw_value</h3>
<pre>    $cookie-&gt;raw_value()
</pre>
<p>Gets the raw (opaque) value string as it appears in the incoming &quot;Cookie&quot; header.</p>

<pre>    ok $cookie-&gt;raw_value eq &quot;bar&quot;;
</pre> <h3>bake</h3>
<pre>    $cookie-&gt;bake($r)
</pre>
<p>Adds a <i>Set-Cookie</i> header to the outgoing headers table.</p> <h3>bake2</h3>
<pre>    $cookie-&gt;bake2($r)
</pre>
<p>Adds a <i>Set-Cookie2</i> header to the outgoing headers table.</p> <h3>domain</h3>
<pre>    $cookie-&gt;domain()
    $cookie-&gt;domain($set)
</pre>
<p>Get or set the domain for the cookie:</p>

<pre>    $domain = $cookie-&gt;domain;
    $cookie-&gt;domain(&quot;.cp.net&quot;);
</pre> <h3>path</h3>
<pre>    $cookie-&gt;path()
    $cookie-&gt;path($set)
</pre>
<p>Get or set the path for the cookie:</p>

<pre>    $path = $cookie-&gt;path;
    $cookie-&gt;path(&quot;/&quot;);
</pre> <h3>version</h3>
<pre>    $cookie-&gt;version()
    $cookie-&gt;version($set)
</pre>
<p>Get or set the cookie version for this cookie. Netscape spec cookies have version = 0; RFC-compliant cookies have version = 1.</p>

<pre>    ok $cookie-&gt;version == 0;
    $cookie-&gt;version(1);
    ok $cookie-&gt;version == 1;
</pre> <h3>expires</h3>
<pre>    $cookie-&gt;expires()
    $cookie-&gt;expires($set)
</pre>
<p>Get or set the future expire time for the cookie. When assigning, the new value ($set) should match /^\+?(\d+)([YMDhms]?)$/ $2 qualifies the number in $1 as representing &quot;Y&quot;ears, &quot;M&quot;onths, &quot;D&quot;ays, &quot;h&quot;ours, &quot;m&quot;inutes, or &quot;s&quot;econds (if the qualifier is omitted, the number is interpreted as representing seconds). As a special case, $set = &quot;now&quot; is equivalent to $set = &quot;0&quot;.</p>

<pre>    my $expires = $cookie-&gt;expires;
    $cookie-&gt;expires(&quot;+3h&quot;); # cookie is set to expire in 3 hours
</pre> <h3>secure</h3>
<pre>    $cookie-&gt;secure()
    $cookie-&gt;secure($set)
</pre>
<p>Get or set the secure flag for the cookie:</p>

<pre>    $cookie-&gt;secure(1);
    $is_secure = $cookie-&gt;secure;
    $cookie-&gt;secure(0);
</pre> <h3>httponly</h3>
<pre>    $cookie-&gt;httponly()
    $cookie-&gt;httponly($set)
</pre>
<p>Get or set the HttpOnly flag for the cookie:</p>

<pre>    $cookie-&gt;httponly(1);
    $is_HttpOnly = $cookie-&gt;httponly;
    $cookie-&gt;httponly(0);
</pre> <h3>comment</h3>
<pre>    $cookie-&gt;comment()
    $cookie-&gt;comment($set)
</pre>
<p>Get or set the comment field of an RFC (Version &gt; 0) cookie.</p>

<pre>    $cookie-&gt;comment(&quot;Never eat yellow snow&quot;);
    print $cookie-&gt;comment;
</pre> <h3>commentURL</h3>
<pre>    $cookie-&gt;commentURL()
    $cookie-&gt;commentURL($set)
</pre>
<p>Get or set the commentURL field of an RFC (Version &gt; 0) cookie.</p>

<pre>    $cookie-&gt;commentURL(&quot;http://localhost/cookie.policy&quot;);
    print $cookie-&gt;commentURL;
</pre> <h3>fetch</h3>
<pre>    Apache2::Cookie-&gt;fetch($r)
</pre>
<p>Fetch and parse the incoming <i>Cookie</i> header:</p>

<pre>    my $cookies = Apache2::Cookie-&gt;fetch($r); # APR::Request::Cookie::Table ref
    It should be noted, that with perl 5.8+ Iterator magic, table is able
    to handle multiple cookies of the same name.
    my %cookies = Apache2::Cookie-&gt;fetch($r);
</pre> <h2>PORTING from 1.X</h2>
<p>Changes to the 1.X API:</p>
<ul> <li>&quot;Apache2::Cookie::fetch&quot; now expects an $r object as (second) <br/> argument, although this isn't necessary in mod_perl 2 if <br/> &quot;Apache2::RequestUtil&quot; is loaded and 'PerlOptions +GlobalRequest' <br/> is in effect.</li> <li>&quot;Apache2::Cookie::parse&quot; is gone.</li> <li>&quot;Apache2::Cookie::new&quot; no longer encodes the supplied cookie name.</li> <li>Apache2::Cookie::new() returns undef if -value is not specified <br/> or -value =&gt; undef.</li> <li>name() and value() no longer accept a &quot;set&quot; argument. In other words, <br/> neither a cookie's name, nor its value, may be modified. A new cookie <br/> should be made instead.</li>
</ul> <h2>SEE ALSO</h2>
<p>Apache2::Request, APR::Request::Cookie, APR::Request::Error, <b>CGI::Cookie</b>(3)</p> <h2>COPYRIGHT</h2>
<pre>  Licensed to the Apache Software Foundation (ASF) under one or more
  contributor license agreements.  See the NOTICE file distributed with
  this work for additional information regarding copyright ownership.
  The ASF licenses this file to You under the Apache License, Version 2.0
  (the &quot;License&quot;); you may not use this file except in compliance with
  the License.  You may obtain a copy of the License at
      http://www.apache.org/licenses/LICENSE-2.0
  Unless required by applicable law or agreed to in writing, software
  distributed under the License is distributed on an &quot;AS IS&quot; BASIS,
  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
  See the License for the specific language governing permissions and
  limitations under the License.
</pre>
