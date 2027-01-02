---
title: "REST::Client(3)"
name: "rest-client"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rest-client/"
description: "REST::Client – A simple client for interacting with RESTful http/https resources"
---

<p>REST::Client – A simple client for interacting with RESTful http/https resources</p> <h2>VERSION</h2>
<p>version 281</p> <h2>SYNOPSIS</h2>
<pre><code> use REST::Client;
 
 #The basic use case
 my $client = REST::Client-&gt;new();
 $client-&gt;GET('http://example.com/dir/file.xml');
 print $client-&gt;responseContent();
  
 #A host can be set for convienience
 $client-&gt;setHost('http://example.com');
 $client-&gt;PUT('/dir/file.xml', '&lt;example&gt;new content&lt;/example&gt;');
 if( $client-&gt;responseCode() eq '200' ){
     print "Updated\n";
 }
  
 #custom request headers may be added
 $client-&gt;addHeader('CustomHeader', 'Value');
  
 #response headers may be gathered
 print $client-&gt;responseHeader('ResponseHeader');
  
 #X509 client authentication
 $client-&gt;setCert('/path/to/ssl.crt');
 $client-&gt;setKey('/path/to/ssl.key');
  
 #add a CA to verify server certificates
 $client-&gt;setCa('/path/to/ca.file');
  
 #you may set a timeout on requests, in seconds
 $client-&gt;setTimeout(10);
  
 #options may be passed as well as set
 $client = REST::Client-&gt;new({
         host    =&gt; 'https://example.com',
         cert    =&gt; '/path/to/ssl.crt',
         key     =&gt; '/path/to/ssl.key',
         ca      =&gt; '/path/to/ca.file',
         timeout =&gt; 10,
     });
 $client-&gt;GET('/dir/file', {CustomHeader =&gt; 'Value'});
  
 # Requests can be specificed directly as well
 $client-&gt;request('GET', '/dir/file', 'request body content', {CustomHeader =&gt; 'Value'});
 # Requests can optionally automatically follow redirects and auth, defaults to
 # false 
 $client-&gt;setFollow(1);
 #It is possible to access the L&lt;LWP::UserAgent&gt; object REST::Client is using to
 #make requests, and set advanced options on it, for instance:
 $client-&gt;getUseragent()-&gt;proxy(['http'], 'http://proxy.example.com/');
  
 # request responses can be written directly to a file 
 $client-&gt;setContentFile( "FileName" );
 # or call back method
 $client-&gt;setContentFile( \&amp;callback_method );
 # see LWP::UserAgent for how to define callback methods</code></pre><h2>DESCRIPTION</h2>
<p>REST::Client provides a simple way to interact with HTTP RESTful resources.</p> <h2>METHODS</h2> <h3>Construction and setup</h3>
<p><i>new ( [%$config] )</i></p>
<p>Construct a new REST::Client. Takes an optional hash or hash reference or config flags. Each config flag also has get/set accessors of the form getHost/setHost, getUseragent/setUseragent, etc. These can be called on the instantiated object to change or check values.</p>
<p>The config flags are:</p>
<dl> 
<dt>host</dt> 
<dd>A default host that will be prepended to all requests using relative URLs. Allows you to just specify the path when making requests. <p>The default is undef - you must include the host in your requests.</p> </dd> 
<dt>timeout</dt> 
<dd>A timeout in seconds for requests made with the client. After the timeout the client will return a 500. <p>The default is 5 minutes.</p> </dd> 
<dt>cert</dt> 
<dd>The path to a X509 certificate file to be used for client authentication. <p>The default is to not use a certificate/key pair.</p> </dd> 
<dt>key</dt> 
<dd>The path to a X509 key file to be used for client authentication. <p>The default is to not use a certificate/key pair.</p> </dd> 
<dt>ca</dt> 
<dd>The path to a certificate authority file to be used to verify host certificates. <p>The default is to not use a certificates authority.</p> </dd> 
<dt>pkcs12</dt> 
<dd>The path to a PKCS12 certificate to be used for client authentication.</dd> 
<dt>pkcs12password</dt> 
<dd>The password for the PKCS12 certificate specified with 'pkcs12'.</dd> 
<dt>follow</dt> 
<dd>Boolean that determins whether REST::Client attempts to automatically follow redirects/authentication. <p>The default is false.</p> </dd> 
<dt>useragent</dt> 
<dd>An LWP::UserAgent object, ready to make http requests. <p>REST::Client will provide a default for you if you do not set this.</p> </dd>
</dl>
<p><i>addHeader ( </i><i>$header_name</i><i>, </i><i>$value</i><i> )</i></p>
<p>Add a custom header to any requests made by this client.</p>
<p><i>buildQuery ( [...] )</i></p>
<p>A convienience wrapper around URI::query_form for building query strings from a variety of data structures. See URI</p>
<p>Returns a scalar query string for use in URLs.</p> <h3>Request Methods</h3>
<p>Each of these methods makes an HTTP request, sets the internal state of the object, and returns the object.</p>
<p>They can be combined with the response methods, such as:</p>

