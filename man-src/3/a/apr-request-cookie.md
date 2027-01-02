---
title: "APR::Request::Cookie(3)"
name: "apr-request-cookie"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-request-cookie/"
description: "APR::Request::Cookie – wrapper for libapreq2's cookie API."
---

<p>APR::Request::Cookie – wrapper for libapreq2's cookie API.</p> <h2>SYNOPSIS</h2>
<pre><code>  use APR::Request::Cookie;
  # fetch inbound cookie
  $jar = $req-&gt;jar;
  $cookie1 = $jar-&gt;get("cookie1");
  # generate new cookie
  $cookie = APR::Request::Cookie-&gt;new($req-&gt;pool,
                                      name =&gt; "foo",
                                     value =&gt; "bar",
                                    domain =&gt; "capricorn.com");
  print "$cookie"; # prints "bar"
  $cookie-&gt;domain("example.com"); # change domains
  $cookie-&gt;version(1); # upgrade it to conform with RFC 2109/2965.
  # send a response header
  print sprintf "Set-Cookie: %s\n", $cookie-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>The APR::Request::Cookie module provides base methods for interfacing with libapreq2's cookie API. It also provides a few utility functions and constants.</p>
<p>This manpage documents version 2.17 of the APR::Request::Cookie package.</p> <h2>OVERLOADS</h2>
<p>APR::Request::Cookie</p> <h3>&quot;&quot;</h3>
<pre>    &quot;$cookie&quot;
</pre>
<p>The double-quote interpolation operator maps to APR::Request::Cookie::value().</p>

<pre>    ok &quot;$cookie&quot; eq $cookie-&gt;value;
</pre> <h2>METHODS</h2>
<p>APR::Request::Cookie</p> <h3>new</h3>
<pre>    APR::Request::Cookie-&gt;new($pool,
                               name =&gt; $name,
                              value =&gt; $value,
                              %args)
</pre>
<p>Creates a new cookie. Here $pool is an APR::Pool object, and $name is the cookie's name. The $value is transformed into the cookie's raw value through the class' freeze() method. The remaining arguments are optional:</p>
<dl> 
<dt>-secure</dt> 
 
<dt>-httponly</dt> 
 
<dt>-version</dt> 
 
<dt>-path</dt> 
 
<dt>-domain</dt> 
 
<dt>-port</dt> 
 
<dt>-expires</dt> 
 
<dt>-comment</dt> 
 
<dt>-commentURL</dt> 

</dl>
<p>For details on these arguments, please consult the corresponding method's documentation.</p> <h3>freeze</h3>
<pre>    APR::Request::Cookie-&gt;freeze($value)
</pre>
<p>Class method representing the default serializer; here it returns $value unmodified.</p>

<pre>    ok &quot;foo&quot; eq APR::Request::Cookie-&gt;freeze(&quot;foo&quot;);
</pre> <h3>thaw</h3>
<pre>    $cookie-&gt;thaw()
</pre>
<p>Reverses freeze(); here it simply returns $cookie-&gt;value since <b>freeze()</b> is a noop.</p>

<pre>    ok $cookie-&gt;thaw eq $cookie-&gt;value;
</pre> <h3>name</h3>
<pre>    $cookie-&gt;name()
</pre>
<p>Fetch the cookie's name. This attribute cannot be modified and is never serialized; ie <b>freeze()</b> and <b>thaw()</b> do not act on the cookie's name.</p> <h3>value</h3>
<pre>    $cookie-&gt;value()
</pre>
<p>Fetch the cookie's raw (frozen) value. This attribute cannot be modified.</p> <h3>secure</h3>
<pre>    $cookie-&gt;secure()
    $cookie-&gt;secure($set)
</pre>
<p>Get/set the cookie's secure flag.</p>

<pre>    $cookie-&gt;secure(1);
    ok $cookie-&gt;secure == 1;
</pre> <h3>httponly</h3>
<pre>    $cookie-&gt;httponly()
    $cookie-&gt;httponly($set)
