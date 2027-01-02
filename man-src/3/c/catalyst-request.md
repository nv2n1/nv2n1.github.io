---
title: "Catalyst::Request(3)"
name: "catalyst-request"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-request/"
description: "Catalyst::Request – provides information about the current client request"
---

<p>Catalyst::Request – provides information about the current client request</p> <h2>SYNOPSIS</h2>
<pre><code>    $req = $c-&gt;request;
    $req-&gt;address eq "127.0.0.1";
    $req-&gt;arguments;
    $req-&gt;args;
    $req-&gt;base;
    $req-&gt;body;
    $req-&gt;body_data;
    $req-&gt;body_parameters;
    $req-&gt;content_encoding;
    $req-&gt;content_length;
    $req-&gt;content_type;
    $req-&gt;cookie;
    $req-&gt;cookies;
    $req-&gt;header;
    $req-&gt;headers;
    $req-&gt;hostname;
    $req-&gt;input;
    $req-&gt;query_keywords;
    $req-&gt;match;
    $req-&gt;method;
    $req-&gt;param;
    $req-&gt;parameters;
    $req-&gt;params;
    $req-&gt;path;
    $req-&gt;protocol;
    $req-&gt;query_parameters;
    $req-&gt;read;
    $req-&gt;referer;
    $req-&gt;secure;
    $req-&gt;captures;
    $req-&gt;upload;
    $req-&gt;uploads;
    $req-&gt;uri;
    $req-&gt;user;
    $req-&gt;user_agent;
    $req-&gt;env;</code></pre><p>See also Catalyst, Catalyst::Request::Upload.</p><h2>DESCRIPTION</h2>
<p>This is the Catalyst Request class, which provides an interface to data for the current client request. The request object is prepared by Catalyst::Engine, thus hiding the details of the particular engine implementation.</p> <h2>METHODS</h2> <h3>$req-&gt;address</h3>
<p>Returns the IP address of the client.</p> <h3>$req-&gt;arguments</h3>
<p>Returns a reference to an array containing the arguments.</p>

<pre>    print $c-&gt;request-&gt;arguments-&gt;[0];
</pre>
<p>For example, if your action was</p>

<pre>    package MyApp::Controller::Foo;
    sub moose : Local {
        ...
    }
</pre>
<p>and the URI for the request was &quot;http://.../foo/moose/bah&quot;, the string &quot;bah&quot; would be the first and only argument.</p>
<p>Arguments get automatically URI-unescaped for you.</p> <h3>$req-&gt;args</h3>
<p>Shortcut for &quot;arguments&quot;.</p> <h3>$req-&gt;base</h3>
<p>Contains the URI base. This will always have a trailing slash. Note that the URI scheme (e.g., http vs. https) must be determined through heuristics; depending on your server configuration, it may be incorrect. See $req-&gt;secure for more info.</p>
<p>If your application was queried with the URI &quot;http://localhost:3000/some/path&quot; then &quot;base&quot; is &quot;http://localhost:3000/&quot;.</p> <h3>$req-&gt;body</h3>
<p>Returns the message body of the request, as returned by HTTP::Body: a string, unless Content-Type is &quot;application/x-www-form-urlencoded&quot;, &quot;text/xml&quot;, or &quot;multipart/form-data&quot;, in which case a File::Temp object is returned.</p> <h3>$req-&gt;body_data</h3>
<p>Returns a Perl representation of body data that is not classic HTML form data, such as JSON, XML, etc. By default, Catalyst will parse incoming data of the type 'application/json' for POST, PUT, PATCH or DELETE methods, and return access to that data via this method.</p>
<p>You may define addition data_handlers via a global configuration setting. See &quot;Catalyst\DATA HANDLERS&quot; for more information.</p>
<p>If the body is malformed in some way (such as undefined or not content that matches the content-type) we raise a Catalyst::Exception with the error text as the message.</p>
<p>If the body content type does not match an available data handler, this will also raise an exception.</p> <h3>$req-&gt;body_parameters</h3>
<p>Returns a reference to a hash containing body (POST) parameters. Values can be either a scalar or an arrayref containing scalars.</p>

<pre>    print $c-&gt;request-&gt;body_parameters-&gt;{field};
    print $c-&gt;request-&gt;body_parameters-&gt;{field}-&gt;[0];
