---
title: "Plack::Middleware::HTTPExceptions(3)"
name: "plack-middleware-httpexceptions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-httpexceptions/"
description: "Plack::Middleware::HTTPExceptions – Catch HTTP exceptions"
---

<p>Plack::Middleware::HTTPExceptions – Catch HTTP exceptions</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Exception;
  my $app = sub {
      # ...
      HTTP::Exception::500-&gt;throw;
  };
  builder {
      enable "HTTPExceptions", rethrow =&gt; 1;
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::HTTPExceptions is a PSGI middleware component to catch exceptions from applications that can be translated into HTTP status codes.</p>
<p>Your application is supposed to throw an object that implements a &quot;code&quot; method which returns the HTTP status code, such as 501 or 404. This middleware catches them and creates a valid response out of the code. If the &quot;code&quot; method returns a code that is not an HTTP redirect or error code (3xx, 4xx, or 5xx), the exception will be rethrown.</p>
<p>The exception object may also implement &quot;as_string&quot; or overload stringification to represent the text of the error. The text defaults to the status message of the error code, such as <i>Service Unavailable</i> for 503.</p>
<p>Finally, the exception object may implement &quot;as_psgi&quot;, and the result of this will be returned directly as the PSGI response.</p>
<p>If the code is in the 3xx range and the exception implements the 'location' method (HTTP::Exception::3xx does), the Location header will be set in the response, so you can do redirects this way.</p>
<p>There are CPAN modules HTTP::Exception and HTTP::Throwable, and they are perfect to throw from your application to let this middleware catch and display, but you can also implement your own exception class to throw.</p>
<p>If the thrown exception is not an object that implements either a &quot;code&quot; or an &quot;as_psgi&quot; method, a 500 error will be returned, and the exception is printed to the psgi.errors stream. Alternatively, you can pass a true value for the &quot;rethrow&quot; parameter for this middleware, and the exception will instead be rethrown. This is enabled by default when &quot;PLACK_ENV&quot; is set to &quot;development&quot;, so that the StackTrace middleware can catch it instead.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>paste.httpexceptions HTTP::Exception HTTP::Throwable</p>
