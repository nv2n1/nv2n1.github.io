---
title: "Catalyst::Response(3)"
name: "catalyst-response"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-response/"
description: "Catalyst::Response – stores output responding to the current client request"
---

<p>Catalyst::Response – stores output responding to the current client request</p> <h2>SYNOPSIS</h2>
<pre><code>    $res = $c-&gt;response;
    $res-&gt;body;
    $res-&gt;code;
    $res-&gt;content_encoding;
    $res-&gt;content_length;
    $res-&gt;content_type;
    $res-&gt;cookies;
    $res-&gt;header;
    $res-&gt;headers;
    $res-&gt;output;
    $res-&gt;redirect;
    $res-&gt;status;
    $res-&gt;write;</code></pre><h2>DESCRIPTION</h2>
<p>This is the Catalyst Response class, which provides methods for responding to the current client request. The appropriate Catalyst::Engine for your environment will turn the Catalyst::Response into a HTTP Response and return it to the client.</p> <h2>METHODS</h2> <h3>$res-&gt;body( $text | $fh | $iohandle_object )</h3>
<pre>    $c-&gt;response-&gt;body('Catalyst rocks!');
</pre>
<p>Sets or returns the output (text or binary data). If you are returning a large body, you might want to use a IO::Handle type of object (Something that implements the getline method in the same fashion), or a filehandle GLOB. These will be passed down to the PSGI handler you are using and might be optimized using server specific abilities (for example Twiggy will attempt to server a real local file in a non blocking manner).</p>
<p>If you are using a filehandle as the body response you are responsible for making sure it conforms to the PSGI specification with regards to content encoding. Unlike with scalar body values or when using the streaming interfaces we currently do not attempt to normalize and encode your filehandle. In general this means you should be sure to be sending bytes not UTF8 decoded multibyte characters.</p>
<p>Most of the time when you do:</p>

<pre>    open(my $fh, '&lt;:raw', $path);
</pre>
<p>You should be fine. If you open a filehandle with a PerlIO layer you probably are not fine. You can usually fix this by explicitly using binmode to set the IOLayer to :raw. Its possible future versions of Catalyst will try to 'do the right thing'.</p>
<p>When using a IO::Handle type of object and no content length has been already set in the response headers Catalyst will make a reasonable attempt to determine the size of the Handle. Depending on the implementation of your handle object, setting the content length may fail. If it is at all possible for you to determine the content length of your handle object, it is recommended that you set the content length in the response headers yourself, which will be respected and sent by Catalyst in the response.</p>
<p>Please note that the object needs to implement &quot;getline&quot;, not just &quot;read&quot;. Older versions of Catalyst expected your filehandle like objects to do read. If you have code written for this expectation and you cannot change the code to meet the PSGI specification, you can try the following middleware Plack::Middleware::AdaptFilehandleRead which will attempt to wrap your object in an interface that so conforms.</p>
<p>Starting from version 5.90060, when using an IO::Handle object, you may want to use Plack::Middleware::XSendfile, to delegate the actual serving to the frontend server. To do so, you need to pass to &quot;body&quot; an IO object with a &quot;path&quot; method. This can be achieved in two ways.</p>
<p>Either using Plack::Util:</p>

<pre>  my $fh = IO::File-&gt;new($file, 'r');
  Plack::Util::set_io_path($fh, $file);
</pre>
<p>Or using IO::File::WithPath</p>

<pre>  my $fh = IO::File::WithPath-&gt;new($file, 'r');
</pre>
<p>And then passing the filehandle to body and setting headers, if needed.</p>

<pre>  $c-&gt;response-&gt;body($fh);
  $c-&gt;response-&gt;headers-&gt;content_type('text/plain');
  $c-&gt;response-&gt;headers-&gt;content_length(-s $file);
  $c-&gt;response-&gt;headers-&gt;last_modified((stat($file))[9]);
</pre>
<p>Plack::Middleware::XSendfile can be loaded in the application so:</p>

<pre> __PACKAGE__-&gt;config(
     psgi_middleware =&gt; [
         'XSendfile',
         # other middlewares here...
        ],
 );
