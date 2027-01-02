---
title: "Furl::Request(3)"
name: "furl-request"
section: "3"
letter: "f"
url: "/docs/linux/man/3-furl-request/"
description: "Furl::Request – Request object for Furl"
---

<p>Furl::Request – Request object for Furl</p> <h2>SYNOPSIS</h2>
<pre><code>    my $f = Furl-&gt;new;
    my $req = Furl::Request-&gt;new($method, $uri, $headers, $content);
    my $res = $f-&gt;request($req);
    print $req-&gt;request_line, "\n";
    my $http_req = $req-&gt;as_http_request;
    my $req_hash = $req-&gt;as_hashref;</code></pre><h2>DESCRIPTION</h2>
<p>This is a HTTP request object in Furl.</p> <h2>CONSTRUCTOR</h2>
<pre>    my $req = Furl::Request-&gt;new($method, $uri);
    # or
    my $req = Furl::Request-&gt;new($method, $uri, \%headers);
    # or
    my $req = Furl::Request-&gt;new($method, $uri, \%headers, $content);
    # and
    my $req = Furl::Request-&gt;parse($http_request_raw_string);
</pre> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>$req-&gt;method($method)</dt> 
<dd>Gets/Sets HTTP request method</dd> 
<dt>$req-&gt;uri($uri)</dt> 
<dd>Gets/Sets request URI</dd> 
<dt>$req-&gt;headers($headers)</dt> 
<dd>Gets/Sets instance of Furl::Headers</dd> 
<dt>$req-&gt;content($content)</dt> 
 
<dt>$req-&gt;body($content)</dt> 
<dd>Gets/Sets request body in scalar.</dd> 
<dt>$req-&gt;protocol($protocol)</dt> 
<dd> <pre>    $req-&gt;protocol('HTTP/1.1');
    print $req-&gt;protocol; #=&gt; &quot;HTTP/1.1&quot;
    </pre> <p>Gets/Sets HTTP protocol in string.</p> </dd> 
<dt>$req-&gt;content_length</dt> 
 
<dt>$req-&gt;content_type</dt> 
 
<dt>$req-&gt;header</dt> 
<dd>Shorthand to access Furl::Headers.</dd> 
<dt>$req-&gt;as_http_request</dt> 
<dd>Make instance of HTTP::Request from Furl::Request.</dd> 
<dt>$req-&gt;as_hashref</dt> 
<dd>Convert request object to HashRef. <p>Format is following:</p>  <pre>    method: Str
    uri: Str
    protocol: Str
    headers: ArrayRef[Str]
    content: Str
    </pre> </dd> 
<dt>$req-&gt;request_line</dt> 
<dd> <pre>    print $req-&gt;request_line; #=&gt; &quot;GET / HTTP/1.1&quot;
    </pre> <p>Returns HTTP request line.</p> </dd>
</dl>
