---
title: "vmod_std(3)"
name: "vmod_std"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vmod_std/"
description: "vmod_std – Varnish Standard Module"
---

<p>vmod_std - Varnish Standard Module</p> <h2>SYNOPSIS</h2>
<pre><code>import std [as name] [from "path"]
REAL random(REAL lo, REAL hi)
REAL round(REAL r)
VOID collect(HEADER hdr, STRING sep)
STRING querysort(STRING)
STRING toupper(STRING s)
STRING tolower(STRING s)
STRING strstr(STRING s1, STRING s2)
BOOL fnmatch(STRING pattern, STRING subject, BOOL pathname, BOOL noescape, BOOL period)
STRING fileread(STRING)
BLOB blobread(STRING)
BOOL file_exists(STRING path)
BOOL healthy(BACKEND be)
INT port(IP ip)
DURATION duration([STRING s], [DURATION fallback], [REAL real], [INT integer])
BYTES bytes([STRING s], [BYTES fallback], [REAL real], [INT integer])
INT integer([STRING s], [INT fallback], [BOOL bool], [BYTES bytes], [DURATION duration], [REAL real], [TIME time])
IP ip(STRING s, [IP fallback], BOOL resolve, [STRING p])
REAL real([STRING s], [REAL fallback], [INT integer], [BOOL bool], [BYTES bytes], [DURATION duration], [TIME time])
TIME time([STRING s], [TIME fallback], [REAL real], [INT integer])
STRING strftime(TIME time, STRING format)
VOID log(STRING s)
VOID syslog(INT priority, STRING s)
VOID timestamp(STRING s)
BOOL syntax(REAL)
STRING getenv(STRING name)
BOOL cache_req_body(BYTES size)
VOID late_100_continue(BOOL late)
VOID set_ip_tos(INT tos)
VOID rollback(HTTP h)
BOOL ban(STRING)
STRING ban_error()
TIME now()
DURATION timed_call(SUB)
INT real2integer(REAL r, INT fallback)
TIME real2time(REAL r, TIME fallback)
INT time2integer(TIME t, INT fallback)
REAL time2real(TIME t, REAL fallback)</code></pre><h2>DESCRIPTION</h2>
<p><i>vmod_std</i> contains basic functions which are part and parcel of Varnish, but which for reasons of architecture fit better in a VMOD.</p> <h2>Numeric functions</h2> <h3>REAL random(REAL lo, REAL hi)</h3>
<p>Returns a random real number between <i>lo</i> and <i>hi</i>.</p>
<p>This function uses the &quot;testable&quot; random generator in varnishd which enables deterministic tests to be run (See <b>debug.srandom</b> CLI command). This function should not be used for cryptographic applications.</p>
<p>Example:</p> 
<pre>set beresp.http.random-number = std.random(1, 100);
</pre>
<h3>REAL round(REAL r)</h3>
<p>Rounds the real <i>r</i> to the nearest integer, but round halfway cases away from zero (see <i><a href="/docs/linux/man/3-round/">round</a>(3)</i>).</p> <h2>String functions</h2> <h3>VOID collect(HEADER hdr, STRING sep=&quot;, &quot;)</h3>
<p>Collapses multiple <i>hdr</i> headers into one long header. The default separator <i>sep</i> is the standard comma separator to use when collapsing headers, with an additional whitespace for pretty printing.</p>
<p>Care should be taken when collapsing headers. In particular collapsing <b>Set-Cookie</b> will lead to unexpected results on the browser side.</p>
<p>Using <i>hdr</i> from <b>obj.http</b> triggers a VCL failure.</p>
<p>Examples:</p> 
<pre>std.collect(req.http.accept);
std.collect(req.http.cookie, &quot;; &quot;);
</pre>
<h3>STRING querysort(STRING)</h3>
<p>Sorts the query string for cache normalization purposes.</p>
<p>Example:</p> 
<pre>set req.url = std.querysort(req.url);
</pre>
<h3>STRING toupper(STRING s)</h3>
<p>Converts the string <i>s</i> to uppercase.</p>
<p>Example:</p> 
<pre>set beresp.http.scream = std.toupper(&quot;yes!&quot;);
</pre>
<h3>STRING tolower(STRING s)</h3>
<p>Converts the string <i>s</i> to lowercase.</p>
<p>Example:</p> 
<pre>set beresp.http.nice = std.tolower(&quot;VerY&quot;);
</pre>
<h3>STRING strstr(STRING s1, STRING s2)</h3>
<p>Returns a string beginning at the first occurrence of the string <i>s2</i> in the string <i>s1</i>, or an empty string if <i>s2</i> is not found.</p>
<p>Note that the comparison is case-sensitive.</p>
<p>Example:</p> 
<pre>if (std.strstr(req.url, req.http.restrict)) {
        ...
}
</pre>
<p>This will check if the content of <b>req.http.restrict</b> occurs anywhere in <b>req.url</b>.</p> <h3>BOOL fnmatch(STRING pattern, STRING subject, BOOL pathname, BOOL noescape, BOOL period)</h3> 
<pre>BOOL fnmatch(
   STRING pattern,
   STRING subject,
   BOOL pathname=1,
   BOOL noescape=0,
   BOOL period=0
)
</pre>
<p>Shell-style pattern matching; returns <b>true</b> if <i>subject</i> matches <i>pattern</i>, where <i>pattern</i> may contain wildcard characters such as <b>*</b> or <b>?</b>.</p>
<p>The match is executed by the implementation of <i><a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3)</i> on your system. The rules for pattern matching on most systems include the following:</p> <ul> <li><b>*</b> matches any sequence of characters</li> <li><b>?</b> matches a single character</li> <li>a bracket expression such as <b>[abc]</b> or <b>[!0-9]</b> is interpreted as a character class according to the rules of basic regular expressions (<i>not</i> <i><a href="/docs/linux/man/3-pcre2/">pcre2</a>(3)</i> regexen), except that <b>!</b> is used for character class negation instead of <b>^</b>.</li>
</ul><p>If <i>pathname</i> is <b>true</b>, then the forward slash character <b>/</b> is only matched literally, and never matches <b>*</b>, <b>?</b> or a bracket expression. Otherwise, <b>/</b> may match one of those patterns. By default, <i>pathname</i> is <b>true</b>.</p>
<p>If <i>noescape</i> is <b>true</b>, then the backslash character <b>\</b> is matched as an ordinary character. Otherwise, <b>\</b> is an escape character, and matches the character that follows it in the <i>pattern</i>. For example, <b>\\</b> matches <b>\</b> when <i>noescape</i> is <b>true</b>, and <b>\\</b> when <b>false</b>. By default, <i>noescape</i> is <b>false</b>.</p>
<p>If <i>period</i> is <b>true</b>, then a leading period character <b>.</b> only matches literally, and never matches <b>*</b>, <b>?</b> or a bracket expression. A period is leading if it is the first character in <i>subject</i>; if <i>pathname</i> is also <b>true</b>, then a period that immediately follows a <b>/</b> is also leading (as in <b>/.</b>). By default, <i>period</i> is <b>false</b>.</p>
<p>std.fnmatch() invokes VCL failure and returns <b>false</b> if either of <i>pattern</i> or <i>subject</i> is <b>NULL</b> -- for example, if an unset header is specified.</p>
<p>Examples:</p> 
<pre># Matches URLs such as /foo/bar and /foo/baz
if (std.fnmatch(&quot;/foo/\*&quot;, req.url)) { ... }
# Matches URLs such as /foo/bar/baz and /foo/baz/quux
if (std.fnmatch(&quot;/foo/\*/\*&quot;, bereq.url)) { ... }
# Matches /foo/bar/quux, but not /foo/bar/baz/quux
if (std.fnmatch(&quot;/foo/\*/quux&quot;, req.url)) { ... }
# Matches /foo/bar/quux and /foo/bar/baz/quux
if (std.fnmatch(&quot;/foo/\*/quux&quot;, req.url, pathname=false)) { ... }
# Matches /foo/bar, /foo/car and /foo/far
if (std.fnmatch(&quot;/foo/?ar&quot;, req.url)) { ... }
# Matches /foo/ followed by a non-digit
if (std.fnmatch(&quot;/foo/[!0-9]&quot;, req.url)) { ... }
</pre>
<h2>File(system) functions</h2> <h3>STRING fileread(STRING)</h3>
<p>Reads a text file and returns a string with the content.</p>
<p>The entire file is cached on the first call, and subsequent calls will return this cached contents, even if the file has changed in the meantime.</p>
<p>For binary files, use std.blobread() instead.</p>
<p>Example:</p> 
<pre>synthetic(&quot;Response was served by &quot; + std.fileread(&quot;/etc/hostname&quot;));
</pre>
<p>Consider that the entire contents of the file appear in the string that is returned, including newlines that may result in invalid headers if std.fileread() is used to form a header. In that case, you may need to modify the string, for example with <b>regsub()</b> (see <i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i>):</p> 
<pre>set beresp.http.served-by = regsub(std.fileread(&quot;/etc/hostname&quot;), &quot;\R$&quot;, &quot;&quot;);
</pre>
<h3>BLOB blobread(STRING)</h3>
<p>Reads any file and returns a blob with the content.</p>
<p>The entire file is cached on the first call, and subsequent calls will return this cached contents, even if the file has changed in the meantime.</p> <h3>BOOL file_exists(STRING path)</h3>
<p>Returns <b>true</b> if path or the file pointed to by path exists, <b>false</b> otherwise.</p>
<p>Example:</p> 
<pre>if (std.file_exists(&quot;/etc/return_503&quot;)) {
        return (synth(503, &quot;Varnish is in maintenance&quot;));
}
</pre>
<h2>Type Inspection functions</h2> <h3>BOOL healthy(BACKEND be)</h3>
<p>Returns <b>true</b> if the backend <i>be</i> is healthy.</p> <h3>INT port(IP ip)</h3>
<p>Returns the port number of the IP address <i>ip</i>. Always returns <b>0</b> for a <b>*.ip</b> variable when the address is a Unix domain socket.</p> <h2>Type Conversion functions</h2>
<p>These functions all have the same form:</p> 
<pre>TYPE type([arguments], [fallback TYPE])
</pre>
<p>Precisely one of the <i>arguments</i> must be provided (besides the optional <i>fallback</i>), and it will be converted to <i>TYPE</i>.</p>
<p>If conversion fails, <i>fallback</i> will be returned and if no fallback was specified, the VCL will be failed.</p> <h3>DURATION duration([STRING s], [DURATION fallback], [REAL real], [INT integer])</h3> 
<pre>DURATION duration(
   [STRING s],
   [DURATION fallback],
   [REAL real],
   [INT integer]
)
</pre>
<p>Returns a DURATION from a STRING, REAL or INT argument.</p>
<p>For a STRING <i>s</i> argument, <i>s</i> must be quantified by <b>ms</b> (milliseconds), <b>s</b> (seconds), <b>m</b> (minutes), <b>h</b> (hours),``d`` (days), <b>w</b> (weeks) or <b>y</b> (years) units.</p>
<p><i>real</i> and <i>integer</i> arguments are taken as seconds.</p>
<p>If the conversion of an <i>s</i> argument fails, <i>fallback</i> will be returned if provided, or a VCL failure will be triggered.</p>
<p>Conversions from <i>real</i> and <i>integer</i> arguments never fail.</p>
<p>Only one of the <i>s</i>, <i>real</i> or <i>integer</i> arguments may be given or a VCL failure will be triggered.</p>
<p>Examples:</p> 
<pre>set beresp.ttl = std.duration(&quot;1w&quot;, 3600s);
set beresp.ttl = std.duration(real=1.5);
set beresp.ttl = std.duration(integer=10);
</pre>
<h3>BYTES bytes([STRING s], [BYTES fallback], [REAL real], [INT integer])</h3> 
<pre>BYTES bytes(
   [STRING s],
   [BYTES fallback],
   [REAL real],
   [INT integer]
)
</pre>
<p>Returns BYTES from a STRING, REAL or INT argument.</p>
<p>A STRING <i>s</i> argument can be quantified with a multiplier (<b>k</b> (kilo), <b>m</b> (mega), <b>g</b> (giga), <b>t</b> (tera) or <b>p</b> (peta)).</p>
<p><i>real</i> and <i>integer</i> arguments are taken as bytes.</p>
<p>If the conversion of an <i>s</i> argument fails, <i>fallback</i> will be returned if provided, or a VCL failure will be triggered.</p>
<p>Other conversions may fail if the argument cannot be represented, because it is negative, too small or too large. Again, <i>fallback</i> will be returned if provided, or a VCL failure will be triggered.</p>
<p><i>real</i> arguments will be rounded down.</p>
<p>Only one of the <i>s</i>, <i>real</i> or <i>integer</i> arguments may be given or a VCL failure will be triggered.</p>
<p>Example:</p> 
<pre>std.cache_req_body(std.bytes(something.somewhere, 10K));
std.cache_req_body(std.bytes(integer=10*1024));
std.cache_req_body(std.bytes(real=10.0*1024));
</pre>
<h3>INT integer([STRING s], [INT fallback], [BOOL bool], [BYTES bytes], [DURATION duration], [REAL real], [TIME time])</h3> 
<pre>INT integer(
   [STRING s],
   [INT fallback],
   [BOOL bool],
   [BYTES bytes],
   [DURATION duration],
   [REAL real],
   [TIME time]
)
</pre>
<p>Returns an INT from a STRING, BOOL or other quantity.</p>
<p>If the conversion of an <i>s</i> argument fails, <i>fallback</i> will be returned if provided, or a VCL failure will be triggered.</p>
<p>A <i>bool</i> argument will be returned as 0 for <b>false</b> and 1 for <b>true</b>. This conversion will never fail.</p>
<p>For a <i>bytes</i> argument, the number of bytes will be returned. This conversion will never fail.</p>
<p>A <i>duration</i> argument will be rounded down to the number of seconds and returned.</p>
<p>A <i>real</i> argument will be rounded down and returned.</p>
<p>For a <i>time</i> argument, the number of seconds since the UNIX epoch (1970-01-01 00:00:00 UTC) will be returned.</p>
<p><i>duration</i>, <i>real</i> and <i>time</i> conversions may fail if the argument can not be represented because it is too small or too large. If so, <i>fallback</i> will be returned if provided, or a VCL failure will be triggered.</p>
<p>Only one of the <i>s</i>, <i>bool</i>, <i>bytes</i>, <i>duration</i>, <i>real</i> or <i>time</i> arguments may be given or a VCL failure will be triggered.</p>
<p>Examples:</p> 
<pre>if (std.integer(req.http.foo, 0) &gt; 5) {
        ...
}
set resp.http.answer = std.integer(real=126.42/3);
</pre>
<h3>IP ip(STRING s, [IP fallback], BOOL resolve=1, [STRING p])</h3>
<p>Converts the string <i>s</i> to the first IP number returned by the system library function <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3)</i>. If conversion fails, <i>fallback</i> will be returned or VCL failure will happen.</p>
<p>The IP address includes a port number that can be found with <b>std.port()</b> that defaults to 80. The default port can be set to a different value with the <i>p</i> argument. It will be overridden if <i>s</i> contains both an IP address and a port number or service name.</p>
<p>When <i>s</i> contains both, the syntax is either <b>address:port</b> or <b>address port</b>. If the address is a numerical IPv6 address it must be enclosed between brackets, for example <b>[::1] 80</b> or <b>[::1]:http</b>. The <i>fallback</i> may also contain both an address and a port, but its default port is always 80.</p>
<p>If <i>resolve</i> is false, <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3)</i> is called using <b>AI_NUMERICHOST</b> and <b>AI_NUMERICSERV</b> to avoid network lookups depending on the system's <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3)</i> or nsswitch configuration. This makes &quot;numerical&quot; IP strings and services cheaper to convert.</p>
<p>Example:</p> 
<pre>if (std.ip(req.http.X-forwarded-for, &quot;0.0.0.0&quot;) ~ my_acl) {
        ...
}
</pre>
<h3>REAL real([STRING s], [REAL fallback], [INT integer], [BOOL bool], [BYTES bytes], [DURATION duration], [TIME time])</h3> 
<pre>REAL real(
   [STRING s],
   [REAL fallback],
   [INT integer],
   [BOOL bool],
   [BYTES bytes],
   [DURATION duration],
   [TIME time]
)
</pre>
<p>Returns a REAL from a STRING, BOOL or other quantity.</p>
<p>If the conversion of an <i>s</i> argument fails, <i>fallback</i> will be returned if provided, or a VCL failure will be triggered.</p>
<p>A <i>bool</i> argument will be returned as 0.0 for <b>false</b> and 1.0 for <b>true</b>.</p>
<p>For a <i>bytes</i> argument, the number of bytes will be returned.</p>
<p>For a <i>duration</i> argument, the number of seconds will be returned.</p>
<p>An <i>integer</i> argument will be returned as a REAL.</p>
<p>For a <i>time</i> argument, the number of seconds since the UNIX epoch (1970-01-01 00:00:00 UTC) will be returned.</p>
<p>None of these conversions other than <i>s</i> will fail.</p>
<p>Only one of the <i>s</i>, <i>integer</i>, <i>bool</i>, <i>bytes</i>, <i>duration</i> or <i>time</i> arguments may be given or a VCL failure will be triggered.</p>
<p>Example:</p> 
<pre>if (std.real(req.http.foo, 0.0) &gt; 5.5) {
        ...
}
</pre>
<h3>TIME time([STRING s], [TIME fallback], [REAL real], [INT integer])</h3> 
<pre>TIME time([STRING s], [TIME fallback], [REAL real], [INT integer])
</pre>
<p>Returns a TIME from a STRING, REAL or INT argument.</p>
<p>For a STRING <i>s</i> argument, the following formats are supported:</p> 
<pre>&quot;Sun, 06 Nov 1994 08:49:37 GMT&quot;
&quot;Sunday, 06-Nov-94 08:49:37 GMT&quot;
&quot;Sun Nov  6 08:49:37 1994&quot;
&quot;1994-11-06T08:49:37&quot;
&quot;784111777.00&quot;
&quot;784111777&quot;
</pre>
<p><i>real</i> and <i>integer</i> arguments are taken as seconds since the epoch.</p>
<p>If the conversion of an <i>s</i> argument fails or a negative <i>real</i> or <i>integer</i> argument is given, <i>fallback</i> will be returned if provided, or a VCL failure will be triggered.</p>
<p>Examples:</p> 
<pre>if (std.time(resp.http.last-modified, now) &lt; now - 1w) {
        ...
}
if (std.time(int=2147483647) &lt; now - 1w) {
        ...
}
</pre>
<h3>STRING strftime(TIME time, STRING format)</h3>
<p>Format the <i>time</i> argument with the <i>format</i> argument using <i><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</i> and return the result for the UTC (historically GMT) timezone.</p>
<p>The empty string is returned if formatting fails, but may also be returned as a valid result.</p>
<p>Example:</p> 
<pre>set req.http.iso = std.strftime(now, &quot;%Y%m%dT%H%M%SZ&quot;);
# e.g. 20210521T175241Z
</pre>
<h2>LOGGING functions</h2> <h3>VOID log(STRING s)</h3>
<p>Logs the string <i>s</i> to the shared memory log, using <i><a href="/docs/linux/man/7-vsl/">vsl</a>(7)</i> tag <b>SLT_VCL_Log</b>.</p>
<p>Example:</p> 
<pre>std.log(&quot;Something fishy is going on with the vhost &quot; + req.http.host);
</pre>
<h3>VOID syslog(INT priority, STRING s)</h3>
<p>Logs the string <i>s</i> to syslog tagged with <i>priority</i>. <i>priority</i> is formed by ORing the facility and level values. See your system's <b>syslog.h</b> file for possible values.</p>
<p>Notice: Unlike VCL and other functions in the std vmod, this function will not fail VCL processing for workspace overflows: For an out of workspace condition, the std.syslog() function has no effect.</p>
<p>Example:</p> 
<pre>std.syslog(9, &quot;Something is wrong&quot;);
</pre>
<p>This will send a message to syslog using <b>LOG_USER | LOG_ALERT</b>.</p> <h3>VOID timestamp(STRING s)</h3>
<p>Introduces a timestamp in the log with the current time, using the string <i>s</i> as the label. This is useful to time the execution of lengthy VCL subroutines, and makes the timestamps inserted automatically by Varnish more accurate.</p>
<p>Example:</p> 
<pre>std.timestamp(&quot;curl-request&quot;);
</pre>
<h2>CONTROL and INFORMATION functions</h2> <h3>BOOL syntax(REAL)</h3>
<p>Returns <b>true</b> if VCL version is at least <i>REAL</i>.</p> <h3>STRING getenv(STRING name)</h3>
<p>Return environment variable <i>name</i> or the empty string. See <i><a href="/docs/linux/man/3-getenv/">getenv</a>(3)</i>.</p>
<p>Example:</p> 
<pre>set req.http.My-Env = std.getenv(&quot;MY_ENV&quot;);
</pre>
<h3>BOOL cache_req_body(BYTES size)</h3>
<p>Caches the request body if it is smaller than <i>size</i>. Returns <b>true</b> if the body was cached, <b>false</b> otherwise.</p>
<p>Normally the request body can only be sent once. Caching it enables retrying backend requests with a request body, as usually the case with <b>POST</b> and <b>PUT</b>.</p>
<p>Example:</p> 
<pre>if (std.cache_req_body(1KB)) {
        ...
}
</pre>
<p>Restricted to: <b>vcl_recv</b>.</p> <h3>VOID late_100_continue(BOOL late)</h3>
<p>Controls when varnish reacts to an <b>Expect: 100-continue</b> client request header.</p>
<p>Varnish always generates a <b>100 Continue</b> response if requested by the client trough the <b>Expect: 100-continue</b> header when waiting for request body data.</p>
<p>But, by default, the <b>100 Continue</b> response is already generated immediately after <b>vcl_recv</b> returns to reduce latencies under the assumption that the request body will be read eventually.</p>
<p>Calling <b>std.late_100_continue(true)</b> in <b>vcl_recv</b> will cause the <b>100 Continue</b> response to only be sent when needed. This may cause additional latencies for processing request bodies, but is the correct behavior by strict interpretation of RFC7231.</p>
<p>This function has no effect outside <b>vcl_recv</b> and after calling <b>std.cache_req_body()</b> or any other function consuming the request body.</p>
<p>Example:</p> 
<pre>vcl_recv {
        std.late_100_continue(true);
        if (req.method == &quot;POST&quot;) {
                std.late_100_continue(false);
                return (pass);
        }
        ...
 }