</pre>
<p><b>Beware</b> that loading the middleware without configuring the webserver to set the request header &quot;X-Sendfile-Type&quot; to a supported type (&quot;X-Accel-Redirect&quot; for nginx, &quot;X-Sendfile&quot; for Apache and Lighttpd), could lead to the disclosure of private paths to malicious clients setting that header.</p>
<p>Nginx needs the additional X-Accel-Mapping header to be set in the webserver configuration, so the middleware will replace the absolute path of the IO object with the internal nginx path. This is also useful to prevent a buggy app to server random files from the filesystem, as it's an internal redirect.</p>
<p>An nginx configuration for FastCGI could look so:</p>

<pre> server {
     server_name example.com;
     root /my/app/root;
     location /private/repo/ {
         internal;
         alias /my/app/repo/;
     }
     location /private/staging/ {
         internal;
         alias /my/app/staging/;
     }
     location @proxy {
         include /etc/nginx/fastcgi_params;
         fastcgi_param SCRIPT_NAME '';
         fastcgi_param PATH_INFO   $fastcgi_script_name;
         fastcgi_param HTTP_X_SENDFILE_TYPE X-Accel-Redirect;
         fastcgi_param HTTP_X_ACCEL_MAPPING /my/app=/private;
         fastcgi_pass  unix:/my/app/run/app.sock;
    }
 }
</pre>
<p>In the example above, passing filehandles with a local path matching /my/app/staging or /my/app/repo will be served by nginx. Passing paths with other locations will lead to an internal server error.</p>
<p>Setting the body to a filehandle without the &quot;path&quot; method bypasses the middleware completely.</p>
<p>For Apache and Lighttpd, the mapping doesn't apply and setting the X-Sendfile-Type is enough.</p> <h3>$res-&gt;has_body</h3>
<p>Predicate which returns true when a body has been set.</p> <h3>$res-&gt;code</h3>
<p>Alias for $res-&gt;status.</p> <h3>$res-&gt;content_encoding</h3>
<p>Shortcut for $res-&gt;headers-&gt;content_encoding.</p> <h3>$res-&gt;content_length</h3>
<p>Shortcut for $res-&gt;headers-&gt;content_length.</p> <h3>$res-&gt;content_type</h3>
<p>Shortcut for $res-&gt;headers-&gt;content_type.</p>
<p>This value is typically set by your view or plugin. For example, Catalyst::Plugin::Static::Simple will guess the mime type based on the file it found, while Catalyst::View::TT defaults to &quot;text/html&quot;.</p> <h3>$res-&gt;content_type_charset</h3>
<p>Shortcut for $res-&gt;headers-&gt;content_type_charset;</p> <h3>$res-&gt;cookies</h3>
<p>Returns a reference to a hash containing cookies to be set. The keys of the hash are the cookies' names, and their corresponding values are hash references used to construct a CGI::Simple::Cookie object.</p>

<pre>    $c-&gt;response-&gt;cookies-&gt;{foo} = { value =&gt; '123' };
</pre>
<p>The keys of the hash reference on the right correspond to the CGI::Simple::Cookie parameters of the same name, except they are used without a leading dash. Possible parameters are:</p>
<dl> 
<dt>value</dt> 
 
<dt>expires</dt> 
 
<dt>domain</dt> 
 
<dt>path</dt> 
 
<dt>secure</dt> 
 
<dt>httponly</dt> 

</dl> <h3>$res-&gt;header</h3>
<p>Shortcut for $res-&gt;headers-&gt;header.</p> <h3>$res-&gt;headers</h3>
<p>Returns an HTTP::Headers object, which can be used to set headers.</p>

<pre>    $c-&gt;response-&gt;headers-&gt;header( 'X-Catalyst' =&gt; $Catalyst::VERSION );
</pre> <h3>$res-&gt;output</h3>
<p>Alias for $res-&gt;body.</p> <h3>$res-&gt;redirect( $url, $status )</h3>
<p>Causes the response to redirect to the specified URL. The default status is 302.</p>

