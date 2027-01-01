---
title: "Plack::Request(3)"
name: "plack-request"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-request/"
description: "Plack::Request – Portable HTTP request object from PSGI env hash"
---

<p>Plack::Request – Portable HTTP request object from PSGI env hash</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Request;
  my $app_or_middleware = sub {
      my $env = shift; # PSGI env
      my $req = Plack::Request-&gt;new($env);
      my $path_info = $req-&gt;path_info;
      my $query     = $req-&gt;parameters-&gt;{query};
      my $res = $req-&gt;new_response(200); # new Plack::Response
      $res-&gt;finalize;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Request provides a consistent API for request objects across web server environments.</p> <h2>CAVEAT</h2>
<p>Note that this module is intended to be used by Plack middleware developers and web application framework developers rather than application developers (end users).</p>
<p>Writing your web application directly using Plack::Request is certainly possible but not recommended: it's like doing so with mod_perl's Apache::Request: yet too low level.</p>
<p>If you're writing a web application, not a framework, then you're encouraged to use one of the web application frameworks that support PSGI (&lt;http://plackperl.org/#frameworks&gt;), or see modules like HTTP::Engine to provide higher level Request and Response API on top of PSGI.</p>
<p>If you're looking for an easy-to-use API to convert existing CGI applications to run on PSGI, consider using CGI::PSGI or CGI::Emulate::PSGI as well. CGI::Emulate::PSGI documentation has a good summary of using them to convert existing CGI scripts to adapt to PSGI.</p> <h2>METHODS</h2>
<p>Some of the methods defined in the earlier versions are deprecated in version 0.99. Take a look at &quot;INCOMPATIBILITIES&quot;.</p>
<p>Unless otherwise noted, all methods and attributes are <b>read-only</b>, and passing values to the method like an accessor doesn't work like you expect it to.</p> <h3>new</h3>
<pre>    Plack::Request-&gt;new( $env );
</pre>
<p>Creates a new request object.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>env</dt> 
<dd>Returns the shared PSGI environment hash reference. This is a reference, so writing to this environment passes through during the whole PSGI request/response cycle.</dd> 
<dt>address</dt> 
<dd>Returns the IP address of the client (&quot;REMOTE_ADDR&quot;).</dd> 
<dt>remote_host</dt> 
<dd>Returns the remote host (&quot;REMOTE_HOST&quot;) of the client. It may be empty, in which case you have to get the IP address using &quot;address&quot; method and resolve on your own.</dd> 
<dt>method</dt> 
<dd>Contains the request method (&quot;GET&quot;, &quot;POST&quot;, &quot;HEAD&quot;, etc).</dd> 
<dt>protocol</dt> 
<dd>Returns the protocol (HTTP/1.0 or HTTP/1.1) used for the current request.</dd> 
<dt>request_uri</dt> 
<dd>Returns the raw, undecoded request URI path. You probably do <b>NOT</b> want to use this to dispatch requests.</dd> 
<dt>path_info</dt> 
<dd>Returns <b>PATH_INFO</b> in the environment. Use this to get the local path for the requests.</dd> 
<dt>path</dt> 
<dd>Similar to &quot;path_info&quot; but returns &quot;/&quot; in case it is empty. In other words, it returns the virtual path of the request URI after &quot;$req-&gt;base&quot;. See &quot;DISPATCHING&quot; for details.</dd> 
<dt>query_string</dt> 
<dd>Returns <b>QUERY_STRING</b> in the environment. This is the undecoded query string in the request URI.</dd> 
<dt>script_name</dt> 
<dd>Returns <b>SCRIPT_NAME</b> in the environment. This is the absolute path where your application is hosted.</dd> 
<dt>scheme</dt> 
<dd>Returns the scheme (&quot;http&quot; or &quot;https&quot;) of the request.</dd> 
<dt>secure</dt> 
<dd>Returns true or false, indicating whether the connection is secure (https).</dd> 
<dt>body, input</dt> 
<dd>Returns &quot;psgi.input&quot; handle.</dd> 
<dt>session</dt> 
<dd>Returns (optional) &quot;psgix.session&quot; hash. When it exists, you can retrieve and store per-session data from and to this hash.</dd> 
<dt>session_options</dt> 
<dd>Returns (optional) &quot;psgix.session.options&quot; hash.</dd> 
<dt>logger</dt> 
<dd>Returns (optional) &quot;psgix.logger&quot; code reference. When it exists, your application is supposed to send the log message to this logger, using:  <pre>  $req-&gt;logger-&gt;({ level =&gt; 'debug', message =&gt; &quot;This is a debug message&quot; });
    </pre> </dd> 
<dt>cookies</dt> 
<dd>Returns a reference to a hash containing the cookies. Values are strings that are sent by clients and are URI decoded. <p>If there are multiple cookies with the same name in the request, this method will ignore the duplicates and return only the first value. If that causes issues for you, you may have to use modules like CGI::Simple::Cookie to parse &quot;$request-&gt;header('Cookie')&quot; by yourself.</p> </dd> 
<dt>query_parameters</dt> 
<dd>Returns a reference to a hash containing query string (GET) parameters. This hash reference is Hash::MultiValue object.</dd> 
<dt>body_parameters</dt> 
<dd>Returns a reference to a hash containing posted parameters in the request body (POST). As with &quot;query_parameters&quot;, the hash reference is a Hash::MultiValue object.</dd> 
<dt>parameters</dt> 
<dd>Returns a Hash::MultiValue hash reference containing (merged) GET and POST parameters.</dd> 
<dt>content, raw_body</dt> 
<dd>Returns the request content in an undecoded byte string for POST requests.</dd> 
<dt>uri</dt> 
<dd>Returns an URI object for the current request. The URI is constructed using various environment values such as &quot;SCRIPT_NAME&quot;, &quot;PATH_INFO&quot;, &quot;QUERY_STRING&quot;, &quot;HTTP_HOST&quot;, &quot;SERVER_NAME&quot; and &quot;SERVER_PORT&quot;. <p>Every time this method is called it returns a new, cloned URI object.</p> </dd> 
<dt>base</dt> 
<dd>Returns an URI object for the base path of current request. This is like &quot;uri&quot; but only contains up to &quot;SCRIPT_NAME&quot; where your application is hosted at. <p>Every time this method is called it returns a new, cloned URI object.</p> </dd> 
<dt>user</dt> 
<dd>Returns &quot;REMOTE_USER&quot; if it's set.</dd> 
<dt>headers</dt> 
<dd>Returns an HTTP::Headers::Fast object containing the headers for the current request.</dd> 
<dt>uploads</dt> 
<dd>Returns a reference to a hash containing uploads. The hash reference is a Hash::MultiValue object and values are Plack::Request::Upload objects.</dd> 
<dt>content_encoding</dt> 
<dd>Shortcut to $req-&gt;headers-&gt;content_encoding.</dd> 
<dt>content_length</dt> 
<dd>Returns the raw value of the Content-Length header. <p>Before version 0.9925, this method was a shortcut for &quot;$req-&gt;headers-&gt;content_length&quot;.</p> </dd> 
<dt>content_type</dt> 
<dd>Returns the raw value of the Content-Type header. <p>If you want just the MIME type, without any attributes like charset, use &quot;$req-&gt;headers-&gt;content_type&quot;. See also &quot;content_type&quot; in HTTP::Headers.</p> <p>Before version 0.9925, this method was a shortcut for &quot;$req-&gt;headers-&gt;content_type&quot;.</p> </dd> 
<dt>header</dt> 
<dd>Shortcut to $req-&gt;headers-&gt;header.</dd> 
<dt>referer</dt> 
<dd>Shortcut to $req-&gt;headers-&gt;referer.</dd> 
<dt>user_agent</dt> 
<dd>Shortcut to $req-&gt;headers-&gt;user_agent.</dd> 
<dt>param</dt> 
<dd>Returns GET and POST parameters with a CGI.pm-compatible param method. This is an alternative method for accessing parameters in $req-&gt;parameters just in case you want the compatibility with CGI.pm objects. <p>You are <b>not recommended</b> to use this method since it is easy to misuse in a list context such as inside a hash constructor or method arguments. Use &quot;parameters&quot; and Hash::MultiValue instead.</p> <p>Unlike CGI.pm, it does <i>not</i> allow setting or modifying query parameters.</p>  <pre>    $value  = $req-&gt;param( 'foo' );
    @values = $req-&gt;param( 'foo' );
    @params = $req-&gt;param;
    </pre> </dd> 
<dt>upload</dt> 
<dd>A convenient method to access $req-&gt;uploads.  <pre>    $upload  = $req-&gt;upload('field');
    @uploads = $req-&gt;upload('field');
    @fields  = $req-&gt;upload;
    for my $upload ( $req-&gt;upload('field') ) {
        print $upload-&gt;filename;
    }
    </pre> </dd> 
<dt>new_response</dt> 
<dd> <pre>  my $res = $req-&gt;new_response;
    </pre> <p>Creates a new Plack::Response object. Handy to remove dependency on Plack::Response in your code for easy subclassing and duck typing in web application frameworks, as well as overriding Response generation in middlewares.</p> </dd>
</dl> <h3>Hash::MultiValue parameters</h3>
<p>Parameters that can take one or multiple values (i.e. &quot;parameters&quot;, &quot;query_parameters&quot;, &quot;body_parameters&quot; and &quot;uploads&quot;) store the hash reference as a Hash::MultiValue object. This means you can use the hash reference as a plain hash where values are <b>always</b> scalars (<b>NOT</b> array references), so you don't need to code ugly and unsafe &quot;ref ... eq 'ARRAY'&quot; anymore.</p>
<p>And if you explicitly want to get multiple values of the same key, you can call the &quot;get_all&quot; method on it, such as:</p>

<pre>  my @foo = $req-&gt;query_parameters-&gt;get_all('foo');
</pre>
<p>You can also call &quot;get_one&quot; to always get one parameter independent of the context (unlike &quot;param&quot;), and even call &quot;mixed&quot; (with Hash::MultiValue 0.05 or later) to get the <i>traditional</i> hash reference,</p>

<pre>  my $params = $req-&gt;parameters-&gt;mixed;
</pre>
<p>where values are either a scalar or an array reference depending on input, so it might be useful if you already have the code to deal with that ugliness.</p> <h3>PARSING POST BODY and MULTIPLE OBJECTS</h3>
<p>The methods to parse request body (&quot;content&quot;, &quot;body_parameters&quot; and &quot;uploads&quot;) are carefully coded to save the parsed body in the environment hash as well as in the temporary buffer, so you can call them multiple times and create Plack::Request objects multiple times in a request and they should work safely, and won't parse request body more than twice for the efficiency.</p> <h2>DISPATCHING</h2>
<p>If your application or framework wants to dispatch (or route) actions based on request paths, be sure to use &quot;$req-&gt;path_info&quot; not &quot;$req-&gt;uri-&gt;path&quot;.</p>
<p>This is because &quot;path_info&quot; gives you the virtual path of the request, regardless of how your application is mounted. If your application is hosted with mod_perl or CGI scripts, or even multiplexed with tools like Plack::App::URLMap, request's &quot;path_info&quot; always gives you the action path.</p>
<p>Note that &quot;path_info&quot; might give you an empty string, in which case you should assume that the path is &quot;/&quot;.</p>
<p>You will also want to use &quot;$req-&gt;base&quot; as a base prefix when building URLs in your templates or in redirections. It's a good idea for you to subclass Plack::Request and define methods such as:</p>

<pre>  sub uri_for {
      my($self, $path, $args) = @_;
      my $uri = $self-&gt;base;
      $uri-&gt;path($uri-&gt;path . $path);
      $uri-&gt;query_form(@$args) if $args;
      $uri;
  }
</pre>
<p>So you can say:</p>

<pre>  my $link = $req-&gt;uri_for('/logout', [ signoff =&gt; 1 ]);
</pre>
<p>and if &quot;$req-&gt;base&quot; is &quot;/app&quot; you'll get the full URI for &quot;/app/logout?signoff=1&quot;.</p> <h2>INCOMPATIBILITIES</h2>
<p>In version 0.99, many utility methods are removed or deprecated, and most methods are made read-only. These methods were deleted in version 1.0001.</p>
<p>All parameter-related methods such as &quot;parameters&quot;, &quot;body_parameters&quot;, &quot;query_parameters&quot; and &quot;uploads&quot; now contains Hash::MultiValue objects, rather than <i>scalar or an array</i> <i>reference depending on the user input</i> which is insecure. See Hash::MultiValue for more about this change.</p>
<p>&quot;$req-&gt;path&quot; method had a bug, where the code and the document was mismatching. The document was suggesting it returns the sub request path after &quot;$req-&gt;base&quot; but the code was always returning the absolute URI path. The code is now updated to be an alias of &quot;$req-&gt;path_info&quot; but returns &quot;/&quot; in case it's empty. If you need the older behavior, just call &quot;$req-&gt;uri-&gt;path&quot; instead.</p>
<p>Cookie handling is simplified, and doesn't use CGI::Simple::Cookie anymore, which means you <b>CAN NOT</b> set array reference or hash reference as a cookie value and expect it be serialized. You're always required to set string value, and encoding or decoding them is totally up to your application or framework. Also, &quot;cookies&quot; hash reference now returns <i>strings</i> for the cookies rather than CGI::Simple::Cookie objects, which means you no longer have to write a wacky code such as:</p>

<pre>  $v = $req-&gt;cookies-&gt;{foo} ? $req-&gt;cookies-&gt;{foo}-&gt;value : undef;
</pre>
<p>and instead, simply do:</p>

<pre>  $v = $req-&gt;cookies-&gt;{foo};
</pre> <h2>AUTHORS</h2>
<p>Tatsuhiko Miyagawa</p>
<p>Kazuhiro Osawa</p>
<p>Tokuhiro Matsuno</p> <h2>SEE ALSO</h2>
<p>Plack::Response HTTP::Request, Catalyst::Request</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
