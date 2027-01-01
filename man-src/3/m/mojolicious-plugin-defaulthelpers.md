---
title: "Mojolicious::Plugin::DefaultHelpers(3)"
name: "mojolicious-plugin-defaulthelpers"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-defaulthelpers/"
description: "Mojolicious::Plugin::DefaultHelpers – Default helpers plugin"
---

<p>Mojolicious::Plugin::DefaultHelpers – Default helpers plugin</p> <h2>SYNOPSIS</h2>
<pre><code>  # Mojolicious
  $app-&gt;plugin('DefaultHelpers');
  # Mojolicious::Lite
  plugin 'DefaultHelpers';</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::DefaultHelpers is a collection of helpers for Mojolicious.</p>
<p>This is a core plugin, that means it is always enabled and its code a good example for learning to build new plugins, you're welcome to fork it.</p>
<p>See &quot;PLUGINS&quot; in Mojolicious::Plugins for a list of plugins that are available by default.</p> <h2>HELPERS</h2>
<p>Mojolicious::Plugin::DefaultHelpers implements the following helpers.</p> <h3>accepts</h3>
<pre>  my $formats = $c-&gt;accepts;
  my $format  = $c-&gt;accepts('html', 'json', 'txt');
</pre>
<p>Select best possible representation for resource from &quot;format&quot; &quot;GET&quot;/&quot;POST&quot; parameter, &quot;format&quot; stash value or &quot;Accept&quot; request header with &quot;accepts&quot; in Mojolicious::Renderer, defaults to returning the first extension if no preference could be detected.</p>

<pre>  # Check if JSON is acceptable
  $c-&gt;render(json =&gt; {hello =&gt; 'world'}) if $c-&gt;accepts('json');
  # Check if JSON was specifically requested
  $c-&gt;render(json =&gt; {hello =&gt; 'world'}) if $c-&gt;accepts('', 'json');
  # Unsupported representation
  $c-&gt;render(data =&gt; '', status =&gt; 204)
    unless my $format = $c-&gt;accepts('html', 'json');
  # Detected representations to select from
  my @formats = @{$c-&gt;accepts};
</pre> <h3>app</h3>
<pre>  %= app-&gt;secrets-&gt;[0]
</pre>
<p>Alias for &quot;app&quot; in Mojolicious::Controller.</p> <h3>b</h3>
<pre>  %= b('Joel is a slug')-&gt;slugify
</pre>
<p>Turn string into a Mojo::ByteStream object.</p> <h3>c</h3>
<pre>  %= c('a', 'b', 'c')-&gt;shuffle-&gt;join
</pre>
<p>Turn list into a Mojo::Collection object.</p> <h3>config</h3>
<pre>  %= config 'something'
</pre>
<p>Alias for &quot;config&quot; in Mojolicious.</p> <h3>content</h3>
<pre>  %= content foo =&gt; begin
    test
  % end
  %= content bar =&gt; 'Hello World!'
  %= content 'foo'
  %= content 'bar'
  %= content
</pre>
<p>Store partial rendered content in a named buffer and retrieve it later, defaults to retrieving the named buffer &quot;content&quot;, which is used by the renderer for the &quot;layout&quot; and &quot;extends&quot; features. New content will be ignored if the named buffer is already in use.</p> <h3>content_for</h3>
<pre>  % content_for foo =&gt; begin
    test
  % end
  %= content_for 'foo'
</pre>
<p>Same as &quot;content&quot;, but appends content to named buffers if they are already in use.</p>

<pre>  % content_for message =&gt; begin
    Hello
  % end
  % content_for message =&gt; begin
    world!
  % end
  %= content 'message'
</pre> <h3>content_with</h3>
<pre>  % content_with foo =&gt; begin
    test
  % end
  %= content_with 'foo'
</pre>
<p>Same as &quot;content&quot;, but replaces content of named buffers if they are already in use.</p>

<pre>  % content message =&gt; begin
    world!
  % end
  % content_with message =&gt; begin
    Hello &lt;%= content 'message' %&gt;
  % end
  %= content 'message'
