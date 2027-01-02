---
title: "Web::Simple::Application(3)"
name: "web-simple-application"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-simple-application/"
description: "Web::Simple::Application – A base class for your Web-Simple application"
---

<p>Web::Simple::Application – A base class for your Web-Simple application</p> <h2>DESCRIPTION</h2>
<p>This is a base class for your Web::Simple application. You probably don't need to construct this class yourself, since Web::Simple does the 'heavy lifting' for you in that regards.</p> <h2>METHODS</h2>
<p>This class exposes the following public methods.</p> <h3>default_config</h3>
<p>Merges with the &quot;config&quot; initializer to provide configuration information for your application. For example:</p>

<pre>  sub default_config {
    (
      title =&gt; 'Bloggery',
      posts_dir =&gt; $FindBin::Bin.'/posts',
    );
  }
</pre>
<p>Now, the &quot;config&quot; attribute of $self will be set to a HashRef containing keys 'title' and 'posts_dir'.</p>
<p>The keys from default_config are merged into any config supplied, so if you construct your application like:</p>

<pre>  MyWebSimpleApp::Web-&gt;new(
    config =&gt; { title =&gt; 'Spoon', environment =&gt; 'dev' }
  )
</pre>
<p>then &quot;config&quot; will contain:</p>

<pre>  {
    title =&gt; 'Spoon',
    posts_dir =&gt; '/path/to/myapp/posts',
    environment =&gt; 'dev'
  }
</pre> <h3>run_if_script</h3>
<p>The run_if_script method is designed to be used at the end of the script or .pm file where your application class is defined - for example:</p>

<pre>  ## my_web_simple_app.pl
  #!/usr/bin/env perl
  use Web::Simple 'HelloWorld';
  {
    package HelloWorld;
    sub dispatch_request {
      sub (GET) {
        [ 200, [ 'Content-type', 'text/plain' ], [ 'Hello world!' ] ]
      },
      sub () {
        [ 405, [ 'Content-type', 'text/plain' ], [ 'Method not allowed' ] ]
      }
    }
  }
  HelloWorld-&gt;run_if_script;
</pre>
<p>This returns a true value, so your file is now valid as a module - so</p>

<pre>  require 'my_web_simple_app.pl';
  my $hw = HelloWorld-&gt;new;
</pre>
<p>will work fine (and you can rename it to lib/HelloWorld.pm later to make it a real use-able module).</p>
<p>However, it detects if it's being run as a script (via testing $0) and if so attempts to do the right thing.</p>
<p>If run under a CGI environment, your application will execute as a CGI.</p>
<p>If run under a FastCGI environment, your application will execute as a FastCGI process (this works both for dynamic shared-hosting-style FastCGI and for apache FastCgiServer style setups).</p>
<p>If run from the commandline with a URL path, it runs a GET request against that path -</p>

<pre>  $ perl -Ilib examples/hello-world/hello-world.cgi /
  200 OK
  Content-Type: text/plain
  
  Hello world!
</pre>
<p>You can also provide a method name -</p>

<pre>  $ perl -Ilib examples/hello-world/hello-world.cgi POST /
  405 Method Not Allowed
  Content-Type: text/plain
  
  Method not allowed
</pre>
<p>For a POST or PUT request, pairs on the command line will be treated as form variables. For any request, pairs on the command line ending in : are treated as headers, and 'Content:' will set the request body -</p>

<pre>  $ ./myapp POST / Accept: text/html form_field_name form_field_value
  
  $ ./myapp POST / Content-Type: text/json Content: '{ &quot;json&quot;: &quot;here&quot; }'
</pre>
<p>The body of the response is sent to STDOUT and the headers to STDERR, so</p>

<pre>  $ ./myapp GET / &gt;index.html
</pre>
<p>will generally do the right thing.</p>
<p>To send basic authentication credentials, use user:pass@ syntax -</p>

<pre>  $ ./myapp GET bob:secret@/protected/path
</pre>
<p>Additionally, you can treat the file as though it were a standard PSGI application file (*.psgi). For example you can start up up with &quot;plackup&quot;</p>

<pre>  plackup my_web_simple_app.pl
</pre>
<p>or &quot;starman&quot;</p>

<pre>  starman my_web_simple_app.pl
</pre> <h3>to_psgi_app</h3>
<p>This method is called by &quot;run_if_script&quot; to create the PSGI app coderef for use via Plack and plackup. If you want to globally add middleware, you can override this method:</p>

<pre>  use Web::Simple 'HelloWorld';
 
  {
    package HelloWorld;
    use Plack::Builder;
  
    around 'to_psgi_app', sub {
      my ($orig, $self) = (shift, shift);
      my $app = $self-&gt;$orig(@_); 
      builder {
        enable ...; ## whatever middleware you want
        $app;
      };
    };
  }
</pre>
<p>This method can also be used to mount a Web::Simple application within a separate &quot;*.psgi&quot; file -</p>

<pre>  use strictures 1;
  use Plack::Builder;
  use WSApp;
  use AnotherWSApp;
  builder {
    mount '/' =&gt; WSApp-&gt;to_psgi_app;
    mount '/another' =&gt; AnotherWSApp-&gt;to_psgi_app;
  };
</pre>
<p>This method can be called as a class method, in which case it implicitly calls -&gt;new, or as an object method ... in which case it doesn't.</p> <h3>run</h3>
<p>Used for running your application under stand-alone CGI and FCGI modes.</p>
<p>I should document this more extensively but run_if_script will call it when you need it, so don't worry about it too much.</p> <h3>run_test_request</h3>
<pre>  my $res = $app-&gt;run_test_request(GET =&gt; '/' =&gt; %headers);
  my $res = $app-&gt;run_test_request(POST =&gt; '/' =&gt; %headers_or_form);
  my $res = $app-&gt;run_test_request($http_request);
</pre>
<p>Accepts either an HTTP::Request object or ($method, $path) and runs that request against the application, returning an HTTP::Response object.</p>
<p>If the HTTP method is POST or PUT, then a series of pairs can be passed after this to create a form style message body. If you need to test an upload, then create an HTTP::Request object by hand or use the &quot;POST&quot; subroutine provided by HTTP::Request::Common.</p>
<p>If you prefix the URL with 'user:pass@' this will be converted into an Authorization header for HTTP basic auth:</p>

<pre>  my $res = $app-&gt;run_test_request(
              GET =&gt; 'bob:secret@/protected/resource'
            );
</pre>
<p>If pairs are passed where the key ends in :, it is instead treated as a headers, so:</p>

<pre>  my $res = $app-&gt;run_test_request(
              POST =&gt; '/',
             'Accept:' =&gt; 'text/html',
              some_form_key =&gt; 'value'
            );
</pre>
<p>will do what you expect. You can also pass a special key of Content: to set the request body:</p>

<pre>  my $res = $app-&gt;run_test_request(
              POST =&gt; '/',
              'Content-Type:' =&gt; 'text/json',
              'Content:' =&gt; '{ &quot;json&quot;: &quot;here&quot; }',
            );
</pre> <h2>AUTHORS</h2>
<p>See Web::Simple for authors.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See Web::Simple for the copyright and license.</p>
