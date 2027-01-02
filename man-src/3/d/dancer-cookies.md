---
title: "Dancer::Cookies(3)"
name: "dancer-cookies"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-cookies/"
description: "Dancer::Cookies – a singleton storage for all cookies"
---

<p>Dancer::Cookies – a singleton storage for all cookies</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dancer::Cookies;
    my $cookies = Dancer::Cookies-&gt;cookies;
    foreach my $name ( keys %{$cookies} ) {
        my $cookie = $cookies-&gt;{$name};
        my $value  = $cookie-&gt;value;
        print "$name =&gt; $value\n";
    }
    cookie lang =&gt; "fr-FR"; #set a cookie and return its value
    cookie lang =&gt; "fr-FR", expires =&gt; "2 hours";
    cookie "lang"           #return a cookie value</code></pre><h2>DESCRIPTION</h2>
<p>Dancer::Cookies keeps all the cookies defined by the application and makes them accessible and provides a few helper functions for cookie handling with regards to the stored cookies.</p> <h2>METHODS</h2> <h3>init</h3>
<p>This method is called when &quot;-&gt;new()&quot; is called. It creates a storage of cookies parsed from the environment using &quot;parse_cookies_from_env&quot; described below.</p> <h3>cookies</h3>
<p>Returns a hash reference of all cookies, all objects of Dancer::Cookie type.</p>
<p>The key is the cookie name, the value is the Dancer::Cookie object.</p> <h3>cookie</h3>
<p>&quot;cookie&quot; method is useful to query or set cookies easily.</p>

<pre>    cookie lang =&gt; &quot;fr-FR&quot;;              # set a cookie and return its value
    cookie lang =&gt; &quot;fr-FR&quot;, expires =&gt; &quot;2 hours&quot;;   # extra cookie info
    cookie &quot;lang&quot;                        # return a cookie value
</pre> <h3>parse_cookie_from_env</h3>
<p>Fetches all the cookies from the environment, parses them and creates a hashref of all cookies.</p>
<p>It also returns all the hashref it created.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