</pre> <h3>csrf_token</h3>
<pre>  %= csrf_token
</pre>
<p>Get CSRF token from &quot;session&quot;, and generate one if none exists. The token is masked with a fresh random value on every call to protect against BREACH attacks.</p> <h3>current_route</h3>
<pre>  % if (current_route 'login') {
    Welcome to Mojolicious!
  % }
  %= current_route
</pre>
<p>Check or get name of current route.</p> <h3>dumper</h3>
<pre>  %= dumper {some =&gt; 'data'}
</pre>
<p>Dump a Perl data structure with &quot;dumper&quot; in Mojo::Util, very useful for debugging.</p> <h3>exception_format</h3>
<pre>  my $format = $c-&gt;exception_format;
  $c         = $c-&gt;exception_format('txt');
</pre>
<p>Format for HTTP exceptions (&quot;html&quot;, &quot;json&quot;, or &quot;txt&quot;), defaults to the value of &quot;exception_format&quot; in Mojolicious.</p> <h3>extends</h3>
<pre>  % extends 'blue';
  % extends 'blue', title =&gt; 'Blue!';
</pre>
<p>Set &quot;extends&quot; stash value, all additional key/value pairs get merged into the &quot;stash&quot;.</p> <h3>flash</h3>
<pre>  my $foo = $c-&gt;flash('foo');
  $c      = $c-&gt;flash({foo =&gt; 'bar'});
  $c      = $c-&gt;flash(foo =&gt; 'bar');
  %= flash 'foo'
</pre>
<p>Data storage persistent only for the next request, stored in the &quot;session&quot;.</p>

<pre>  # Show message after redirect
  $c-&gt;flash(message =&gt; 'User created successfully!');
  $c-&gt;redirect_to('show_user', id =&gt; 23);
</pre> <h3>inactivity_timeout</h3>
<pre>  $c = $c-&gt;inactivity_timeout(3600);
</pre>
<p>Use &quot;stream&quot; in Mojo::IOLoop to find the current connection and increase timeout if possible.</p>

<pre>  # Longer version
  Mojo::IOLoop-&gt;stream($c-&gt;tx-&gt;connection)-&gt;timeout(3600);
</pre> <h3>include</h3>
<pre>  %= include 'menubar'
  %= include 'menubar', format =&gt; 'txt'
</pre>
<p>Alias for &quot;render_to_string&quot; in Mojolicious::Controller.</p> <h3>is_fresh</h3>
<pre>  my $bool = $c-&gt;is_fresh;
  my $bool = $c-&gt;is_fresh(etag =&gt; 'abc');
  my $bool = $c-&gt;is_fresh(etag =&gt; 'W/&quot;def&quot;');
  my $bool = $c-&gt;is_fresh(last_modified =&gt; $epoch);
</pre>
<p>Check freshness of request by comparing the &quot;If-None-Match&quot; and &quot;If-Modified-Since&quot; request headers to the &quot;ETag&quot; and &quot;Last-Modified&quot; response headers with &quot;is_fresh&quot; in Mojolicious::Static.</p>

<pre>  # Add ETag/Last-Modified headers and check freshness before rendering
  $c-&gt;is_fresh(etag =&gt; 'abc', last_modified =&gt; 1424985708)
    ? $c-&gt;rendered(304)
    : $c-&gt;render(text =&gt; 'I ♥ Mojolicious!');
</pre> <h3>layout</h3>
<pre>  % layout 'green';
  % layout 'green', title =&gt; 'Green!';
</pre>
<p>Set &quot;layout&quot; stash value, all additional key/value pairs get merged into the &quot;stash&quot;.</p> <h3>log</h3>
<pre>  my $log = $c-&gt;log;
</pre>
<p>Alternative to &quot;log&quot; in Mojolicious that includes &quot;request_id&quot; in Mojo::Message::Request with every log message.</p>

<pre>  # Log message with context
  $c-&gt;log-&gt;debug('This is a log message with request id');
  # Pass logger with context to model
  my $log = $c-&gt;log;
  $c-&gt;some_model-&gt;create({foo =&gt; $foo}, $log);
