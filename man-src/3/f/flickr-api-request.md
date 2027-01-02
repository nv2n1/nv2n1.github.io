---
title: "Flickr::API::Request(3)"
name: "flickr-api-request"
section: "3"
letter: "f"
url: "/docs/linux/man/3-flickr-api-request/"
description: "Flickr::API::Request – A request to the Flickr API"
---

<p>Flickr::API::Request – A request to the Flickr API</p> <h2>SYNOPSIS</h2>
<h3>Using the OAuth form:</h3><pre><code>  use Flickr::API;
  use Flickr::API::Request;
  my $api = Flickr::API-&gt;new({'consumer_key' =&gt; 'your_api_key'});
  my $request = Flickr::API::Request-&gt;new({
      'method' =&gt; $method,
      'args' =&gt; {},
  });
  my $response = $api-&gt;execute_request($request);</code></pre><h3>Using the original Flickr form:</h3><pre><code>  use Flickr::API;
  use Flickr::API::Request;
  my $api = Flickr::API-&gt;new({'key' =&gt; 'your_api_key'});
  my $request = Flickr::API::Request-&gt;new({
      'method' =&gt; $method,
      'args' =&gt; {},
  });
  my $response = $api-&gt;execute_request($request);</code></pre><h2>DESCRIPTION</h2>
<p>This object encapsulates a request to the Flickr API.</p>
<p>&quot;Flickr::API::Request&quot; is a subclass of HTTP::Request, so you can access any of the request parameters and tweak them yourself. The content, content-type header and content-length header are all built from the 'args' list by the Flickr::API::execute_request() method.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004, Cal Henderson, &lt;cal@iamcal.com&gt;</p>
<p>OAuth patches and additions Copyright (C) 2014-2016, Louis B. Moore &lt;lbmoore@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Flickr::API. Net::OAuth,</p>
