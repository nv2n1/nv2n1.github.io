---
title: "LWP::Simple(3)"
name: "lwp-simple"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-simple/"
description: "LWP::Simple – simple procedural interface to LWP"
---

<p>LWP::Simple – simple procedural interface to LWP</p> <h2>SYNOPSIS</h2>
<pre><code> perl -MLWP::Simple -e 'getprint "http://www.sn.no"'
 use LWP::Simple;
 $content = get("http://www.sn.no/");
 die "Couldn't get it!" unless defined $content;
 if (mirror("http://www.sn.no/", "foo") == RC_NOT_MODIFIED) {
     ...
 }
 if (is_success(getprint("http://www.sn.no/"))) {
     ...
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module is meant for people who want a simplified view of the libwww-perl library. It should also be suitable for one-liners. If you need more control or access to the header fields in the requests sent and responses received, then you should use the full object-oriented interface provided by the LWP::UserAgent module.</p>
<p>The module will also export the LWP::UserAgent object as $ua if you ask for it explicitly.</p>
<p>The user agent created by this module will identify itself as &quot;LWP::Simple/#.##&quot; and will initialize its proxy defaults from the environment (by calling &quot;$ua-&gt;env_proxy&quot;).</p> <h2>FUNCTIONS</h2>
<p>The following functions are provided (and exported) by this module:</p> <h3>get</h3>
<pre>    my $res = get($url);
</pre>
<p>The <b>get()</b> function will fetch the document identified by the given URL and return it. It returns &quot;undef&quot; if it fails. The $url argument can be either a string or a reference to a URI object.</p>
<p>You will not be able to examine the response code or response headers (like &quot;Content-Type&quot;) when you are accessing the web using this function. If you need that information you should use the full OO interface (see LWP::UserAgent).</p> <h3>head</h3>
<pre>    my $res = head($url);
</pre>
<p>Get document headers. Returns the following 5 values if successful: ($content_type, $document_length, $modified_time, $expires, $server)</p>
<p>Returns an empty list if it fails. In scalar context returns TRUE if successful.</p> <h3>getprint</h3>
<pre>    my $code = getprint($url);
</pre>
<p>Get and print a document identified by a URL. The document is printed to the selected default filehandle for output (normally STDOUT) as data is received from the network. If the request fails, then the status code and message are printed on STDERR. The return value is the HTTP response code.</p> <h3>getstore</h3>
<pre>    my $code = getstore($url, $file)
    my $code = getstore($url, $filehandle)
</pre>
<p>Gets a document identified by a URL and stores it in the file. The return value is the HTTP response code. You may also pass a writeable filehandle or similar, such as a File::Temp object.</p> <h3>mirror</h3>
<pre>    my $code = mirror($url, $file);
</pre>
<p>Get and store a document identified by a URL, using <i>If-modified-since</i>, and checking the <i>Content-Length</i>. Returns the HTTP response code.</p> <h2>STATUS CONSTANTS</h2>
<p>This module also exports the HTTP::Status constants and procedures. You can use them when you check the response code from &quot;getprint&quot; in LWP::Simple, &quot;getstore&quot; in LWP::Simple or &quot;mirror&quot; in LWP::Simple. The constants are:</p>

<pre>   RC_CONTINUE
   RC_SWITCHING_PROTOCOLS
   RC_OK
   RC_CREATED
   RC_ACCEPTED
   RC_NON_AUTHORITATIVE_INFORMATION
   RC_NO_CONTENT
   RC_RESET_CONTENT
   RC_PARTIAL_CONTENT
   RC_MULTIPLE_CHOICES
   RC_MOVED_PERMANENTLY
   RC_MOVED_TEMPORARILY
   RC_SEE_OTHER
   RC_NOT_MODIFIED
   RC_USE_PROXY
   RC_BAD_REQUEST
   RC_UNAUTHORIZED
   RC_PAYMENT_REQUIRED
   RC_FORBIDDEN
   RC_NOT_FOUND
   RC_METHOD_NOT_ALLOWED
   RC_NOT_ACCEPTABLE
   RC_PROXY_AUTHENTICATION_REQUIRED
   RC_REQUEST_TIMEOUT
   RC_CONFLICT
   RC_GONE
   RC_LENGTH_REQUIRED
   RC_PRECONDITION_FAILED
   RC_REQUEST_ENTITY_TOO_LARGE
   RC_REQUEST_URI_TOO_LARGE
   RC_UNSUPPORTED_MEDIA_TYPE
   RC_INTERNAL_SERVER_ERROR
   RC_NOT_IMPLEMENTED
   RC_BAD_GATEWAY
   RC_SERVICE_UNAVAILABLE
   RC_GATEWAY_TIMEOUT
   RC_HTTP_VERSION_NOT_SUPPORTED
</pre> <h2>CLASSIFICATION FUNCTIONS</h2>
<p>The HTTP::Status classification functions are:</p> <h3>is_success</h3>
<pre>    my $bool = is_success($rc);
</pre>
<p>True if response code indicated a successful request.</p> <h3>is_error</h3>
<pre>    my $bool = is_error($rc)
</pre>
<p>True if response code indicated that an error occurred.</p> <h2>CAVEAT</h2>
<p>Note that if you are using both LWP::Simple and the very popular CGI module, you may be importing a &quot;head&quot; function from each module, producing a warning like &quot;Prototype mismatch: sub main::head ($) vs none&quot;. Get around this problem by just not importing LWP::Simple's &quot;head&quot; function, like so:</p>

<pre>        use LWP::Simple qw(!head);
        use CGI qw(:standard);  # then only CGI.pm defines a head()
</pre>
<p>Then if you do need LWP::Simple's &quot;head&quot; function, you can just call it as LWP::Simple::head($url).</p> <h2>SEE ALSO</h2>
<p>LWP, lwpcook, LWP::UserAgent, HTTP::Status, lwp-request, lwp-mirror</p>