</pre>
<p>Restricted to: <b>vcl_recv</b>.</p> <h3>VOID set_ip_tos(INT tos)</h3>
<p>Sets the Differentiated Services Codepoint (DSCP) / IPv4 Type of Service (TOS) / IPv6 Traffic Class (TCLASS) byte for the current session to <i>tos</i>. Silently ignored if the listen address is a Unix domain socket.</p>
<p>Please note that setting the traffic class affects all requests on the same http1.1 / http2 TCP connection and, in particular, is not removed at the end of the request.</p>
<p>Example:</p> 
<pre>if (req.url ~ &quot;^/slow/&quot;) {
        std.set_ip_tos(0);
}
</pre>
<p>Restricted to: <b>client</b>.</p> <h3>VOID rollback(HTTP h)</h3>
<p>Restores the <i>h</i> HTTP headers to their original state.</p>
<p>Example:</p> 
<pre>std.rollback(bereq);
</pre>
<p>Restricted to: <b>backend</b>, <b>vcl_recv</b>, <b>vcl_pass</b>, <b>vcl_hash</b>, <b>vcl_purge</b>, <b>vcl_miss</b>, <b>vcl_hit</b>, <b>vcl_deliver</b>, <b>vcl_synth</b>.</p> <h3>BOOL ban(STRING)</h3>
<p>Invalidates all objects in cache that match the given expression with the ban mechanism. Returns <b>true</b> if the ban succeeded and <b>false</b> otherwise. Error details are available via std.ban_error().</p>
<p>The format of <i>STRING</i> is:</p> 
<pre>&lt;field&gt; &lt;operator&gt; &lt;arg&gt; [&amp;&amp; &lt;field&gt; &lt;oper&gt; &lt;arg&gt; ...]
</pre>
<dl> 
<dt>•</dt> 
<dd><i>&lt;field&gt;</i>:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>string fields:</dd>
</dl> <ul> <li><b>req.url</b>: The request url</li> <li><b>req.http.*</b>: Any request header</li> <li><b>obj.status</b>: The cache object status</li> <li><b>obj.http.*</b>: Any cache object header</li>
</ul>
<p><b>obj.status</b> is treated as a string despite the fact that it is actually an integer.</p>
<dl> 
<dt>•</dt> 
<dd>duration fields:</dd>
</dl> <ul> <li><b>obj.ttl</b>: Remaining ttl at the time the ban is issued</li> <li><b>obj.age</b>: Object age at the time the ban is issued</li> <li><b>obj.grace</b>: The grace time of the object</li> <li><b>obj.keep</b>: The keep time of the object</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><i>&lt;operator&gt;</i>:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>for all fields:</dd>
</dl> <ul> <li><b>==</b>: <i>&lt;field&gt;</i> and <i>&lt;arg&gt;</i> are equal</li> <li><b>!=</b>: <i>&lt;field&gt;</i> and <i>&lt;arg&gt;</i> are unequal</li>
</ul>
<p>strings are compared case-sensitively</p>
<dl> 
<dt>•</dt> 
<dd>for string fields:</dd>
</dl> <ul> <li><b>~</b>: <i>&lt;field&gt;</i> matches the regular expression <i>&lt;arg&gt;</i></li> <li><b>!~</b>:<i>&lt;field&gt;</i> does not match the regular expression <i>&lt;arg&gt;</i></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>for duration fields:</dd>
</dl> <ul> <li><b>&gt;</b>: <i>&lt;field&gt;</i> is greater than <i>&lt;arg&gt;</i></li> <li><b>&gt;=</b>: <i>&lt;field&gt;</i> is greater than or equal to <i>&lt;arg&gt;</i></li> <li><b>&lt;</b>: <i>&lt;field&gt;</i> is less than <i>&lt;arg&gt;</i></li> <li><b>&lt;=</b>: <i>&lt;field&gt;</i> is less than or equal to <i>&lt;arg&gt;</i></li>
</ul>
<dl> 
<dt>•</dt> 
<dd><i>&lt;arg&gt;</i>:</dd>
</dl> <ul> <li>for string fields: <p>Either a literal string or a regular expression. Note that <i>&lt;arg&gt;</i> does not use any of the string delimiters like <b>&quot;</b> or <b>{&quot;</b><i>...</i><b>&quot;}</b> or <b>&quot;&quot;&quot;</b><i>...</i><b>&quot;&quot;&quot;</b> used elsewhere in varnish. To match against strings containing whitespace, regular expressions containing <b>\s</b> can be used.</p> </li> <li>for duration fields: <p>A VCL duration like <b>10s</b>, <b>5m</b> or <b>1h</b>, see <i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)_durations</i></p> </li>
</ul>
<p>Expressions can be chained using the <i>and</i> operator <b>&amp;&amp;</b>. For <i>or</i> semantics, use several bans.</p>
<p>The unset <i>&lt;field&gt;</i> is not equal to any string, such that, for a non-existing header, the operators <b>==</b> and <b>~</b> always evaluate as false, while the operators <b>!=</b> and <b>!~</b> always evaluate as true, respectively, for any value of <i>&lt;arg&gt;</i>.</p> <h3>STRING ban_error()</h3>
<p>Returns a textual error description of the last std.ban() call from the same task or the empty string if there either was no error or no std.ban() call.</p> <h3>TIME now()</h3>
<p>Returns the current time. In contrast to the <b>now</b> built-in variable, every call returns a new value.</p> <h3>DURATION timed_call(SUB)</h3>
<p>Call the given SUB and return a high precision measurement of the execution time.</p> <h2>DEPRECATED functions</h2> <h3>INT real2integer(REAL r, INT fallback)</h3>
<p><b>DEPRECATED</b>: This function will be removed in a future version of varnish, use std.integer() with a <i>real</i> argument and the std.round() function instead, for example:</p> 
<pre>std.integer(real=std.round(...), fallback=...)
</pre>
<p>Rounds the real <i>r</i> to the nearest integer, but round halfway cases away from zero (see <i><a href="/docs/linux/man/3-round/">round</a>(3)</i>). If conversion fails, <i>fallback</i> will be returned.</p>
<p>Examples:</p> 
<pre>set req.http.integer = std.real2integer(1140618699.00, 0);
set req.http.posone = real2integer( 0.5, 0);    # =  1.0
set req.http.negone = real2integer(-0.5, 0);    # = -1.0
</pre>
<h3>TIME real2time(REAL r, TIME fallback)</h3>
<p><b>DEPRECATED</b>: This function will be removed in a future version of varnish, use std.time() with a <i>real</i> argument and the std.round() function instead, for example:</p> 
<pre>std.time(real=std.round(...), fallback=...)
</pre>
<p>Rounds the real <i>r</i> to the nearest integer (see std.real2integer()) and returns the corresponding time when interpreted as a unix epoch. If conversion fails, <i>fallback</i> will be returned.</p>
<p>Example:</p> 
<pre>set req.http.time = std.real2time(1140618699.00, now);
</pre>
<h3>INT time2integer(TIME t, INT fallback)</h3>
<p><b>DEPRECATED</b>: This function will be removed in a future version of varnish, use std.integer() with a <i>time</i> argument instead, for example:</p> 
<pre>std.integer(time=..., fallback=...)
</pre>
<p>Converts the time <i>t</i> to a integer. If conversion fails, <i>fallback</i> will be returned.</p>
<p>Example:</p> 
<pre>set req.http.int = std.time2integer(now, 0);
</pre>
<h3>REAL time2real(TIME t, REAL fallback)</h3>
<p><b>DEPRECATED</b>: This function will be removed in a future version of varnish, use std.real() with a <i>time</i> argument instead, for example:</p> 
<pre>std.real(time=..., fallback=...)
</pre>
<p>Converts the time <i>t</i> to a real. If conversion fails, <i>fallback</i> will be returned.</p>
<p>Example:</p> 
<pre>set req.http.real = std.time2real(now, 1.0);
</pre>
<h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-vsl/">vsl</a>(7)</i></li> <li><i><a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3)</i></li> <li><i><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</i></li>
</ul><h2>COPYRIGHT</h2> 
<pre>Copyright (c) 2010-2017 Varnish Software AS
All rights reserved.
Author: Poul-Henning Kamp &lt;phk@FreeBSD.org&gt;
SPDX-License-Identifier: BSD-2-Clause
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:
1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright
   notice, this list of conditions and the following disclaimer in the
   documentation and/or other materials provided with the distribution.
THIS SOFTWARE IS PROVIDED BY THE AUTHOR AND CONTRIBUTORS ``AS IS'' AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
ARE DISCLAIMED.  IN NO EVENT SHALL AUTHOR OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS
OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)
HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY
OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF
SUCH DAMAGE.
</pre>
