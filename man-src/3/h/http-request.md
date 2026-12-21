---
title: "HTTP::Request(3)"
name: "http-request"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-request/"
description: "HTTP::Request – HTTP style request message"
---

<p>HTTP::Request – HTTP style request message</p> <h2>VERSION</h2>
<p>version 7.04</p> <h2>SYNOPSIS</h2>
<pre><code> require HTTP::Request;
 $request = HTTP::Request-&gt;new(GET =&gt; 'http://www.example.com/');</code></pre><p>and usually used like this:</p><pre><code> $ua = LWP::UserAgent-&gt;new;
 $response = $ua-&gt;request($request);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTTP::Request&quot; is a class encapsulating HTTP style requests, consisting of a request line, some headers, and a content body. Note that the LWP library uses HTTP style requests even for non-HTTP protocols. Instances of this class are usually passed to the <b>request()</b> method of an &quot;LWP::UserAgent&quot; object.</p>
<p>&quot;HTTP::Request&quot; is a subclass of &quot;HTTP::Message&quot; and therefore inherits its methods. The following additional methods are available:</p>
<dl> 
<dt>$r = HTTP::Request-&gt;new( $method, $uri )</dt> 
 
<dt>$r = HTTP::Request-&gt;new( $method, $uri, $header )</dt> 
 
<dt>$r = HTTP::Request-&gt;new( $method, $uri, $header, $content )</dt> 
<dd>Constructs a new &quot;HTTP::Request&quot; object describing a request on the object $uri using method $method. The $method argument must be a string. The $uri argument can be either a string, or a reference to a &quot;URI&quot; object. The optional $header argument should be a reference to an &quot;HTTP::Headers&quot; object or a plain array reference of key/value pairs. The optional $content argument should be a string of bytes.</dd> 
<dt>$r = HTTP::Request-&gt;parse( $str )</dt> 
<dd>This constructs a new request object by parsing the given string.</dd> 
<dt>$r-&gt;method</dt> 
 
<dt>$r-&gt;method( $val )</dt> 
<dd>This is used to get/set the method attribute. The method should be a short string like &quot;DELETE&quot;, &quot;GET&quot;, &quot;HEAD&quot;, &quot;OPTIONS&quot;, &quot;PATCH&quot;, &quot;POST&quot;, &quot;PUT&quot; or &quot;QUERY&quot;.</dd> 
<dt>$r-&gt;uri</dt> 
 
<dt>$r-&gt;uri( $val )</dt> 
<dd>This is used to get/set the uri attribute. The $val can be a reference to a URI object or a plain string. If a string is given, then it should be parsable as an absolute URI.</dd> 
<dt>$r-&gt;header( $field )</dt> 
 
<dt>$r-&gt;header( $field =&gt; $value )</dt> 
<dd>This is used to get/set header values and it is inherited from &quot;HTTP::Headers&quot; via &quot;HTTP::Message&quot;. See HTTP::Headers for details and other similar methods that can be used to access the headers.</dd> 
<dt>$r-&gt;accept_decodable</dt> 
<dd>This will set the &quot;Accept-Encoding&quot; header to the list of encodings that <b>decoded_content()</b> can decode.</dd> 
<dt>$r-&gt;content</dt> 
 
<dt>$r-&gt;content( $bytes )</dt> 
<dd>This is used to get/set the content and it is inherited from the &quot;HTTP::Message&quot; base class. See HTTP::Message for details and other methods that can be used to access the content. <p>Note that the content should be a string of bytes. Strings in perl can contain characters outside the range of a byte. The &quot;Encode&quot; module can be used to turn such strings into a string of bytes.</p> </dd> 
<dt>$r-&gt;as_string</dt> 
 
<dt>$r-&gt;as_string( $eol )</dt> 
<dd>Method returning a textual representation of the request.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Creating requests to be sent with LWP::UserAgent or others can be easy. Here are a few examples.</p> <h3>Simple POST</h3>
<p>Here, we'll create a simple POST request that could be used to send JSON data to an endpoint.</p>

<pre>    #!/usr/bin/env perl
    use strict;
    use warnings;
    use HTTP::Request ();
    use JSON::MaybeXS qw(encode_json);
    my $url = 'https://www.example.com/api/user/123';
    my $header = ['Content-Type' =&gt; 'application/json; charset=UTF-8'];
    my $data = {foo =&gt; 'bar', baz =&gt; 'quux'};
    my $encoded_data = encode_json($data);
    my $r = HTTP::Request-&gt;new('POST', $url, $header, $encoded_data);
    # at this point, we could send it via LWP::UserAgent
    # my $ua = LWP::UserAgent-&gt;new();
    # my $res = $ua-&gt;request($r);
</pre> <h3>Batch POST Request</h3>
<p>Some services, like Google, allow multiple requests to be sent in one batch. &lt;https://developers.google.com/drive/v3/web/batch&gt; for example. Using the &quot;add_part&quot; method from HTTP::Message makes this simple.</p>

<pre>    #!/usr/bin/env perl
    use strict;
    use warnings;
    use HTTP::Request ();
    use JSON::MaybeXS qw(encode_json);
    my $auth_token = 'auth_token';
    my $batch_url = 'https://www.googleapis.com/batch';
    my $url = 'https://www.googleapis.com/drive/v3/files/fileId/permissions?fields=id';
    my $url_no_email = 'https://www.googleapis.com/drive/v3/files/fileId/permissions?fields=id&amp;sendNotificationEmail=false';
    # generate a JSON post request for one of the batch entries
    my $req1 = build_json_request($url, {
        emailAddress =&gt; 'example@appsrocks.com',
        role =&gt; &quot;writer&quot;,
        type =&gt; &quot;user&quot;,
    });
    # generate a JSON post request for one of the batch entries
    my $req2 = build_json_request($url_no_email, {
        domain =&gt; &quot;appsrocks.com&quot;,
        role =&gt; &quot;reader&quot;,
        type =&gt; &quot;domain&quot;,
    });
    # generate a multipart request to send all of the other requests
    my $r = HTTP::Request-&gt;new('POST', $batch_url, [
        'Accept-Encoding' =&gt; 'gzip',
        # if we don't provide a boundary here, HTTP::Message will generate
        # one for us. We could use UUID::uuid() here if we wanted.
        'Content-Type' =&gt; 'multipart/mixed; boundary=END_OF_PART'
    ]);
    # add the two POST requests to the main request
    $r-&gt;add_part($req1, $req2);
    # at this point, we could send it via LWP::UserAgent
    # my $ua = LWP::UserAgent-&gt;new();
    # my $res = $ua-&gt;request($r);
    exit();
    sub build_json_request {
        my ($url, $href) = @_;
        my $header = ['Authorization' =&gt; &quot;Bearer $auth_token&quot;, 'Content-Type' =&gt; 'application/json; charset=UTF-8'];
        return HTTP::Request-&gt;new('POST', $url, $header, encode_json($href));
    }
</pre> <h2>SEE ALSO</h2>
<p>HTTP::Headers, HTTP::Message, HTTP::Request::Common, HTTP::Response</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1994 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
