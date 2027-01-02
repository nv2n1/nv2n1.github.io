---
title: "UR::Service::UrlRouter(3)"
name: "ur-service-urlrouter"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-service-urlrouter/"
description: "UR::Service::UrlRouter – PSGI-aware router for incoming requests"
---

<p>UR::Service::UrlRouter – PSGI-aware router for incoming requests</p> <h2>SYNOPSIS</h2>
<pre><code>  my $r = UR::Service::UrlRouter-&gt;create();
  $r-&gt;GET('/index.html', \&amp;handle_index);
  $r-&gt;POST(qr(update/(.*?).html, \&amp;handle_update);
  my $s = UR::Service::WebServer-&gt;create();
  $s-&gt;run( $r );</code></pre><h2>DESCRIPTION</h2>
<p>This class acts as a middleman, routing requests from a PSGI server to the appropriate function to handle the requests.</p> <h3>Properties</h3>
<dl> 
<dt>verbose</dt> 
<dd>If verbose is true, the object will print details about the handled requests to STDOUT.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>$r-&gt;GET($URLish, $handler)</dt> 
 
<dt>$r-&gt;POST($URLish, $handler)</dt> 
 
<dt>$r-&gt;PUT($URLish, $handler)</dt> 
 
<dt>$r-&gt;DELETE($URLisn, $handler)</dt> 
<dd>These four methods register a handler for the given request method + URL pair. The first argument specifies the URL to match against, It can be specified in one of the following ways</dd>
</dl> <dl> 
<dt>$string</dt> 
<dd>A simple string matches the incoming request if the request's path is eq to the $string</dd> 
<dt>qr(some regex (with) captures)</dt> 
<dd>A regex matches the incoming request if the path matches the regex. If the regex contains captures, these are passed as additional arguments to the $handler.</dd> 
<dt>$coderef</dt> 
<dd>A coderef matches the incoming request if $coderef returns true. $coderef is given one acgument: the PSGI env hashref. <p>$handler is a CODE ref. When called, the first argument is the standard PSGI env hashref.</p> </dd>
</dl> 
<dl> 
<dt>$r-&gt;__call__</dt> 
<dd>__call__ is not intended to be called directly. <p>This class overloads the function dereference (call) operator so that the object may be used as a callable object (ie. $obj-&gt;(arg, arg)). As overload expects, __call__ returns a code ref that handles the PSGI request by finding an appropriate match with the incoming request and a previously registered handler. If no matching handler is found, it returns a 404 error code.</p> <p>If multiple handlers match the incoming request, then only the earliest registered handler will be called.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Service::WebServer, HTTP::Server::PSGI, Plack</p>