<pre>    $c-&gt;response-&gt;redirect( 'http://slashdot.org' );
    $c-&gt;response-&gt;redirect( 'http://slashdot.org', 307 );
</pre>
<p>This is a convenience method that sets the Location header to the redirect destination, and then sets the response status. You will want to &quot; return &quot; or &quot;$c-&gt;detach()&quot; to interrupt the normal processing flow if you want the redirect to occur straight away.</p>
<p><b>Note:</b> do not give a relative URL as $url, i.e: one that is not fully qualified (= &quot;http://...&quot;, etc.) or that starts with a slash (= &quot;/path/here&quot;). While it may work, it is not guaranteed to do the right thing and is not a standard behaviour. You may opt to use <b>uri_for()</b> or <b>uri_for_action()</b> instead.</p>
<p><b>Note:</b> If $url is an object that does -&gt;as_string (such as URI, which is what you get from -&gt;uri_for) we automatically call that to stringify. This should ease the common case usage</p>

<pre>    return $c-&gt;res-&gt;redirect( $c-&gt;uri_for(...));
</pre> <h3>$res-&gt;location</h3>
<p>Sets or returns the HTTP 'Location'.</p> <h3>$res-&gt;status</h3>
<p>Sets or returns the HTTP status.</p>

<pre>    $c-&gt;response-&gt;status(404);
</pre>
<p>$res-&gt;code is an alias for this, to match HTTP::Response-&gt;code.</p> <h3>$res-&gt;write( $data )</h3>
<p>Writes $data to the output stream. Calling this method will finalize your headers and send the headers and status code response to the client (so changing them afterwards is a waste... be sure to set your headers correctly first).</p>
<p>You may call this as often as you want throughout your response cycle. You may even set a 'body' afterward. So for example you might write your HTTP headers and the HEAD section of your document and then set the body from a template driven from a database. In some cases this can seem to the client as if you had a faster overall response (but note that unless your server support chunked body your content is likely to get queued anyway (Starman and most other http 1.1 webservers support this).</p>
<p>If there is an encoding set, we encode each line of the response (the default encoding is UTF-8).</p> <h3>$res-&gt;unencoded_write( $data )</h3>
<p>Works just like -&gt;write but we don't apply any content encoding to $data. Use this if you are already encoding the $data or the data is arriving from an encoded storage.</p> <h3>$res-&gt;write_fh</h3>
<p>Returns an instance of Catalyst::Response::Writer, which is a lightweight decorator over the PSGI $writer object (see PSGI.pod\Delayed-Response-and-Streaming-Body).</p>
<p>In addition to proxying the &quot;write&quot; and &quot;close&quot; method from the underlying PSGI writer, this proxy object knows any application wide encoding, and provides a method &quot;write_encoded&quot; that will properly encode your written lines based upon your encoding settings. By default in Catalyst responses are UTF-8 encoded and this is the encoding used if you respond via &quot;write_encoded&quot;. If you want to handle encoding yourself, you can use the &quot;write&quot; method directly.</p>
<p>Encoding only applies to content types for which it matters. Currently the following content types are assumed to need encoding: text (including HTML), xml and javascript.</p>
<p>We provide access to this object so that you can properly close over it for use in asynchronous and nonblocking applications. For example (assuming you are using a supporting server, like Twiggy:</p>

<pre>    package AsyncExample::Controller::Root;
    use Moose;
    BEGIN { extends 'Catalyst::Controller' }
    sub prepare_cb {
      my $write_fh = pop;
      return sub {
        my $message = shift;
        $write_fh-&gt;write(&quot;Finishing: $message\n&quot;);
        $write_fh-&gt;close;
      };
    }
    sub anyevent :Local :Args(0) {
      my ($self, $c) = @_;
      my $cb = $self-&gt;prepare_cb($c-&gt;res-&gt;write_fh);
      my $watcher;
      $watcher = AnyEvent-&gt;timer(
        after =&gt; 5,
        cb =&gt; sub {
          $cb-&gt;(scalar localtime);
          undef $watcher; # cancel circular-ref
        });
    }
</pre>
<p>Like the 'write' method, calling this will finalize headers. Unlike 'write' when you can this it is assumed you are taking control of the response so the body is never finalized (there isn't one anyway) and you need to call the close method.</p> <h3>$res-&gt;print( @data )</h3>
<p>Prints @data to the output stream, separated by $,. This lets you pass the response object to functions that want to write to an IO::Handle.</p> <h3>$res-&gt;<b>finalize_headers()</b></h3>
<p>Writes headers to response if not already written</p> <h3>from_psgi_response</h3>
<p>Given a PSGI response (either three element ARRAY reference OR coderef expecting a $responder) set the response from it.</p>
<p>Properly supports streaming and delayed response and / or async IO if running under an expected event loop.</p>
<p>If passed an object, will expect that object to do a method &quot;as_psgi&quot;.</p>
<p>Example:</p>

<pre>    package MyApp::Web::Controller::Test;
    use base 'Catalyst::Controller';
    use Plack::App::Directory;
    my $app = Plack::App::Directory-&gt;new({ root =&gt; &quot;/path/to/htdocs&quot; })
      -&gt;to_app;
    sub myaction :Local Args {
      my ($self, $c) = @_;
      $c-&gt;res-&gt;from_psgi_response($app-&gt;($c-&gt;req-&gt;env));
    }
    sub streaming_body :Local {
      my ($self, $c) = @_;
      my $psgi_app = sub {
          my $respond = shift;
          my $writer = $respond-&gt;([200,[&quot;Content-Type&quot; =&gt; &quot;text/plain&quot;]]);
          $writer-&gt;write(&quot;body&quot;);
          $writer-&gt;close;
      };
      $c-&gt;res-&gt;from_psgi_response($psgi_app);
    }
</pre>
<p>Please note this does not attempt to map or nest your PSGI application under the Controller and Action namespace or path. You may wish to review 'PSGI Helpers' under Catalyst::Utils for help in properly nesting applications.</p>
<p><b>NOTE</b> If your external PSGI application returns a response that has a character set associated with the content type (such as &quot;text/html; charset=UTF-8&quot;) we set $c-&gt;clear_encoding to remove any additional content type encoding processing later in the application (this is done to avoid double encoding issues).</p>
<p><b>NOTE</b> If your external PSGI application is streaming, we assume you completely handle the entire jobs (including closing the stream). This will also bypass the output finalization methods on Catalyst (such as 'finalize_body' which gets called but then skipped when it finds that output is already finished.) Its possible this might cause issue with some plugins that want to do 'things' during those finalization methods. Just understand what is happening.</p> <h3>encodable_content_type</h3>
<p>This is a regular expression used to determine of the current content type should be considered encodable. Currently we apply default encoding (usually UTF8) to text type contents. Here's the default regular expression:</p>
<p>This would match content types like:</p>

<pre>    text/plain
    text/html
    text/xml
    application/javascript
    application/xml
    application/vnd.user+xml
</pre>
<p><b>NOTE</b>: We don't encode JSON content type responses by default since most of the JSON serializers that are commonly used for this task will do so automatically and we don't want to double encode. If you are not using a tool like JSON to produce JSON type content, (for example you are using a template system, or creating the strings manually) you will need to either encoding the body yourself:</p>

<pre>    $c-&gt;response-&gt;body( $c-&gt;encoding-&gt;encode( $body, $c-&gt;_encode_check ) );
</pre>
<p>Or you can alter the regular expression using this attribute.</p> <h3>encodable_response</h3>
<p>Given a Catalyst::Response return true if its one that can be encoded.</p>

<pre>     make sure there is an encoding set on the response
     make sure the content type is encodable
     make sure no content type charset has been already set to something different from the global encoding
     make sure no content encoding is present.
</pre>
<p>Note this does not inspect a body since we do allow automatic encoding on streaming type responses.</p> <h3>DEMOLISH</h3>
<p>Ensures that the response is flushed and closed at the end of the request.</p> <h3>meta</h3>
<p>Provided by Moose</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