</pre> <h3>param</h3>
<pre>  %= param 'foo'
</pre>
<p>Alias for &quot;param&quot; in Mojolicious::Controller.</p> <h3>proxy-&gt;get_p</h3>
<pre>  my $promise = $c-&gt;proxy-&gt;get_p('http://example.com' =&gt; {Accept =&gt; '*/*'});
</pre>
<p>Perform non-blocking &quot;GET&quot; request and forward response as efficiently as possible, takes the same arguments as &quot;get&quot; in Mojo::UserAgent and returns a Mojo::Promise object.</p>

<pre>  # Forward with exception handling
  $c-&gt;proxy-&gt;get_p('http://mojolicious.org')-&gt;catch(sub ($err) {
    $c-&gt;log-&gt;debug(&quot;Proxy error: $err&quot;);
    $c-&gt;render(text =&gt; 'Something went wrong!', status =&gt; 400);
  });
</pre> <h3>proxy-&gt;post_p</h3>
<pre>  my $promise = $c-&gt;proxy-&gt;post_p('http://example.com' =&gt; {Accept =&gt; '*/*'});
</pre>
<p>Perform non-blocking &quot;POST&quot; request and forward response as efficiently as possible, takes the same arguments as &quot;post&quot; in Mojo::UserAgent and returns a Mojo::Promise object.</p>

<pre>  # Forward with exception handling
  $c-&gt;proxy-&gt;post_p('example.com' =&gt; form =&gt; {test =&gt; 'pass'})-&gt;catch(sub ($err) {
    $c-&gt;log-&gt;debug(&quot;Proxy error: $err&quot;);
    $c-&gt;render(text =&gt; 'Something went wrong!', status =&gt; 400);
  });
</pre> <h3>proxy-&gt;start_p</h3>
<pre>  my $promise = $c-&gt;proxy-&gt;start_p(Mojo::Transaction::HTTP-&gt;new);
</pre>
<p>Perform non-blocking request for a custom Mojo::Transaction::HTTP object and forward response as efficiently as possible, returns a Mojo::Promise object.</p>

<pre>  # Forward with exception handling
  my $tx = $c-&gt;ua-&gt;build_tx(GET =&gt; 'http://mojolicious.org');
  $c-&gt;proxy-&gt;start_p($tx)-&gt;catch(sub ($err) {
    $c-&gt;log-&gt;debug(&quot;Proxy error: $err&quot;);
    $c-&gt;render(text =&gt; 'Something went wrong!', status =&gt; 400);
  });
  # Forward with custom request and response headers
  my $headers = $c-&gt;req-&gt;headers-&gt;clone-&gt;dehop;
  $headers-&gt;header('X-Proxy' =&gt; 'Mojo');
  my $tx = $c-&gt;ua-&gt;build_tx(GET =&gt; 'http://example.com' =&gt; $headers-&gt;to_hash);
  $c-&gt;proxy-&gt;start_p($tx);
  $tx-&gt;res-&gt;content-&gt;once(body =&gt; sub ($content) { $c-&gt;res-&gt;headers-&gt;header('X-Proxy' =&gt; 'Mojo') });
</pre> <h3>redirect_to</h3>
<pre>  $c = $c-&gt;redirect_to('named', foo =&gt; 'bar');
  $c = $c-&gt;redirect_to('named', {foo =&gt; 'bar'});
  $c = $c-&gt;redirect_to('/index.html');
  $c = $c-&gt;redirect_to('http://example.com/index.html');
</pre>
<p>Prepare a 302 (if the status code is not already &quot;3xx&quot;) redirect response with &quot;Location&quot; header, takes the same arguments as &quot;url_for&quot;.</p>

<pre>  # Moved Permanently
  $c-&gt;res-&gt;code(301);
  $c-&gt;redirect_to('some_route');
  # Temporary Redirect
  $c-&gt;res-&gt;code(307);
  $c-&gt;redirect_to('some_route');
