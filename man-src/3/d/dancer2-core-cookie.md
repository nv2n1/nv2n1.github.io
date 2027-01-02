---
title: "Dancer2::Core::Cookie(3)"
name: "dancer2-core-cookie"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-cookie/"
description: "Dancer2::Core::Cookie – A cookie representing class"
---

<p>Dancer2::Core::Cookie – A cookie representing class</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dancer2::Core::Cookie;
    my $cookie = Dancer2::Core::Cookie-&gt;new(
        name =&gt; $cookie_name, value =&gt; $cookie_value
    );
    my $value = $cookie-&gt;value;
    print "$cookie"; # objects stringify to their value.</code></pre><h2>DESCRIPTION</h2>
<p>Dancer2::Core::Cookie provides a HTTP cookie object to work with cookies.</p> <h2>ATTRIBUTES</h2> <h3>value</h3>
<p>The cookie's value.</p>
<p>(Note that cookie objects use overloading to stringify to their value, so if you say e.g. return &quot;Hi, $cookie&quot;, you'll get the cookie's value there.)</p>
<p>In list context, returns a list of potentially multiple values; in scalar context, returns just the first value. (So, if you expect a cookie to have multiple values, use list context.)</p> <h3>name</h3>
<p>The cookie's name.</p> <h3>expires</h3>
<p>The cookie's expiration date. There are several formats.</p>
<p>Unix epoch time like 1288817656 to mean &quot;Wed, 03-Nov-2010 20:54:16 GMT&quot;</p>
<p>It also supports a human readable offset from the current time such as &quot;2 hours&quot;. See the documentation of Dancer2::Core::Time for details of all supported formats.</p> <h3>domain</h3>
<p>The cookie's domain.</p> <h3>path</h3>
<p>The cookie's path.</p> <h3>secure</h3>
<p>If true, it instructs the client to only serve the cookie over secure connections such as https.</p> <h3>http_only</h3>
<p>By default, cookies are created with a property, named &quot;HttpOnly&quot;, that can be used for security, forcing the cookie to be used only by the server (via HTTP) and not by any JavaScript code.</p>
<p>If your cookie is meant to be used by some JavaScript code, set this attribute to 0.</p> <h3>same_site</h3>
<p>Whether the cookie ought not to be sent along with cross-site requests. Valid values are &quot;Strict&quot;, &quot;Lax&quot;, or &quot;None&quot;. Default is unset. Refer to RFC6265bis &lt;https://tools.ietf.org/html/draft-ietf-httpbis-cookie-same-site&gt; for further details regarding same-site context.</p> <h2>METHODS</h2> <h3>my $cookie=Dancer2::Core::Cookie-&gt;new(%opts);</h3>
<p>Create a new Dancer2::Core::Cookie object.</p>
<p>You can set any attribute described in the <i>ATTRIBUTES</i> section above.</p> <h3>my $header=$cookie-&gt;<b>to_header()</b>;</h3>
<p>Creates a proper HTTP cookie header from the content.</p> <h3>values</h3>
<p>Returns all values associated with this cookie, always a list. (So in scalar context, you will get the count.)</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
