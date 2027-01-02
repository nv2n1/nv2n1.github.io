---
title: "Furl::Response(3)"
name: "furl-response"
section: "3"
letter: "f"
url: "/docs/linux/man/3-furl-response/"
description: "Furl::Response – Response object for Furl"
---

<p>Furl::Response – Response object for Furl</p> <h2>SYNOPSIS</h2>
<pre><code>    my $res = Furl::Response-&gt;new($minor_version, $code, $message, $headers, $content);
    print $res-&gt;status, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This is a HTTP response object in Furl.</p> <h2>CONSTRUCTOR</h2>
<pre>    my $res = Furl::Response-&gt;new($minor_version, $code, $msg, \%headers, $content);
</pre> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>$res-&gt;code</dt> 
 
<dt>$res-&gt;status</dt> 
<dd>Returns HTTP status code.</dd> 
<dt>$res-&gt;message</dt> 
<dd>Returns HTTP status message.</dd> 
<dt>$res-&gt;headers</dt> 
<dd>Returns instance of Furl::Headers</dd> 
<dt>$res-&gt;content</dt> 
 
<dt>$res-&gt;body</dt> 
<dd>Returns response body in scalar.</dd> 
<dt>$res-&gt;decoded_content</dt> 
<dd>This will return the content after any &quot;Content-Encoding&quot; and charsets have been decoded. See HTTP::Message for details</dd> 
<dt>$res-&gt;request</dt> 
<dd>Returns instance of Furl::Request related this response.</dd> 
<dt>$res-&gt;content_length</dt> 
 
<dt>$res-&gt;content_type</dt> 
 
<dt>$res-&gt;content_encoding</dt> 
 
<dt>$res-&gt;header</dt> 
<dd>Shorthand to access Furl::Headers.</dd> 
<dt>$res-&gt;protocol</dt> 
<dd> <pre>    $res-&gt;protocol(); # =&gt; &quot;HTTP/1.1&quot;
    </pre> <p>Returns HTTP protocol in string.</p> </dd> 
<dt>$res-&gt;as_http_response</dt> 
<dd>Make instance of HTTP::Response from Furl::Response.</dd> 
<dt>$res-&gt;<b>to_psgi()</b></dt> 
<dd>Convert object to PSGI response. It's very useful to make proxy.</dd> 
<dt>$res-&gt;<b>as_hashref()</b></dt> 
<dd>Convert response object to HashRef. <p>Format is following:</p>  <pre>    code: Int
    message: Str
    protocol: Str
    headers: ArrayRef[Str]
    content: Str
    </pre> </dd> 
<dt>$res-&gt;is_success</dt> 
<dd>Returns true if status code is 2xx.</dd> 
<dt>$res-&gt;status_line</dt> 
<dd> <pre>    $res-&gt;status_line() # =&gt; &quot;200 OK&quot;
    </pre> <p>Returns status line.</p> </dd> 
<dt>my $headers = $res-&gt;<b>captured_req_headers()</b> : Str</dt> 
<dd>Captured request headers in raw string. <p>This method is only for debugging.</p> <p>You can use this method if you are using &quot;capture_request&quot; parameter is true.</p> </dd> 
<dt>my $content = $res-&gt;<b>captured_req_content()</b> : Str</dt> 
<dd>Captured request content in raw string. <p>This method is only for debugging.</p> <p>You can use this method if you are using &quot;capture_request&quot; parameter is true.</p> </dd>
</dl>