</pre>
<p>These are the parameters from the POST part of the request, if any.</p>
<p><b>NOTE</b> If your POST is multipart, but contains non file upload parts (such as an line part with an alternative encoding or content type) we do our best to try and figure out how the value should be presented. If there's a specified character set we will use that to decode rather than the default encoding set by the application. However if there are complex headers and we cannot determine the correct way to extra a meaningful value from the upload, in this case any part like this will be represented as an instance of Catalyst::Request::PartData.</p>
<p>Patches and review of this part of the code welcomed.</p> <h3>$req-&gt;body_params</h3>
<p>Shortcut for body_parameters.</p> <h3>$req-&gt;content_encoding</h3>
<p>Shortcut for $req-&gt;headers-&gt;content_encoding.</p> <h3>$req-&gt;content_length</h3>
<p>Shortcut for $req-&gt;headers-&gt;content_length.</p> <h3>$req-&gt;content_type</h3>
<p>Shortcut for $req-&gt;headers-&gt;content_type.</p> <h3>$req-&gt;cookie</h3>
<p>A convenient method to access $req-&gt;cookies.</p>

<pre>    $cookie  = $c-&gt;request-&gt;cookie('name');
    @cookies = $c-&gt;request-&gt;cookie;
</pre> <h3>$req-&gt;cookies</h3>
<p>Returns a reference to a hash containing the cookies.</p>

<pre>    print $c-&gt;request-&gt;cookies-&gt;{mycookie}-&gt;value;
</pre>
<p>The cookies in the hash are indexed by name, and the values are CGI::Simple::Cookie objects.</p> <h3>$req-&gt;header</h3>
<p>Shortcut for $req-&gt;headers-&gt;header.</p> <h3>$req-&gt;headers</h3>
<p>Returns an HTTP::Headers object containing the headers for the current request.</p>

<pre>    print $c-&gt;request-&gt;headers-&gt;header('X-Catalyst');
</pre> <h3>$req-&gt;hostname</h3>
<p>Returns the hostname of the client. Use &quot;$req-&gt;uri-&gt;host&quot; to get the hostname of the server.</p> <h3>$req-&gt;input</h3>
<p>Alias for $req-&gt;body.</p> <h3>$req-&gt;query_keywords</h3>
<p>Contains the keywords portion of a query string, when no '=' signs are present.</p>

<pre>    http://localhost/path?some+keywords
    $c-&gt;request-&gt;query_keywords will contain 'some keywords'
</pre> <h3>$req-&gt;match</h3>
<p>This contains the matching part of a Regex action. Otherwise it returns the same as 'action', except for default actions, which return an empty string.</p> <h3>$req-&gt;method</h3>
<p>Contains the request method (&quot;GET&quot;, &quot;POST&quot;, &quot;HEAD&quot;, etc).</p> <h3>$req-&gt;param</h3>
<p>Returns GET and POST parameters with a CGI.pm-compatible param method. This is an alternative method for accessing parameters in $c-&gt;req-&gt;parameters.</p>

<pre>    $value  = $c-&gt;request-&gt;param( 'foo' );
    @values = $c-&gt;request-&gt;param( 'foo' );
    @params = $c-&gt;request-&gt;param;
</pre>
<p>Like CGI, and <b>unlike</b> earlier versions of Catalyst, passing multiple arguments to this method, like this:</p>