</pre>
<p>Get/set the cookie's HttpOnly flag.</p>

<pre>    $cookie-&gt;httponly(1);
    ok $cookie-&gt;httponly == 1;
</pre> <h3>version</h3>
<pre>    $cookie-&gt;version()
    $cookie-&gt;version($set)
</pre>
<p>Get/set the cookie's version number. Version 0 cookies conform to the Netscape spec; Version 1 cookies conform to either RFC 2109 or RFC 2965.</p>

<pre>    $version = $cookie-&gt;version;
    $cookie-&gt;version(1);
    ok $cookie-&gt;version == 1;
</pre> <h3>path</h3>
<pre>    $cookie-&gt;path()
    $cookie-&gt;path($set)
</pre>
<p>Get/set the cookie's path string.</p>

<pre>    $path = $cookie-&gt;path;
    $cookie-&gt;path(&quot;/1/2/3/4&quot;);
    ok $cookie-&gt;path eq &quot;/1/2/3/4&quot;;
</pre> <h3>domain</h3>
<pre>    $cookie-&gt;domain()
    $cookie-&gt;domain($set)
</pre>
<p>Get/set the cookie's domain string.</p>

<pre>    $domain = $cookie-&gt;domain;
    $cookie-&gt;domain(&quot;apache.org&quot;);
    ok $cookie-&gt;domain eq &quot;apache.org&quot;;
</pre> <h3>port</h3>
<pre>    $cookie-&gt;port()
    $cookie-&gt;port($set)
</pre>
<p>Get/set the cookie's port string. Only valid for Version 1 cookies.</p>

<pre>    $port = $cookie-&gt;port;
    $cookie-&gt;port(8888);
    ok $cookie-&gt;port == 8888;
</pre> <h3>comment</h3>
<pre>    $cookie-&gt;comment()
    $cookie-&gt;comment($set)
</pre>
<p>Get/set the cookie's comment string. Only valid for Version 1 cookies.</p>

<pre>    $comment = $cookie-&gt;comment;
    $cookie-&gt;comment(&quot;quux&quot;);
    ok $cookie-&gt;comment eq &quot;quux&quot;;
</pre> <h3>commentURL</h3>
<pre>    $cookie-&gt;commentURL()
    $cookie-&gt;commentURL($set)
</pre>
<p>Get/set the cookie's commentURL string. Only valid for Version 1 cookies.</p>

<pre>    $commentURL = $cookie-&gt;commentURL;
    $cookie-&gt;commentURL(&quot;/foo/bar&quot;);
    ok $cookie-&gt;commentURL eq &quot;/foo/bar&quot;;
</pre> <h3>is_tainted</h3>
<pre>    $cookie-&gt;is_tainted()
    $cookie-&gt;is_tainted($set)
</pre>
<p>Get/set the cookie's internal tainted flag.</p>

<pre>    $tainted = $cookie-&gt;is_tainted;
    $cookie-&gt;is_tainted(1);
    ok $cookie-&gt;is_tainted == 1;
</pre> <h3>make</h3>
<pre>    APR::Request::Cookie-&gt;make($pool, $name, $value)
</pre>
<p>Fast XS cookie constructor invoked by new(). The cookie's raw name &amp; value are taken directly from the passed in arguments; no freezing/encoding is done on the $value.</p> <h3>as_string</h3>
<pre>    $cookie-&gt;as_string()
</pre>
<p>String representation of the cookie, suitable for inclusion in a &quot;Set-Cookie&quot; header.</p>

<pre>    print &quot;Set-Cookie: &quot;, $cookie-&gt;as_string, &quot;\n&quot;;
</pre> <h2>SUBROUTINES</h2>
<pre>  APR::Request::Cookie
</pre> <h3>expires</h3>
<pre>  expires($date_string)
</pre> <h2>SEE ALSO</h2>
<p>Apache2::Cookie, APR::Request.</p> <h2>COPYRIGHT</h2>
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