</pre> <h3>reply-&gt;asset</h3>
<pre>  $c-&gt;reply-&gt;asset(Mojo::Asset::File-&gt;new);
</pre>
<p>Reply with a Mojo::Asset::File or Mojo::Asset::Memory object using &quot;serve_asset&quot; in Mojolicious::Static, and perform content negotiation with &quot;Range&quot;, &quot;If-Modified-Since&quot; and &quot;If-None-Match&quot; headers.</p>

<pre>  # Serve asset with custom modification time
  my $asset = Mojo::Asset::Memory-&gt;new;
  $asset-&gt;add_chunk('Hello World!')-&gt;mtime(784111777);
  $c-&gt;res-&gt;headers-&gt;content_type('text/plain');
  $c-&gt;reply-&gt;asset($asset);
  # Serve static file if it exists
  if (my $asset = $c-&gt;app-&gt;static-&gt;file('images/logo.png')) {
    $c-&gt;res-&gt;headers-&gt;content_type('image/png');
    $c-&gt;reply-&gt;asset($asset);
  }
</pre> <h3>reply-&gt;exception</h3>
<pre>  $c = $c-&gt;reply-&gt;exception('Oops!');
  $c = $c-&gt;reply-&gt;exception(Mojo::Exception-&gt;new);
</pre>
<p>Render an exception response in the appropriate format by delegating to more specific exception helpers.</p> <h3>reply-&gt;file</h3>
<pre>  $c-&gt;reply-&gt;file('/etc/passwd');
</pre>
<p>Reply with a static file from an absolute path anywhere on the file system using &quot;static&quot; in Mojolicious.</p>

<pre>  # Longer version
  $c-&gt;reply-&gt;asset(Mojo::Asset::File-&gt;new(path =&gt; '/etc/passwd'));
  # Serve file from an absolute path with a custom content type
  $c-&gt;res-&gt;headers-&gt;content_type('application/myapp');
  $c-&gt;reply-&gt;file('/home/sri/foo.txt');
  # Serve file from a secret application directory
  $c-&gt;reply-&gt;file($c-&gt;app-&gt;home-&gt;child('secret', 'file.txt'));
</pre> <h3>reply-&gt;html_exception</h3>
<pre>  $c = $c-&gt;reply-&gt;html_exception('Oops!');
  $c = $c-&gt;reply-&gt;html_exception(Mojo::Exception-&gt;new);
</pre>
<p>Render the exception template &quot;exception.$mode.$format.*&quot; or &quot;exception.$format.*&quot; and set the response status code to 500. Also sets the stash values &quot;exception&quot; to a Mojo::Exception object and &quot;snapshot&quot; to a copy of the &quot;stash&quot; for use in the templates.</p> <h3>reply-&gt;html_not_found</h3>
<pre>  $c = $c-&gt;reply-&gt;html_not_found;
</pre>
<p>Render the not found template &quot;not_found.$mode.$format.*&quot; or &quot;not_found.$format.*&quot; and set the response status code to 404. Also sets the stash value &quot;snapshot&quot; to a copy of the &quot;stash&quot; for use in the templates.</p> <h3>reply-&gt;json_exception</h3>
<pre>  $c = $c-&gt;reply-&gt;json_exception('Oops!');
  $c = $c-&gt;reply-&gt;json_exception(Mojo::Exception-&gt;new);
</pre>
<p>Render a JSON response and set the response status to 500.</p> <h3>reply-&gt;json_not_found</h3>
<pre>  $c = $c-&gt;reply-&gt;json_not_found;
</pre>
<p>Render a JSON response and set the response status to 404.</p> <h3>reply-&gt;not_found</h3>
<pre>  $c = $c-&gt;reply-&gt;not_found;
</pre>
<p>Render a not found response in the appropriate format by delegating to more specific exception helpers.</p> <h3>reply-&gt;static</h3>
<pre>  $c-&gt;reply-&gt;static('images/logo.png');
  $c-&gt;reply-&gt;static('../lib/MyApp.pm');
