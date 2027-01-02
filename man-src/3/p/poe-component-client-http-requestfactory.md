---
title: "POE::Component::Client::HTTP::RequestFactory(3)"
name: "poe-component-client-http-requestfactory"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-http-requestfactory/"
description: "POE::Component::Client::HTTP::RequestFactory – an HTTP request factory object"
---

<p>POE::Component::Client::HTTP::RequestFactory – an HTTP request factory object</p> <h2>VERSION</h2>
<p>version 0.949</p> <h2>SYNOPSIS</h2>
<pre><code>  # Used internally by POE::Component::Client::HTTP</code></pre><h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Create a new request factory object. It expects its parameters in a hashref.</p>
<p>The following parameters are accepted. They are explained in detail in POE::Component::Client::HTTP.</p>
<ul> <li>Agent</li> <li>MaxSize</li> <li>Streaming</li> <li>Protocol</li> <li>From</li> <li>CookieJar</li> <li>NoProxy</li> <li>Proxy</li> <li>FollowRedirects</li> <li>Timeout</li>
</ul> <h2>METHODS</h2> <h3>timeout [$timeout]</h3>
<p>Method that lets you query and/or change the timeout value for requests created by this factory.</p> <h3>is_streaming</h3>
<p>Accessor for the Streaming parameter</p> <h3>agent</h3>
<p>Accessor to the Agent parameter</p> <h3>from</h3>
<p>getter/setter for the From parameter</p> <h3>create_request</h3>
<p>Creates a new POE::Component::Client::HTTP::Request</p> <h3>max_response_size</h3>
<p>Method to retrieve the maximum size of a response, as set by the &quot;MaxSize&quot; parameter to Client::HTTP's &quot;spawn()&quot; method.</p> <h3>block_size</h3>
<p>Accessor for the Streaming parameter</p> <h3>frob_cookies $response</h3>
<p>Store the cookies from the HTTP::Response parameter passed into our cookie jar</p> <h3>max_redirect_count [$count]</h3>
<p>Function to get/set the maximum number of redirects to follow automatically. This allows you to retrieve or modify the value you passed with the FollowRedirects parameter to Client::HTTP's &quot;spawn&quot; method.</p> <h3>parse_proxy $proxy</h3>
<p>This static method is used for parsing proxies. The $proxy can be array reference like [host, port] or comma separated string like &quot;http://1.2.3.4:80/,http://2.3.4.5:80/&quot;.</p>
<p><b>parse_proxy()</b> returns an array reference of two-element tuples (also array ferences), each containing a host and a port:</p>

<pre>  [ [ host1, port1 ],
    [ host2, port2 ],
    ...
  ]
</pre>
