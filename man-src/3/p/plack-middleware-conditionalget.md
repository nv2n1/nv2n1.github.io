---
title: "Plack::Middleware::ConditionalGET(3)"
name: "plack-middleware-conditionalget"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-conditionalget/"
description: "Plack::Middleware::ConditionalGET – Middleware to enable conditional GET"
---

<p>Plack::Middleware::ConditionalGET – Middleware to enable conditional GET</p> <h2>SYNOPSIS</h2>
<pre><code>  builder {
      enable "ConditionalGET";
      ....
  };</code></pre><h2>DESCRIPTION</h2>
<p>This middleware enables conditional GET and HEAD using &quot;If-None-Match&quot; and &quot;If-Modified-Since&quot; header. The application should set either or both of &quot;Last-Modified&quot; or &quot;ETag&quot; response headers per RFC 2616. When either of the conditions is met, the response body is set to be zero length and the status is set to 304 Not Modified.</p> <h2>SEE ALSO</h2>
<p>Rack::ConditionalGet</p>