</pre>
<p>Reply with a static file using &quot;static&quot; in Mojolicious, usually from the &quot;public&quot; directories or &quot;DATA&quot; sections of your application. Note that this helper uses a relative path, but does not protect from traversing to parent directories.</p>

<pre>  # Serve file from a relative path with a custom content type
  $c-&gt;res-&gt;headers-&gt;content_type('application/myapp');
  $c-&gt;reply-&gt;static('foo.txt');
</pre> <h3>reply-&gt;txt_exception</h3>
<pre>  $c = $c-&gt;reply-&gt;txt_exception('Oops!');
  $c = $c-&gt;reply-&gt;txt_exception(Mojo::Exception-&gt;new);
</pre>
<p>Render a plain text response and set the response status to 500.</p> <h3>reply-&gt;txt_not_found</h3>
<pre>  $c = $c-&gt;reply-&gt;txt_not_found;
</pre>
<p>Render a plain text response and set the response status to 404.</p> <h3>respond_to</h3>
<pre>  $c = $c-&gt;respond_to(
    json =&gt; {json =&gt; {message =&gt; 'Welcome!'}},
    html =&gt; {template =&gt; 'welcome'},
    any  =&gt; sub {...}
  );
</pre>
<p>Automatically select best possible representation for resource from &quot;format&quot; &quot;GET&quot;/&quot;POST&quot; parameter, &quot;format&quot; stash value or &quot;Accept&quot; request header, defaults to &quot;default_format&quot; in Mojolicious::Renderer or rendering an empty 204 response. Each representation can be handled with a callback or a hash reference containing arguments to be passed to &quot;render&quot; in Mojolicious::Controller.</p>

<pre>  # Everything else than &quot;json&quot; and &quot;xml&quot; gets a 204 response
  $c-&gt;respond_to(
    json =&gt; sub { $c-&gt;render(json =&gt; {just =&gt; 'works'}) },
    xml  =&gt; {text =&gt; '&lt;just&gt;works&lt;/just&gt;'},
    any  =&gt; {data =&gt; '', status =&gt; 204}
  );
</pre>
<p>For more advanced negotiation logic you can also use &quot;accepts&quot;.</p> <h3>session</h3>
<pre>  %= session 'foo'
</pre>
<p>Alias for &quot;session&quot; in Mojolicious::Controller.</p> <h3>stash</h3>
<pre>  %= stash 'foo'
  % stash foo =&gt; 'bar';
</pre>
<p>Alias for &quot;stash&quot; in Mojolicious::Controller.</p>

<pre>  %= stash('name') // 'Somebody'
</pre> <h3>timing-&gt;begin</h3>
<pre>  $c-&gt;timing-&gt;begin('foo');
</pre>
<p>Create named timestamp for &quot;timing-&gt;elapsed&quot;.</p> <h3>timing-&gt;elapsed</h3>
<pre>  my $elapsed = $c-&gt;timing-&gt;elapsed('foo');
</pre>
<p>Return fractional amount of time in seconds since named timstamp has been created with &quot;timing-&gt;begin&quot; or &quot;undef&quot; if no such timestamp exists.</p>

<pre>  # Log timing information
  $c-&gt;timing-&gt;begin('database_stuff');
  ...
  my $elapsed = $c-&gt;timing-&gt;elapsed('database_stuff');
  $c-&gt;app-&gt;log-&gt;debug(&quot;Database stuff took $elapsed seconds&quot;);
</pre> <h3>timing-&gt;rps</h3>
<pre>  my $rps = $c-&gt;timing-&gt;rps('0.001');
</pre>
<p>Return fractional number of requests that could be performed in one second if every singe one took the given amount of time in seconds or &quot;undef&quot; if the number is too low.</p>

<pre>  # Log more timing information
  $c-&gt;timing-&gt;begin('web_stuff');
  ...
  my $elapsed = $c-&gt;timing-&gt;elapsed('web_stuff');
  my $rps     = $c-&gt;timing-&gt;rps($elapsed);
  $c-&gt;app-&gt;log-&gt;debug(&quot;Web stuff took $elapsed seconds ($rps per second)&quot;);
