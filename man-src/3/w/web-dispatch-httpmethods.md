---
title: "Web::Dispatch::HTTPMethods(3)"
name: "web-dispatch-httpmethods"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-dispatch-httpmethods/"
description: "Web::Dispatch::HTTPMethods – Helpers to make RESTFul Dispatchers Easier"
---

<p>Web::Dispatch::HTTPMethods – Helpers to make RESTFul Dispatchers Easier</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp:WithHTTPMethods;
    use Web::Simple;
    use Web::Dispatch::HTTPMethods;
    sub as_text {
      [200, ['Content-Type' =&gt; 'text/plain'],
        [$_[0]-&gt;{REQUEST_METHOD}, $_[0]-&gt;{REQUEST_URI}] ]
    }
    sub dispatch_request {
      sub (/get) {
        GET { as_text(pop) }
      },
      sub (/get-head) {
        GET { as_text(pop) }
        HEAD { [204,[],[]] },
      },
      sub (/get-post-put) {
        GET { as_text(pop) }  ## NOTE: no commas separating http methods
        POST { as_text(pop) }
        PUT { as_text(pop) }
      },
    }</code></pre><h2>DESCRIPTION</h2>
<p>Exports the most commonly used HTTP methods as subroutine helpers into your Web::Simple based application. Use of these methods additionally adds an automatic HTTP code 405 &quot;Method Not Allowed&quot; response if none of the HTTP methods match for a given dispatch and also adds a dispatch rule for &quot;HEAD&quot; if no &quot;HEAD&quot; exists but a &quot;GET&quot; does (in which case the &quot;HEAD&quot; returns the &quot;GET&quot; dispatch with an empty body.)</p>
<p>We also add support at the end of the chain for the OPTIONS method. This defaults to HTTP 200 OK + Allows http headers.</p>
<p>We also try to set correct HTTP headers such as &quot;Allows&quot; as makes sense based on your dispatch chain.</p>
<p>The following dispatch chains are basically the same:</p>

<pre>    sub dispatch_request {
      sub (/get-http-methods) {
        GET { [200, ['Content-Type' =&gt; 'text/plain'], ['Hello World']] }
      },
      sub(/get-classic) {
        sub (GET) { [200, ['Content-Type' =&gt; 'text/plain'], ['Hello World']] },
        sub (HEAD)  { [200, ['Content-Type' =&gt; 'text/plain'], []] },
        sub (OPTIONS)  {
          [200, ['Content-Type' =&gt; 'text/plain', Allows=&gt;'GET,HEAD,OPTIONS'], []];
        },
        sub () {
          [405, ['Content-Type' =&gt; 'text/plain', Allows=&gt;'GET,HEAD,OPTIONS'], 
           ['Method Not Allowed']]
        },
      }
    }
</pre>
<p>The idea here is less boilerplate to distract the reader from the main point of the code and also to encapsulate some best practices.</p>
<p><b>NOTE</b> You currently cannot mix http method style and prototype sub style in the same scope, as in the following example:</p>

<pre>    sub dispatch_request {
      sub (/get-head) {
        GET { ... }
        sub (HEAD) { ... }
      },
    }
</pre>
<p>If you try this our code will notice and issue a &quot;die&quot;. If you have a good use case please bring it to the authors.</p> <h3>EXPORTS</h3>
<p>This automatically exports the following subroutines:</p>

<pre>    GET
    PUT
    POST
    HEAD
    DELETE
    OPTIONS
</pre> <h2>AUTHOR</h2>
<p>See Web::Simple for AUTHOR</p> <h2>CONTRIBUTORS</h2>
<p>See Web::Simple for CONTRIBUTORS</p> <h2>COPYRIGHT</h2>
<p>See Web::Simple for COPYRIGHT</p> <h2>LICENSE</h2>
<p>See Web::Simple for LICENSE</p>
