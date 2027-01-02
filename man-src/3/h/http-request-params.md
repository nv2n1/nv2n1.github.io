---
title: "HTTP::Request::Params(3)"
name: "http-request-params"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-request-params/"
description: "HTTP::Request::Params – Retrieve GET/POST Parameters from HTTP Requests"
---

<p>HTTP::Request::Params – Retrieve GET/POST Parameters from HTTP Requests</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Request::Params;
  
  my $http_request = read_request();
  my $parse_params = HTTP::Request::Params-&gt;new({
                       req =&gt; $http_request,
                     });
  my $params       = $parse_params-&gt;params;</code></pre><h2>DESCRIPTION</h2>
<p>This software does all the dirty work of parsing HTTP Requests to find incoming query parameters.</p> <h3>new</h3>
<pre>  my $parser = HTTP::Request::Params-&gt;new({
                  req =&gt; $http_request,
               });
</pre>
<p>&quot;req&quot; - This required argument is either an &quot;HTTP::Request&quot; object or a string containing an entier HTTP Request.</p>
<p>Incoming query parameters come from two places. The first place is the &quot;query&quot; portion of the URL. Second is the content portion of an HTTP request as is the case when parsing a POST request, for example.</p> <h3>params</h3>
<pre>  my $params = $parser-&gt;params;
</pre>
<p>Returns a hash reference containing all the parameters. The keys in this hash are the names of the parameters. Values are the values associated with those parameters in the incoming query. For parameters with multiple values, the value in this hash will be a list reference. This is the same behaviour as the &quot;CGI&quot; module's &quot;Vars()&quot; function.</p> <h3>req</h3>
<pre>  my $req_object = $parser-&gt;req;
</pre>
<p>Returns the &quot;HTTP::Request&quot; object.</p> <h3>mime</h3>
<pre>  my $mime_object = $parser-&gt;mime;
</pre>
<p>Returns the &quot;Email::MIME&quot; object.</p>
<p>Now, you may be wondering why we're dealing with an &quot;Email::MIME&quot; object. The answer is simple. It's an amazing parser for MIME compliant messages, and RFC 822 compliant messages. When parsing incoming POST data, especially file uploads, &quot;Email::MIME&quot; is the perfect fit. It's fast and light.</p> <h2>SEE ALSO</h2>
<p>&quot;HTTP::Daemon&quot;, HTTP::Request, Email::MIME, CGI, perl.</p> <h2>AUTHOR</h2>
<p>Casey West, &lt;<i>casey@geeknest.com</i>&gt;. Ian Stuart, &lt;<i>Ian.Stuart@ed.ac.uk</i>&gt;.</p> <h2>COPYRIGHT</h2>
<pre>  Copyright (c) 2015 Casey West.  All rights reserved.
  This module is free software; you can redistribute it and/or modify it
  under the same terms as Perl itself.
</pre>