<pre> print $client-&gt;GET('/search/?q=foobar')-&gt;responseContent();
</pre>
<p><i>GET ( </i><i>$url</i><i>, [%$headers] )</i></p>
<p>Preform an HTTP GET to the resource specified. Takes an optional hashref of custom request headers.</p>
<p><i>PUT ($url, [$body_content, %$headers] )</i></p>
<p>Preform an HTTP PUT to the resource specified. Takes an optional body content and hashref of custom request headers.</p>
<p><i>PATCH ( </i><i>$url</i><i>, [$body_content, %$headers] )</i></p>
<p>Preform an HTTP PATCH to the resource specified. Takes an optional body content and hashref of custom request headers.</p>
<p><i>POST ( </i><i>$url</i><i>, [$body_content, %$headers] )</i></p>
<p>Preform an HTTP POST to the resource specified. Takes an optional body content and hashref of custom request headers.</p>
<p><i>DELETE ( </i><i>$url</i><i>, [%$headers] )</i></p>
<p>Preform an HTTP DELETE to the resource specified. Takes an optional hashref of custom request headers.</p>
<p><i>OPTIONS ( </i><i>$url</i><i>, [%$headers] )</i></p>
<p>Preform an HTTP OPTIONS to the resource specified. Takes an optional hashref of custom request headers.</p>
<p><i>HEAD ( </i><i>$url</i><i>, [%$headers] )</i></p>
<p>Preform an HTTP HEAD to the resource specified. Takes an optional hashref of custom request headers.</p>
<p><i>request ( </i><i>$method</i><i>, </i><i>$url</i><i>, [$body_content, %$headers] )</i></p>
<p>Issue a custom request, providing all possible values.</p> <h3>Response Methods</h3>
<p>Use these methods to gather information about the last requset performed.</p>
<p><i>responseCode ()</i></p>
<p>Return the HTTP response code of the last request</p>
<p><i>responseContent ()</i></p>
<p>Return the response body content of the last request</p>
<p><i></i><b><i>responseHeaders()</i></b><i></i></p>
<p>Returns a list of HTTP header names from the last response</p>
<p><i>responseHeader ( </i><i>$header</i><i> )</i></p>
<p>Return a HTTP header from the last response</p>
<p><i>responseXpath ()</i></p>
<p>A convienience wrapper that returns a XML::LibXML xpath context for the body content. Assumes the content is XML.</p> <h2>TODO</h2>
<p>Caching, content-type negotiation, readable handles for body content.</p> <h2>AUTHORS</h2>
<ul> <li>Miles Crawford &lt;mcrawfor@cpan.org&gt;</li> <li>Kevin L. Kane &lt;kkane@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Miles Crawford.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
