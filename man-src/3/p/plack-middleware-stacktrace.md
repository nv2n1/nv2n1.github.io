---
title: "Plack::Middleware::StackTrace(3)"
name: "plack-middleware-stacktrace"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-stacktrace/"
description: "Plack::Middleware::StackTrace – Displays stack trace when your app dies"
---

<p>Plack::Middleware::StackTrace – Displays stack trace when your app dies</p> <h2>SYNOPSIS</h2>
<pre><code>  enable "StackTrace";</code></pre><h2>DESCRIPTION</h2>
<p>This middleware uses $SIG{__DIE__} to intercept <i>all</i> exceptions (run-time errors) happening in your application, even those that are caught. For each exception it builds a detailed stack trace.</p>
<p>If the applications aborts by throwing an exception it will be caught and matched against the saved stack traces. If a match is found it will be displayed as a nice stack trace screen, if not then the exception will be reported without a stack trace.</p>
<p>The stack trace is also stored in the environment as a plaintext and HTML under the key &quot;plack.stacktrace.text&quot; and &quot;plack.stacktrace.html&quot; respectively, so that middleware further up the stack can reference it.</p>
<p>This middleware is enabled by default when you run plackup in the default <i>development</i> mode.</p>
<p>You're recommended to use this middleware during the development and use Plack::Middleware::HTTPExceptions in the deployment mode as a replacement, so that all the exceptions thrown from your application still get caught and rendered as a 500 error response, rather than crashing the web server.</p>
<p>Catching errors in streaming response is not supported.</p> <h3>Stack Trace Module</h3>
<p>The Devel::StackTrace::WithLexicals module will be used to capture the stack trace if the installed version is 0.08 or later. Otherwise Devel::StackTrace is used.</p> <h3>Performance</h3>
<p>Gathering the information for a stack trace via Devel::StackTrace is slow, and Devel::StackTrace::WithLexicals is significantly slower still. This is not usually a concern in development and when exceptions are rare. However, your application may include code that's throwing and catching exceptions that you're not aware of. Such code will run <i>significantly</i> slower with this module.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>force</dt> 
<dd> <pre>  enable &quot;StackTrace&quot;, force =&gt; 1;
    </pre> <p>Force display the stack trace when an error occurs within your application and the response code from your application is 500. Defaults to off.</p> <p>The use case of this option is that when your framework catches all the exceptions in the main handler and returns all failures in your code as a normal 500 PSGI error response. In such cases, this middleware would never have a chance to display errors because it can't tell if it's an application error or just random &quot;eval&quot; in your code. This option enforces the middleware to display stack trace even if it's not the direct error thrown by the application.</p> </dd> 
<dt>no_print_errors</dt> 
<dd> <pre>  enable &quot;StackTrace&quot;, no_print_errors =&gt; 1;
    </pre> <p>Skips printing the text stacktrace to console (&quot;psgi.errors&quot;). Defaults to 0, which means the text version of the stack trace error is printed to the errors handle, which usually is a standard error.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno</p>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Devel::StackTrace::AsHTML Plack::Middleware Plack::Middleware::HTTPExceptions</p>
