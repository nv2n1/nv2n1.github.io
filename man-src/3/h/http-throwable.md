---
title: "HTTP::Throwable(3)"
name: "http-throwable"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-throwable/"
description: "HTTP::Throwable – a set of strongly-typed, PSGI-friendly HTTP 1.1 exception libraries"
---

<p>HTTP::Throwable – a set of strongly-typed, PSGI-friendly HTTP 1.1 exception libraries</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>SYNOPSIS</h2>
<p>ACHTUNG: The interface for HTTP::Throwable has changed significantly between 0.005 and 0.010. Further backward incompatibilities may appear in the next few weeks, as the interface is refined. This notice will be removed when it has stabilized.</p><p>Actually, you probably want to use HTTP::Throwable::Factory, so here's a sample of how that works:</p><pre><code>  use HTTP::Throwable::Factory qw(http_throw http_exception);
  # you can just throw a generic exception...
  HTTP::Throwable::Factory-&gt;throw({
      status_code =&gt; 500,
      reason      =&gt; 'Internal Server Error',
      message     =&gt; 'Something has gone very wrong!'
  });
  # or with a little sugar...
  http_throw({
      status_code =&gt; 500,
      reason      =&gt; 'Internal Server Error',
      message     =&gt; 'Something has gone very wrong!'
  });
  # ...but it's much more convenient to throw well-defined exceptions, like
  # this:
  http_throw(InternalServerError =&gt; {
    message =&gt; 'Something has gone very wrong!',
  });
  # or you can use the exception objects as PSGI apps:
  builder {
      mount '/old' =&gt; http_exception(MovedPermanently =&gt; { location =&gt; '/new' }),
      # ...
  };</code></pre><h2>DESCRIPTION</h2>
<p>HTTP-Throwable provides a set of strongly-typed, PSGI-friendly exception implementations corresponding to the HTTP error status code (4xx-5xx) as well as the redirection codes (3xx).</p>
<p>This particular package (HTTP::Throwable) is the shared role for all the exceptions involved. It's not intended that you use HTTP::Throwable directly, although you can, and instructions for using it correctly are given below. Instead, you probably want to use HTTP::Throwable::Factory, which will assemble exception classes from roles needed to build an exception for your use case.</p>
<p>For example, you can throw a redirect:</p>

<pre>  use HTTP::Throwable::Factory qw(http_throw);
  http_throw(MovedPermanently =&gt; { location =&gt; '/foo-bar' });
</pre>
<p>...or a generic fully user-specified exception...</p>

<pre>  http_throw({
    status_code =&gt; 512,
    reason      =&gt; 'Server on fire',
    message     =&gt; &quot;Please try again after heavy rain&quot;,
  });
</pre>
<p>For a list of pre-defined, known errors, see &quot;WELL-KNOWN TYPES&quot; below. These types will have the correct status code and reason, and will understand extra status-related arguments like redirect location or authentication realms.</p>
<p>For information on using HTTP::Throwable directly, see &quot;COMPOSING WITH HTTP::THROWABLE&quot;, below.</p> <h3>HTTP::Exception</h3>
<p>This module is similar to HTTP::Exception with a few, well uhm, exceptions. First, we are not implementing the 1xx and 2xx status codes, it is this authors opinion that those not being errors or an exception control flow (redirection) should not be handled with exceptions. And secondly, this module is very PSGI friendly in that it can turn your exception into a PSGI response with just a method call.</p>
<p>All that said HTTP::Exception is a wonderful module and if that better suits your needs, then by all means, use it.</p> <h3>Note about Stack Traces</h3>
<p>It should be noted that even though these are all exception objects, only the 500 Internal Server Error error actually includes the stack trace (albeit optionally). This is because more often then not you will not actually care about the stack trace and therefore do not the extra overhead. If you do find you want a stack trace though, it is as simple as adding the StackTrace::Auto role to your exceptions.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>status_code</h3>
<p>This is the status code integer as specified in the HTTP spec.</p> <h3>reason</h3>
<p>This is the reason phrase as specified in the HTTP spec.</p> <h3>message</h3>
<p>This is an additional message string that can be supplied, which <i>may</i> be used when stringifying or building an HTTP response.</p> <h3>additional_headers</h3>
<p>This is an arrayref of pairs that will be added to the headers of the exception when converted to a HTTP message.</p> <h2>METHODS</h2> <h3>status_line</h3>
<p>This returns a string that would be used as a status line in a response, like &quot;404 Not Found&quot;.</p> <h3>as_string</h3>
<p>This returns a string representation of the exception. This method <b>must</b> be implemented by any class consuming this role.</p> <h3>as_psgi</h3>
<p>This returns a representation of the exception object as PSGI response.</p>
<p>In theory, it accepts a PSGI environment as its only argument, but currently the environment is ignored.</p> <h3>to_app</h3>
<p>This is the standard Plack convention for Plack::Components. It will return a CODE ref which expects the $env parameter and returns the results of &quot;as_psgi&quot;.</p> <h3>&amp;{}</h3>
<p>We overload &quot;&amp;{}&quot; to call &quot;to_app&quot;, again in keeping with the Plack::Component convention.</p> <h2>WELL-KNOWN TYPES</h2>
<p>Below is a list of the well-known types recognized by the factory and shipped with this distribution. The obvious 4xx and 5xx errors are included but we also include the 3xx redirection status codes. This is because, while not really an error, the 3xx status codes do represent an exceptional control flow.</p>
<p>The implementation for each of these is in a role with a name in the form &quot;HTTP::Throwable::Role::Status::STATUS-NAME&quot;. For example, &quot;Gone&quot; is &quot;HTTP::Throwable::Role::Status::Gone&quot;. When throwing the exception with the factory, just pass &quot;Gone&quot;</p> <h3>Redirection 3xx</h3>
<p>This class of status code indicates that further action needs to be taken by the user agent in order to fulfill the request. The action required MAY be carried out by the user agent without interaction with the user if and only if the method used in the second request is GET or HEAD.</p>
<dl> 
<dt>300 HTTP::Throwable::Role::Status::MultipleChoices</dt> 
 
