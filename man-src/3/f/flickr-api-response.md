---
title: "Flickr::API::Response(3)"
name: "flickr-api-response"
section: "3"
letter: "f"
url: "/docs/linux/man/3-flickr-api-response/"
description: "Flickr::API::Response – A response from the flickr API."
---

<p>Flickr::API::Response – A response from the flickr API.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Flickr::API;
  use Flickr::API::Response;
  my $api = Flickr::API-&gt;new({'key' =&gt; 'your_api_key'});
  my $response = $api-&gt;execute_method('flickr.test.echo', {
                'foo' =&gt; 'bar',
                'baz' =&gt; 'quux',
        });
  print "Success: $response-&gt;{success}\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object encapsulates a response from the Flickr API. It's a subclass of HTTP::Response with the following additional keys:</p>

<pre>  {
    'success' =&gt; 1,
    'tree' =&gt; XML::Parser::Lite::Tree,
    'hash' =&gt; Flickr response as a hash,
    'error_code' =&gt; 0,
    'error_message' =&gt; '',
  }
</pre>
<p>The &quot;_request&quot; key contains the request object that this response was generated from. This request will be a Flickr::API::Request object, which is a subclass of &lt;HTTP:Request&gt;.</p>
<p>The &quot;sucess&quot; key contains 1 or 0, indicating whether the request succeeded. If it failed, &quot;error_code&quot; and &quot;error_message&quot; explain what went wrong. If it succeeded, &quot;tree&quot; contains an XML::Parser::Lite::Tree object of the response XML.</p> <h2>METHODS</h2>
<dl> 
<dt>as_tree()</dt> 
<dd>Returns the args passed to flickr with the method that produced this response</dd> 
<dt>as_hash()</dt> 
<dd>Returns the args passed to flickr with the method that produced this response</dd> 
<dt>error_code()</dt> 
<dd>Returns the Flickr Error Code, if any</dd> 
<dt>error_message()</dt> 
<dd>Returns the Flickr Error Message, if any</dd> 
<dt>success()</dt> 
<dd>Returns the success or lack thereof from Flickr</dd> 
<dt>rc()</dt> 
<dd>Returns the Flickr http status code</dd> 
<dt>_propagate_status(\%hash)</dt> 
<dd>Returns the entire response status block as a hashref.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (C) 2004, Cal Henderson, &lt;cal@iamcal.com&gt;</p>
<p>Copyright (C) 2015-2016, Louis B. Moore, &lt;lbmoore@cpan.org&gt; OAuth and accessor methods.</p> <h2>SEE ALSO</h2>
<p>Flickr::API, XML::Parser::Lite</p>