<pre>    $c-&gt;request-&gt;param( 'foo', 'bar', 'gorch', 'quxx' );
</pre>
<p>will set the parameter &quot;foo&quot; to the multiple values &quot;bar&quot;, &quot;gorch&quot; and &quot;quxx&quot;. Previously this would have added &quot;bar&quot; as another value to &quot;foo&quot; (creating it if it didn't exist before), and &quot;quxx&quot; as another value for &quot;gorch&quot;.</p>
<p><b>NOTE</b> this is considered a legacy interface and care should be taken when using it. &quot;scalar $c-&gt;req-&gt;param( 'foo' )&quot; will return only the first &quot;foo&quot; param even if multiple are present; &quot;$c-&gt;req-&gt;param( 'foo' )&quot; will return a list of as many are present, which can have unexpected consequences when writing code of the form:</p>

<pre>    $foo-&gt;bar(
        a =&gt; 'b',
        baz =&gt; $c-&gt;req-&gt;param( 'baz' ),
    );
</pre>
<p>If multiple &quot;baz&quot; parameters are provided this code might corrupt data or cause a hash initialization error. For a more straightforward interface see &quot;$c-&gt;req-&gt;parameters&quot;.</p>
<p><b>NOTE</b> Interfaces like this, which are based on CGI and the &quot;param&quot; method are known to cause demonstrated exploits. It is highly recommended that you avoid using this method, and migrate existing code away from it. Here's a whitepaper of the exploit:</p>
<p>&lt;http://blog.gerv.net/2014/10/new-class-of-vulnerability-in-perl-web-applications/&gt;</p>
<p><b>NOTE</b> Further discussion on IRC indicate that the Catalyst core team from 'back then' were well aware of this hack and this is the main reason we added the new approach to getting parameters in the first place.</p>
<p>Basically this is an exploit that takes advantage of how \param will do one thing in scalar context and another thing in list context. This is combined with how Perl chooses to deal with duplicate keys in a hash definition by overwriting the value of existing keys with a new value if the same key shows up again. Generally you will be vulnerable to this exploit if you are using this method in a direct assignment in a hash, such as with a DBIx::Class create statement. For example, if you have parameters like:</p>

<pre>    user?user=123&amp;foo=a&amp;foo=user&amp;foo=456
</pre>
<p>You could end up with extra parameters injected into your method calls:</p>

<pre>    $c-&gt;model('User')-&gt;create({
      user =&gt; $c-&gt;req-&gt;param('user'),
      foo =&gt; $c-&gt;req-&gt;param('foo'),
    });
</pre>
<p>Which would look like:</p>

<pre>    $c-&gt;model('User')-&gt;create({
      user =&gt; 123,
      foo =&gt; qw(a user 456),
    });
</pre>
<p>(or to be absolutely clear if you are not seeing it):</p>

<pre>    $c-&gt;model('User')-&gt;create({
      user =&gt; 456,
      foo =&gt; 'a',
    });
</pre>
<p>Possible remediations include scrubbing your parameters with a form validator like HTML::FormHandler or being careful to force scalar context using the scalar keyword:</p>

<pre>    $c-&gt;model('User')-&gt;create({
      user =&gt; scalar($c-&gt;req-&gt;param('user')),
      foo =&gt; scalar($c-&gt;req-&gt;param('foo')),
    });
</pre>
<p>Upcoming versions of Catalyst will disable this interface by default and require you to positively enable it should you require it for backwards compatibility reasons.</p> <h3>$req-&gt;parameters</h3>
<p>Returns a reference to a hash containing GET and POST parameters. Values can be either a scalar or an arrayref containing scalars.</p>

<pre>    print $c-&gt;request-&gt;parameters-&gt;{field};
    print $c-&gt;request-&gt;parameters-&gt;{field}-&gt;[0];
</pre>
<p>This is the combination of &quot;query_parameters&quot; and &quot;body_parameters&quot;.</p> <h3>$req-&gt;params</h3>
<p>Shortcut for $req-&gt;parameters.</p> <h3>$req-&gt;path</h3>
<p>Returns the path, i.e. the part of the URI after $req-&gt;base, for the current request.</p>

<pre>    http://localhost/path/foo
    $c-&gt;request-&gt;path will contain 'path/foo'
</pre> <h3>$req-&gt;path_info</h3>
<p>Alias for path, added for compatibility with CGI.</p> <h3>$req-&gt;protocol</h3>
<p>Returns the protocol (HTTP/1.0 or HTTP/1.1) used for the current request.</p> <h3>$req-&gt;query_parameters</h3> <h3>$req-&gt;query_params</h3>
<p>Returns a reference to a hash containing query string (GET) parameters. Values can be either a scalar or an arrayref containing scalars.</p>

<pre>    print $c-&gt;request-&gt;query_parameters-&gt;{field};
    print $c-&gt;request-&gt;query_parameters-&gt;{field}-&gt;[0];
</pre> <h3>$req-&gt;read( [$maxlength] )</h3>
<p>Reads a chunk of data from the request body. This method is intended to be used in a while loop, reading $maxlength bytes on every call. $maxlength defaults to the size of the request if not specified.</p> <h3>$req-&gt;read_chunk(\$buff, $max)</h3>
<p>Reads a chunk.</p>
<p>You have to set MyApp-&gt;config(parse_on_demand =&gt; 1) to use this directly.</p> <h3>$req-&gt;referer</h3>
<p>Shortcut for $req-&gt;headers-&gt;referer. Returns the referring page.</p> <h3>$req-&gt;secure</h3>
<p>Returns true or false, indicating whether the connection is secure (https). The reliability of $req-&gt;secure may depend on your server configuration; Catalyst relies on PSGI to determine whether or not a request is secure (Catalyst looks at psgi.url_scheme), and different PSGI servers may make this determination in different ways (as by directly passing along information from the server, interpreting any of several HTTP headers, or using heuristics of their own).</p> <h3>$req-&gt;captures</h3>
<p>Returns a reference to an array containing captured args from chained actions or regex captures.</p>

<pre>    my @captures = @{ $c-&gt;request-&gt;captures };
</pre> <h3>$req-&gt;upload</h3>
<p>A convenient method to access $req-&gt;uploads.</p>

<pre>    $upload  = $c-&gt;request-&gt;upload('field');
    @uploads = $c-&gt;request-&gt;upload('field');
    @fields  = $c-&gt;request-&gt;upload;
    for my $upload ( $c-&gt;request-&gt;upload('field') ) {
        print $upload-&gt;filename;
    }
</pre> <h3>$req-&gt;uploads</h3>
<p>Returns a reference to a hash containing uploads. Values can be either a Catalyst::Request::Upload object, or an arrayref of Catalyst::Request::Upload objects.</p>

<pre>    my $upload = $c-&gt;request-&gt;uploads-&gt;{field};
    my $upload = $c-&gt;request-&gt;uploads-&gt;{field}-&gt;[0];
</pre> <h3>$req-&gt;uri</h3>
<p>Returns a URI object for the current request. Stringifies to the URI text.</p> <h3>$req-&gt;mangle_params( { key =&gt; 'value' }, $appendmode);</h3>
<p>Returns a hashref of parameters stemming from the current request's params, plus the ones supplied. Keys for which no current param exists will be added, keys with undefined values will be removed and keys with existing params will be replaced. Note that you can supply a true value as the final argument to change behavior with regards to existing parameters, appending values rather than replacing them.</p>
<p>A quick example:</p>

<pre>  # URI query params foo=1
  my $hashref = $req-&gt;mangle_params({ foo =&gt; 2 });
  # Result is query params of foo=2
</pre>
<p>versus append mode:</p>

<pre>  # URI query params foo=1
  my $hashref = $req-&gt;mangle_params({ foo =&gt; 2 }, 1);
  # Result is query params of foo=1&amp;foo=2
</pre>
<p>This is the code behind &quot;uri_with&quot;.</p> <h3>$req-&gt;uri_with( { key =&gt; 'value' } );</h3>
<p>Returns a rewritten URI object for the current request. Key/value pairs passed in will override existing parameters. You can remove an existing parameter by passing in an undef value. Unmodified pairs will be preserved.</p>
<p>You may also pass an optional second parameter that puts &quot;uri_with&quot; into append mode:</p>

<pre>  $req-&gt;uri_with( { key =&gt; 'value' }, { mode =&gt; 'append' } );
</pre>
<p>See &quot;mangle_params&quot; for an explanation of this behavior.</p> <h3>$req-&gt;remote_user</h3>
<p>Returns the value of the &quot;REMOTE_USER&quot; environment variable.</p> <h3>$req-&gt;user_agent</h3>
<p>Shortcut to $req-&gt;headers-&gt;user_agent. Returns the user agent (browser) version string.</p> <h3>$req-&gt;io_fh</h3>
<p>Returns a psgix.io bidirectional socket, if your server supports one. Used for when you want to jailbreak out of PSGI and handle bidirectional client server communication manually, such as when you are using cometd or websockets.</p> <h2>SETUP METHODS</h2>
<p>You should never need to call these yourself in application code, however they are useful if extending Catalyst by applying a request role.</p> <h3>$self-&gt;<b>prepare_headers()</b></h3>
<p>Sets up the &quot;$res-&gt;headers&quot; accessor.</p> <h3>$self-&gt;<b>prepare_body()</b></h3>
<p>Sets up the body using HTTP::Body</p> <h3>$self-&gt;<b>prepare_body_chunk()</b></h3>
<p>Add a chunk to the request body.</p> <h3>$self-&gt;<b>prepare_body_parameters()</b></h3>
<p>Sets up parameters from body.</p> <h3>$self-&gt;<b>prepare_cookies()</b></h3>
<p>Parse cookies from header. Sets up a CGI::Simple::Cookie object.</p> <h3>$self-&gt;<b>prepare_connection()</b></h3>
<p>Sets up various fields in the request like the local and remote addresses, request method, hostname requested etc.</p> <h3>$self-&gt;<b>prepare_parameters()</b></h3>
<p>Ensures that the body has been parsed, then builds the parameters, which are combined from those in the request and those in the body.</p>
<p>If parameters have already been set will clear the parameters and build them again.</p> <h3>$self-&gt;env</h3>
<p>Access to the raw PSGI env.</p> <h3>meta</h3>
<p>Provided by Moose</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