</pre> <h3>timing-&gt;server_timing</h3>
<pre>  $c-&gt;timing-&gt;server_timing('metric');
  $c-&gt;timing-&gt;server_timing('metric', 'Some Description');
  $c-&gt;timing-&gt;server_timing('metric', 'Some Description', '0.001');
</pre>
<p>Create &quot;Server-Timing&quot; header with optional description and duration.</p>

<pre>  # &quot;Server-Timing: miss&quot;
  $c-&gt;timing-&gt;server_timing('miss');
  # &quot;Server-Timing: dc;desc=atl&quot;
  $c-&gt;timing-&gt;server_timing('dc', 'atl');
  # &quot;Server-Timing: db;desc=Database;dur=0.0001&quot;
  $c-&gt;timing-&gt;begin('database_stuff');
  ...
  my $elapsed = $c-&gt;timing-&gt;elapsed('database_stuff');
  $c-&gt;timing-&gt;server_timing('db', 'Database', $elapsed);
  # &quot;Server-Timing: miss, dc;desc=atl&quot;
  $c-&gt;timing-&gt;server_timing('miss');
  $c-&gt;timing-&gt;server_timing('dc', 'atl');
</pre> <h3>title</h3>
<pre>  %= title
  % title 'Welcome!';
  % title 'Welcome!', foo =&gt; 'bar';
</pre>
<p>Get or set &quot;title&quot; stash value, all additional key/value pairs get merged into the &quot;stash&quot;.</p> <h3>ua</h3>
<pre>  %= ua-&gt;get('mojolicious.org')-&gt;result-&gt;dom-&gt;at('title')-&gt;text
</pre>
<p>Alias for &quot;ua&quot; in Mojolicious.</p> <h3>url_for</h3>
<pre>  %= url_for 'named', foo =&gt; 'bar', baz =&gt; 'yada'
</pre>
<p>Alias for &quot;url_for&quot; in Mojolicious::Controller.</p>

<pre>  %= url_for('/index.html')-&gt;query(foo =&gt; 'bar')
</pre> <h3>url_for_asset</h3>
<pre>  %= url_for_asset('/app.js');
</pre>
<p>Alias for &quot;url_for_asset&quot; in Mojolicious::Controller.</p> <h3>url_for_file</h3>
<pre>  %= url_for_file('/index.html');
</pre>
<p>Alias for &quot;url_for_file&quot; in Mojolicious::Controller.</p> <h3>url_with</h3>
<pre>  %= url_with 'named', foo =&gt; 'bar', baz =&gt; 'yada'
</pre>
<p>Does the same as &quot;url_for&quot;, but inherits query parameters from the current request.</p>

<pre>  %= url_with-&gt;query({page =&gt; 2})
</pre> <h3>validation</h3>
<pre>  my $v = $c-&gt;validation;
</pre>
<p>Get Mojolicious::Validator::Validation object for current request to validate file uploads as well as &quot;GET&quot; and &quot;POST&quot; parameters extracted from the query string and &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; message body. Parts of the request body need to be loaded into memory to parse &quot;POST&quot; parameters, so you have to make sure it is not excessively large. There's a 16MiB limit for requests by default.</p>

<pre>  # Validate GET/POST parameter
  my $v = $c-&gt;validation;
  $v-&gt;required('title', 'trim')-&gt;size(3, 50);
  my $title = $v-&gt;param('title');
  # Validate file upload
  my $v = $c-&gt;validation;
  $v-&gt;required('tarball')-&gt;upload-&gt;size(1, 1048576);
  my $tarball = $v-&gt;param('tarball');
</pre> <h2>METHODS</h2>
<p>Mojolicious::Plugin::DefaultHelpers inherits all methods from Mojolicious::Plugin and implements the following new ones.</p> <h3>register</h3>
<pre>  $plugin-&gt;register(Mojolicious-&gt;new);
</pre>
<p>Register helpers in Mojolicious application.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
