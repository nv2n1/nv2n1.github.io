---
title: "vmod_cookie(3)"
name: "vmod_cookie"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vmod_cookie/"
description: "vmod_cookie – Varnish Cookie Module"
---

<p>vmod_cookie - Varnish Cookie Module</p> <h2>SYNOPSIS</h2>
<pre><code>import cookie [as name] [from "path"]
VOID clean()
VOID delete(STRING cookiename)
VOID filter(STRING filterstring)
VOID filter_re(REGEX expression)
VOID keep(STRING filterstring)
VOID keep_re(REGEX expression)
STRING format_date(TIME now, DURATION timedelta)
STRING get(STRING cookiename)
STRING get_re(REGEX expression)
STRING get_string()
BOOL isset(STRING cookiename)
VOID parse(STRING cookieheader)
VOID set(STRING cookiename, STRING value)</code></pre><h2>DESCRIPTION</h2>
<p>Handle HTTP cookies more easily in Varnish VCL.</p>
<p>Parses a cookie header into an internal data store, where per-cookie get/set/delete functions are available. A keep() function removes all but a set comma-separated list of cookies. A filter() function removes a comma- separated list of cookies.</p>
<p>Regular expressions can be used for either selecting cookies, deleting matching cookies and deleting non-matching cookie names.</p>
<p>A convenience function for formatting the Set-Cookie Expires date field is also included.</p>
<p>The state loaded with cookie.parse() has a lifetime of the current request or backend request context. To pass variables to the backend request, store the contents as fake bereq headers.</p>
<p>Filtering example:</p> 
<pre>import cookie;
sub vcl_recv {
    if (req.http.cookie) {
        cookie.parse(req.http.cookie);
        # Either delete the ones you want to get rid of:
        cookie.delete(&quot;cookie2&quot;);
        # or delete all but a few:
        cookie.keep(&quot;SESSIONID,PHPSESSID&quot;);
        # Store it back into req so it will be passed to the backend.
        set req.http.cookie = cookie.get_string();
        # If empty, unset so the builtin VCL can consider it for caching.
        if (req.http.cookie == &quot;&quot;) {
            unset req.http.cookie;
        }
    }
}
</pre>
<h3>VOID clean()</h3>
<p>Clean up previously parsed cookies. It is not necessary to run clean() in normal operations.</p>
<p>Example:</p> 
<pre>sub vcl_recv {
    cookie.clean();
}
</pre>
<h3>VOID delete(STRING cookiename)</h3>
<p>Delete <b>cookiename</b> from internal vmod storage if it exists.</p>
<p>Example:</p> 
<pre>sub vcl_recv {
    cookie.parse(&quot;cookie1=value1; cookie2=value2&quot;);
    cookie.delete(&quot;cookie2&quot;);
    # get_string() will now yield &quot;cookie1=value1&quot;
}
</pre>
<h3>VOID filter(STRING filterstring)</h3>
<p>Delete all cookies from internal vmod storage that are in the comma-separated argument cookienames.</p>
<p>Example:</p> 
<pre>sub vcl_recv {
    cookie.parse(&quot;cookie1=value1; cookie2=value2; cookie3=value3&quot;);
    cookie.filter(&quot;cookie1,cookie2&quot;);
    # get_string() will now yield &quot;cookie3=value3&quot;
}
</pre>
<h3>VOID filter_re(REGEX expression)</h3>
<p>Delete all cookies from internal vmod storage that matches the regular expression <b>expression</b>.</p>
<p>Example:</p> 
<pre>sub vcl_recv {
    cookie.parse(&quot;cookie1=value1; cookie2=value2; cookie3=value3&quot;);
    cookie.filter_re(&quot;^cookie[12]$&quot;);
    # get_string() will now yield &quot;cookie3=value3&quot;
}
</pre>
<h3>VOID keep(STRING filterstring)</h3>
<p>Delete all cookies from internal vmod storage that is not in the comma-separated argument cookienames.</p>
<p>Example:</p> 
<pre>sub vcl_recv {
    cookie.parse(&quot;cookie1=value1; cookie2=value2; cookie3=value3&quot;);
    cookie.keep(&quot;cookie1,cookie2&quot;);
    # get_string() will now yield &quot;cookie1=value1; cookie2=value2&quot;
}
</pre>
<h3>VOID keep_re(REGEX expression)</h3>
<p>Delete all cookies from internal vmod storage that does not match expression <b>expression</b>.</p>
<p>Example:</p> 
<pre>sub vcl_recv {
    cookie.parse(&quot;cookie1=value1; cookie2=value2; cookie3=value3&quot;);
    cookie.keep_re(&quot;^cookie[12]$&quot;);
    # get_string() will now yield &quot;cookie1=value1; cookie2=value2&quot;
}
</pre>
<h3>STRING format_date(TIME now, DURATION timedelta)</h3>
<p>Get a RFC1123 formatted date string suitable for inclusion in a Set-Cookie response header.</p>
<p>Care should be taken if the response has multiple Set-Cookie headers. In that case the header vmod should be used.</p>
<p>Example:</p> 
<pre>sub vcl_deliver {
    # Set a userid cookie on the client that lives for 5 minutes.
    set resp.http.Set-Cookie = &quot;userid=&quot; + req.http.userid +
        &quot;; Expires=&quot; + cookie.format_date(now, 5m) + &quot;; httpOnly&quot;;
}
</pre>
<h3>STRING get(STRING cookiename)</h3>
<p>Get the value of <b>cookiename</b>, as stored in internal vmod storage.</p>
<p>Example:</p> 
<pre>import std;
sub vcl_recv {
    cookie.parse(&quot;cookie1=value1; cookie2=value2&quot;);
    std.log(&quot;cookie1 value is: &quot; + cookie.get(&quot;cookie1&quot;));
}
</pre>
<p>If <b>cookiename</b> does not exist, the <i>NULL</i> string is returned. Note that a <i>NULL</i> string is converted to an empty string when assigned to a header. This means that the following is correct:</p> 
<pre>if (req.http.Cookie) {
        cookie.parse(req.http.Cookie);
        set req.http.X-tmp = cookie.get(&quot;a_cookie&quot;);
} else {
        set req.http.X-tmp = &quot;&quot;;
}
if (req.http.X-tmp != &quot;&quot;) {
        // do something with the X-tmp header...
} else {
        // fallback case
}
</pre>
<p>However, using <i>cookie.isset()</i> is often a better way to check if a particular cookie is present, like this:</p> 
<pre>unset req.http.X-tmp; # unnecessary if no fallback is needed
if (req.http.Cookie) {
        cookie.parse(req.http.Cookie);
        if (cookie.isset(&quot;a_cookie&quot;)) {
                set req.http.X-tmp = cookie.get(&quot;a_cookie&quot;);
                # do something with the X-tmp header...
        }
}
# if necessary, do something when a_cookie is not there
if (!req.http.X-tmp) {
        # fallback case
}
</pre>
<h3>STRING get_re(REGEX expression)</h3>
<p>Get the value of the first cookie in internal vmod storage that matches the regular expression <b>expression</b>. If nothing matches, the <i>NULL</i> string is returned.</p>
<p>Example:</p> 
<pre>import std;
sub vcl_recv {
    cookie.parse(&quot;cookie1=value1; cookie2=value2&quot;);
    std.log(&quot;cookie1 value is: &quot; + cookie.get_re(&quot;^cookie1$&quot;));
}
</pre>
<h3>STRING get_string()</h3>
<p>Get a Cookie string value with all cookies in internal vmod storage. Does not modify internal storage.</p>
<p>Example:</p> 
<pre>sub vcl_recv {
    cookie.parse(req.http.cookie);
    cookie.keep(&quot;SESSIONID,PHPSESSID&quot;);
    set req.http.cookie = cookie.get_string();
}
</pre>
<h3>BOOL isset(STRING cookiename)</h3>
<p>Check if <b>cookiename</b> is set in the internal vmod storage.</p>
<p>Example:</p> 
<pre>import std;
sub vcl_recv {
    cookie.parse(&quot;cookie1=value1; cookie2=value2&quot;);
    if (cookie.isset(&quot;cookie2&quot;)) {
        std.log(&quot;cookie2 is set.&quot;);
    }
}
</pre>
<h3>VOID parse(STRING cookieheader)</h3>
<p>Parse the cookie string in <b>cookieheader</b>. If state already exists, <b>clean()</b> will be run first.</p>
<p>Example:</p> 
<pre>sub vcl_recv {
    cookie.parse(req.http.Cookie);
}
</pre>
<h3>VOID set(STRING cookiename, STRING value)</h3>
<p>Set the internal vmod storage for <b>cookiename</b> to <b>value</b>.</p>
<p>Example:</p> 
<pre>sub vcl_recv {
    cookie.set(&quot;cookie1&quot;, &quot;value1&quot;);
    std.log(&quot;cookie1 value is: &quot; + cookie.get(&quot;cookie1&quot;));
}
</pre>
<h2>DEPRECATED</h2> <h3>ALIAS format_rfc1123()</h3>
<p>Deprecated alias for <b>format_date()</b>.</p> <h2>COPYRIGHT</h2> 
<pre>This document is licensed under the same conditions as Varnish itself.
See LICENSE for details.
SPDX-License-Identifier: BSD-2-Clause
</pre>
