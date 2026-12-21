---
title: "HTTP::Response(3)"
name: "http-response"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-response/"
description: "HTTP::Response – HTTP style response message"
---

<p>HTTP::Response – HTTP style response message</p> <h2>VERSION</h2>
<p>version 7.04</p> <h2>SYNOPSIS</h2>
<p>Response objects are returned by the request() method of the "LWP::UserAgent":</p><pre><code>    # ...
    $response = $ua-&gt;request($request);
    if ($response-&gt;is_success) {
        print $response-&gt;decoded_content;
    }
    else {
        print STDERR $response-&gt;status_line, "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;HTTP::Response&quot; class encapsulates HTTP style responses. A response consists of a response line, some headers, and a content body. Note that the LWP library uses HTTP style responses even for non-HTTP protocol schemes. Instances of this class are usually created and returned by the <b>request()</b> method of an &quot;LWP::UserAgent&quot; object.</p>
<p>&quot;HTTP::Response&quot; is a subclass of &quot;HTTP::Message&quot; and therefore inherits its methods. The following additional methods are available:</p>
<dl> 
<dt>$r = HTTP::Response-&gt;new( $code )</dt> 
 
<dt>$r = HTTP::Response-&gt;new( $code, $msg )</dt> 
 
<dt>$r = HTTP::Response-&gt;new( $code, $msg, $header )</dt> 
 
<dt>$r = HTTP::Response-&gt;new( $code, $msg, $header, $content )</dt> 
<dd>Constructs a new &quot;HTTP::Response&quot; object describing a response with response code $code and optional message $msg. The optional $header argument should be a reference to an &quot;HTTP::Headers&quot; object or a plain array reference of key/value pairs. The optional $content argument should be a string of bytes. The meanings of these arguments are described below.</dd> 
<dt>$r = HTTP::Response-&gt;parse( $str )</dt> 
<dd>This constructs a new response object by parsing the given string.</dd> 
<dt>$r-&gt;code</dt> 
 
<dt>$r-&gt;code( $code )</dt> 
<dd>This is used to get/set the code attribute. The code is a 3 digit number that encode the overall outcome of an HTTP response. The &quot;HTTP::Status&quot; module provide constants that provide mnemonic names for the code attribute.</dd> 
<dt>$r-&gt;message</dt> 
 
<dt>$r-&gt;message( $message )</dt> 
<dd>This is used to get/set the message attribute. The message is a short human readable single line string that explains the response code.</dd> 
<dt>$r-&gt;header( $field )</dt> 
 
<dt>$r-&gt;header( $field =&gt; $value )</dt> 
<dd>This is used to get/set header values and it is inherited from &quot;HTTP::Headers&quot; via &quot;HTTP::Message&quot;. See HTTP::Headers for details and other similar methods that can be used to access the headers.</dd> 
<dt>$r-&gt;content</dt> 
 
<dt>$r-&gt;content( $bytes )</dt> 
<dd>This is used to get/set the raw content and it is inherited from the &quot;HTTP::Message&quot; base class. See HTTP::Message for details and other methods that can be used to access the content.</dd> 
<dt>$r-&gt;decoded_content( %options )</dt> 
<dd>This will return the content after any &quot;Content-Encoding&quot; and charsets have been decoded. See HTTP::Message for details.</dd> 
<dt>$r-&gt;request</dt> 
 
<dt>$r-&gt;request( $request )</dt> 
<dd>This is used to get/set the request attribute. The request attribute is a reference to the request that caused this response. It does not have to be the same request passed to the $ua-&gt;<b>request()</b> method, because there might have been redirects and authorization retries in between.</dd> 
<dt>$r-&gt;previous</dt> 
 
<dt>$r-&gt;previous( $response )</dt> 
<dd>This is used to get/set the previous attribute. The previous attribute is used to link together chains of responses. You get chains of responses if the first response is redirect or unauthorized. The value is &quot;undef&quot; if this is the first response in a chain. <p>Note that the method $r-&gt;redirects is provided as a more convenient way to access the response chain.</p> </dd> 
<dt>$r-&gt;status_line</dt> 
<dd>Returns the string &quot;&lt;code&gt; &lt;message&gt;&quot;. If the message attribute is not set then the official name of &lt;code&gt; (see HTTP::Status) is substituted.</dd> 
<dt>$r-&gt;base</dt> 
<dd>Returns the base URI for this response. The return value will be a reference to a URI object. <p>The base URI is obtained from one the following sources (in priority order):</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Embedded in the document content, for instance &lt;BASE HREF=&quot;...&quot;&gt; in HTML documents.</dd> 
<dt>2.</dt> 
<dd>A &quot;Content-Base:&quot; header in the response. <p>For backwards compatibility with older HTTP implementations we will also look for the &quot;Base:&quot; header.</p> </dd> 
<dt>3.</dt> 
<dd>The URI used to request this response. This might not be the original URI that was passed to $ua-&gt;<b>request()</b> method, because we might have received some redirect responses first.</dd>
</dl> <p>If none of these sources provide an absolute URI, undef is returned.</p>
<p><b>Note</b>: previous versions of HTTP::Response would also consider a &quot;Content-Location:&quot; header, as RFC 2616 &lt;https://www.rfc-editor.org/rfc/rfc2616&gt; said it should be. But this was never widely implemented by browsers, and now RFC 7231 &lt;https://www.rfc-editor.org/rfc/rfc7231&gt; says it should no longer be considered.</p>
<p>When the LWP protocol modules produce the HTTP::Response object, then any base URI embedded in the document (step 1) will already have initialized the &quot;Content-Base:&quot; header. (See &quot;parse_head&quot; in LWP::UserAgent). This means that this method only performs the last 2 steps (the content is not always available either).</p> <dl> 
<dt>$r-&gt;filename</dt> 
<dd>Returns a filename for this response. Note that doing sanity checks on the returned filename (eg. removing characters that cannot be used on the target filesystem where the filename would be used, and laundering it for security purposes) are the caller's responsibility; the only related thing done by this method is that it makes a simple attempt to return a plain filename with no preceding path segments. <p>The filename is obtained from one the following sources (in priority order):</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>A &quot;Content-Disposition:&quot; header in the response. Proper decoding of RFC 2047 encoded filenames requires the &quot;MIME::QuotedPrint&quot; (for &quot;Q&quot; encoding), &quot;MIME::Base64&quot; (for &quot;B&quot; encoding), and &quot;Encode&quot; modules.</dd> 
<dt>2.</dt> 
<dd>A &quot;Content-Location:&quot; header in the response.</dd> 
<dt>3.</dt> 
<dd>The URI used to request this response. This might not be the original URI that was passed to $ua-&gt;<b>request()</b> method, because we might have received some redirect responses first.</dd>
</dl> <p>If a filename cannot be derived from any of these sources, undef is returned.</p> <dl> 
<dt>$r-&gt;as_string</dt> 
 
<dt>$r-&gt;as_string( $eol )</dt> 
<dd>Returns a textual representation of the response.</dd> 
<dt>$r-&gt;is_info</dt> 
 
<dt>$r-&gt;is_success</dt> 
 
<dt>$r-&gt;is_redirect</dt> 
 
<dt>$r-&gt;is_error</dt> 
 
<dt>$r-&gt;is_client_error</dt> 
 
<dt>$r-&gt;is_server_error</dt> 
<dd>These methods indicate if the response was informational, successful, a redirection, or an error. See HTTP::Status for the meaning of these.</dd> 
<dt>$r-&gt;error_as_HTML</dt> 
<dd>Returns a string containing a complete HTML document indicating what error occurred. This method should only be called when $r-&gt;is_error is TRUE.</dd> 
<dt>$r-&gt;redirects</dt> 
<dd>Returns the list of redirect responses that lead up to this response by following the $r-&gt;previous chain. The list order is oldest first. <p>In scalar context return the number of redirect responses leading up to this one.</p> </dd> 
<dt>$r-&gt;current_age</dt> 
<dd>Calculates the &quot;current age&quot; of the response as specified by RFC 2616 section 13.2.3. The age of a response is the time since it was sent by the origin server. The returned value is a number representing the age in seconds.</dd> 
<dt>$r-&gt;freshness_lifetime( %opt )</dt> 
<dd>Calculates the &quot;freshness lifetime&quot; of the response as specified by RFC 2616 section 13.2.4. The &quot;freshness lifetime&quot; is the length of time between the generation of a response and its expiration time. The returned value is the number of seconds until expiry. <p>If the response does not contain an &quot;Expires&quot; or a &quot;Cache-Control&quot; header, then this function will apply some simple heuristic based on the &quot;Last-Modified&quot; header to determine a suitable lifetime. The following options might be passed to control the heuristics:</p> </dd>
</dl> <dl> 
<dt>heuristic_expiry =&gt; $bool</dt> 
<dd>If passed as a FALSE value, don't apply heuristics and just return &quot;undef&quot; when &quot;Expires&quot; or &quot;Cache-Control&quot; is lacking.</dd> 
<dt>h_lastmod_fraction =&gt; $num</dt> 
<dd>This number represent the fraction of the difference since the &quot;Last-Modified&quot; timestamp to make the expiry time. The default is 0.10, the suggested typical setting of 10% in RFC 2616.</dd> 
<dt>h_min =&gt; $sec</dt> 
<dd>This is the lower limit of the heuristic expiry age to use. The default is 60 (1 minute).</dd> 
<dt>h_max =&gt; $sec</dt> 
<dd>This is the upper limit of the heuristic expiry age to use. The default is 86400 (24 hours).</dd> 
<dt>h_default =&gt; $sec</dt> 
<dd>This is the expiry age to use when nothing else applies. The default is 3600 (1 hour) or &quot;h_min&quot; if greater.</dd>
</dl> 
<dl> 
<dt>$r-&gt;is_fresh( %opt )</dt> 
<dd>Returns TRUE if the response is fresh, based on the values of <b>freshness_lifetime()</b> and <b>current_age()</b>. If the response is no longer fresh, then it has to be re-fetched or re-validated by the origin server. <p>Options might be passed to control expiry heuristics, see the description of <b>freshness_lifetime()</b>.</p> </dd> 
<dt>$r-&gt;fresh_until( %opt )</dt> 
<dd>Returns the time (seconds since epoch) when this entity is no longer fresh. <p>Options might be passed to control expiry heuristics, see the description of <b>freshness_lifetime()</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Headers, HTTP::Message, HTTP::Status, HTTP::Request</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1994 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
