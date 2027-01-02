---
title: "Dancer::Cookie(3)"
name: "dancer-cookie"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-cookie/"
description: "Dancer::Cookie – class representing cookies"
---

<p>Dancer::Cookie – class representing cookies</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dancer::Cookie;
    my $cookie = Dancer::Cookie-&gt;new(
        name =&gt; $cookie_name, value =&gt; $cookie_value
    );</code></pre><h2>DESCRIPTION</h2>
<p>Dancer::Cookie provides an HTTP cookie object to work with cookies.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The cookie's name.</p> <h3>value</h3>
<p>The cookie's value.</p> <h3>expires</h3>
<p>The cookie's expiration date. There are several formats.</p>
<p>Unix epoch time like 1288817656 to mean &quot;Wed, 03-Nov-2010 20:54:16 GMT&quot;</p>
<p>A human-readable offset from the current time such as &quot;2 hours&quot;. It currently understands...</p>

<pre>    s second seconds sec secs
    m minute minutes min mins
    h hr hour hours
    d day days
    w week weeks
    M month months
    y year years
</pre>
<p>Months and years are currently fixed at 30 and 365 days. This may change.</p>
<p>Anything else is used verbatim.</p> <h3>domain</h3>
<p>The cookie's domain.</p> <h3>path</h3>
<p>The cookie's path.</p> <h3>secure</h3>
<p>If true, it instructs the client to only serve the cookie over secure connections such as HTTPS.</p> <h3>http_only</h3>
<p>By default cookies are created with a property named &quot;HttpOnly&quot;, that can be used for security, forcing the cookie to be used only by the server (via HTTP) and not by any JavaScript code.</p>
<p>If your cookie is meant to be used by some JavaScript code, set this attribute to 0.</p> <h2>METHODS/SUBROUTINES</h2> <h3>new</h3>
<p>Create a new Dancer::Cookie object.</p>
<p>You can set any attribute described in the <i>ATTRIBUTES</i> section above.</p> <h3>init</h3>
<p>Runs an expiration test and sets a default path if not set.</p> <h3>to_header</h3>
<p>Creates a proper HTTP cookie header from the content.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