<dt>301 HTTP::Throwable::Role::Status::MovedPermanently</dt> 
 
<dt>302 HTTP::Throwable::Role::Status::Found</dt> 
 
<dt>303 HTTP::Throwable::Role::Status::SeeOther</dt> 
 
<dt>304 HTTP::Throwable::Role::Status::NotModified</dt> 
 
<dt>305 HTTP::Throwable::Role::Status::UseProxy</dt> 
 
<dt>307 HTTP::Throwable::Role::Status::TemporaryRedirect</dt> 

</dl> <h3>Client Error 4xx</h3>
<p>The 4xx class of status code is intended for cases in which the client seems to have erred. Except when responding to a HEAD request, the server SHOULD include an entity containing an explanation of the error situation, and whether it is a temporary or permanent condition. These status codes are applicable to any request method. User agents SHOULD display any included entity to the user.</p>
<dl> 
<dt>400 HTTP::Throwable::Role::Status::BadRequest</dt> 
 
<dt>401 HTTP::Throwable::Role::Status::Unauthorized</dt> 
 
<dt>403 HTTP::Throwable::Role::Status::Forbidden</dt> 
 
<dt>404 HTTP::Throwable::Role::Status::NotFound</dt> 
 
<dt>405 HTTP::Throwable::Role::Status::MethodNotAllowed</dt> 
 
<dt>406 HTTP::Throwable::Role::Status::NotAcceptable</dt> 
 
<dt>407 HTTP::Throwable::Role::Status::ProxyAuthenticationRequired</dt> 
 
<dt>408 HTTP::Throwable::Role::Status::RequestTimeout</dt> 
 
<dt>409 HTTP::Throwable::Role::Status::Conflict</dt> 
 
<dt>410 HTTP::Throwable::Role::Status::Gone</dt> 
 
<dt>411 HTTP::Throwable::Role::Status::LengthRequired</dt> 
 
<dt>412 HTTP::Throwable::Role::Status::PreconditionFailed</dt> 
 
<dt>413 HTTP::Throwable::Role::Status::RequestEntityTooLarge</dt> 
 
<dt>414 HTTP::Throwable::Role::Status::RequestURITooLong</dt> 
 
<dt>415 HTTP::Throwable::Role::Status::UnsupportedMediaType</dt> 
 
<dt>416 HTTP::Throwable::Role::Status::RequestedRangeNotSatisfiable</dt> 
 
<dt>417 HTTP::Throwable::Role::Status::ExpectationFailed</dt> 

</dl> <h3>Server Error 5xx</h3>
<p>Response status codes beginning with the digit &quot;5&quot; indicate cases in which the server is aware that it has erred or is incapable of performing the request. Except when responding to a HEAD request, the server SHOULD include an entity containing an explanation of the error situation, and whether it is a temporary or permanent condition. User agents SHOULD display any included entity to the user. These response codes are applicable to any request method.</p>
<dl> 
<dt>500 HTTP::Throwable::Role::Status::InternalServerError</dt> 
 
<dt>501 HTTP::Throwable::Role::Status::NotImplemented</dt> 
 
<dt>502 HTTP::Throwable::Role::Status::BadGateway</dt> 
 
<dt>503 HTTP::Throwable::Role::Status::ServiceUnavailable</dt> 
 
<dt>504 HTTP::Throwable::Role::Status::GatewayTimeout</dt> 
 
<dt>505 HTTP::Throwable::Role::Status::HTTPVersionNotSupported</dt> 

</dl> <h2>COMPOSING WITH HTTP::THROWABLE</h2>
<p>In general, we expect that you'll use HTTP::Throwable::Factory or a subclass to throw exceptions. You can still use HTTP::Throwable directly, though, if you keep these things in mind:</p>
<p>HTTP::Throwable is mostly concerned about providing basic headers and a PSGI representation. It doesn't worry about the body or a stringification. You <b>must</b> provide the methods &quot;body&quot; and &quot;body_headers&quot; and &quot;as_string&quot;.</p>
<p>The &quot;body&quot; method returns the string (of octets) to be sent as the HTTP entity. That body is passed to the &quot;body_headers&quot; method, which must return an arrayref of headers to add to the response. These will generally include the Content-Type and Content-Length headers.</p>
<p>The &quot;as_string&quot; method should return a printable string, even if the body is going to be empty.</p>
<p>For convenience, these three methods are implemented by the roles HTTP::Throwable::Role::TextBody and HTTP::Throwable::Role::NoBody.</p> <h2>SEE ALSO</h2>
<ul> <li>&lt;http://www.w3.org/Protocols/rfc2616/rfc2616-sec10.html&gt;</li> <li>Plack::Middleware::HTTPExceptions</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan.little@iinteractive.com&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Fresh &lt;andrew@afresh1.com&gt;</li> <li>Brian Cassidy &lt;bricas@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Edward Betts &lt;edward@4angle.com&gt;</li> <li>Fitz Elliott &lt;felliott@fiskur.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
