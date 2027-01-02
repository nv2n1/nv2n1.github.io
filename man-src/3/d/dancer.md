---
title: "Dancer(3)"
name: "dancer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer/"
description: "Dancer – lightweight yet powerful web application framework"
---

<p>Dancer – lightweight yet powerful web application framework</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use Dancer;
    get '/hello/:name' =&gt; sub {
        return "Why, hello there " . param('name');
    };
    dance;</code></pre><p>The above is a basic but functional web app created with Dancer. If you want to see more examples and get up and running quickly, check out the Dancer::Introduction and the Dancer::Cookbook. For examples on deploying your Dancer applications, see Dancer::Deployment.</p><h2>DESCRIPTION</h2>
<p>Dancer is a web application framework designed to be as effortless as possible for the developer, taking care of the boring bits as easily as possible, yet staying out of your way and letting you get on with writing your code.</p>
<p>Dancer aims to provide the simplest way for writing web applications, and offers the flexibility to scale between a very simple lightweight web service consisting of a few lines of code in a single file, all the way up to a more complex fully-fledged web application with session support, templates for views and layouts, etc.</p>
<p>If you don't want to write CGI scripts by hand, and find Catalyst too big or cumbersome for your project, Dancer is what you need.</p>
<p>Dancer has few pre-requisites, so your Dancer webapps will be easy to deploy.</p>
<p>Dancer apps can be used with an embedded web server (great for easy testing), and can run under PSGI/Plack for easy deployment in a variety of webserver environments.</p> <h2>MORE DOCUMENTATION</h2>
<p>This documentation describes all the exported symbols of Dancer. If you want a quick start guide to discover the framework, you should look at Dancer::Introduction, or Dancer::Tutorial to learn by example.</p>
<p>If you want to have specific examples of code for real-life problems, see the Dancer::Cookbook.</p>
<p>If you want to see configuration examples of different deployment solutions involving Dancer and Plack, see Dancer::Deployment.</p>
<p>You can find out more about the many useful plugins available for Dancer in Dancer::Plugins.</p> <h2>DANCER 2</h2>
<p>This is the original version of Dancer, which is now in maintenance mode. This means that it will not receive significant new features, but will continue to receive bugfixes and security fixes. However, no &quot;end of life&quot; date has been set, and it is expected that this version of Dancer will continue to receive bugfixes and security fixes for quite some time yet.</p>
<p>However, you should consider migrating to Dancer2 instead when you can, and are advised to use Dancer2 for newly-started apps.</p>
<p>Dancer2 is mostly backwards compatible, but has been re-written from the ground up to be more maintainable and extensible, and is the future of Dancer.</p>
<p>Dancer2::Manual::Migration covers the changes you should be aware of when migrating an existing Dancer 1 powered app to Dancer 2.</p> <h2>EXPORTS</h2>
<p>By default, &quot;use Dancer&quot; exports all the functions below plus sets up your app. You can control the exporting through the normal Exporter mechanism. For example:</p>

<pre>    # Just export the route controllers
    use Dancer qw(get post put patch del);
    # Export everything but pass to avoid clashing with Test::More
    use Test::More;
    use Dancer qw(!pass);
</pre>
<p>Please note that the utf8 and strict pragmas are exported by this module.</p>
<p>By default, the warnings pragma will also be exported, meaning your app/script will be running under &quot;use warnings&quot;. If you do not want this, set the global_warnings setting to a false value.</p>
<p>There are also some special tags to control exports and behaviour.</p> <h3>:moose</h3>
<p>This will export everything except functions which clash with Moose. Currently these are &quot;after&quot; and &quot;before&quot;.</p> <h3>:syntax</h3>
<p>This tells Dancer to just export symbols and not set up your app. This is most useful for writing Dancer code outside of your main route handler.</p> <h3>:tests</h3>
<p>This will export everything except functions which clash with commonly used testing modules. Currently these are &quot;pass&quot;.</p>
<p>It can be combined with other export pragmas. For example, while testing...</p>

<pre>    use Test::More;
    use Dancer qw(:syntax :tests);
    # Test::Most also exports &quot;set&quot; and &quot;any&quot;
    use Test::Most;
    use Dancer qw(:syntax :tests !set !any);
    # Alternatively, if you want to use Dancer's set and any...
    use Test::Most qw(!set !any);
    use Dancer qw(:syntax :tests);
</pre> <h3>:script</h3>
<p>This will export all the keywords, load the configuration, and will not try to parse command-line arguments via Dancer::GetOpt.</p>
<p>This is useful when you want to use your Dancer application from a script.</p>

<pre>    use MyApp;
    use Dancer ':script';
    MyApp::schema('DBSchema')-&gt;deploy();
</pre>
<p>Note that using &quot;:script&quot; will disable command-line parsing for all subsequent invocations of &quot;use Dancer&quot; (such that you don't have to use &quot;:script&quot; for each and every module to make sure the command-line arguments don't get stolen by Dancer).</p> <h3>!keyword</h3>
<p>If you want to simply prevent Dancer from exporting specific keywords (perhaps you plan to implement them yourself in a different way, or you don't plan to use them and they clash with another module you're loading), you can simply exclude them:</p>

<pre>    use Dancer qw(!session);
</pre>
<p>The above would import all keywords as normal, with the exception of &quot;session&quot;.</p> <h2>FUNCTIONS</h2> <h3>after</h3>
<p>Deprecated - see the &quot;after&quot; hook.</p> <h3>any</h3>
<p>Defines a route for multiple HTTP methods at once:</p>

<pre>    any ['get', 'post'] =&gt; '/myaction' =&gt; sub {
        # code
    };
</pre>
<p>Or even, a route handler that would match any HTTP methods:</p>

<pre>    any '/myaction' =&gt; sub {
        # code
    };
</pre> <h3>before</h3>
<p>Deprecated - see the &quot;before&quot; hook.</p> <h3>before_template</h3>
<p>Deprecated - see the &quot;before_template&quot; hook.</p> <h3>cookies</h3>
<p>Accesses cookies values, it returns a HashRef of Dancer::Cookie objects:</p>

<pre>    get '/some_action' =&gt; sub {
        my $cookie = cookies-&gt;{name};
        return $cookie-&gt;value;
    };
</pre>
<p>In the case you have stored something other than a Scalar in your cookie:</p>

<pre>    get '/some_action' =&gt; sub {
        my $cookie = cookies-&gt;{oauth};
        my %values = $cookie-&gt;value;
        return ($values{token}, $values{token_secret});
    };
</pre> <h3>cookie</h3>
<p>Accesses a cookie value (or sets it). Note that this method will eventually be preferred over &quot;set_cookie&quot;.</p>

<pre>    cookie lang =&gt; &quot;fr-FR&quot;;              # set a cookie and return its value
    cookie lang =&gt; &quot;fr-FR&quot;, expires =&gt; &quot;2 hours&quot;;   # extra cookie info
    cookie &quot;lang&quot;                        # return a cookie value
</pre>
<p>If your cookie value is a key/value URI string, like</p>

<pre>    token=ABC&amp;user=foo
</pre>
<p>&quot;cookie&quot; will only return the first part (&quot;token=ABC&quot;) if called in scalar context. Use list context to fetch them all:</p>

<pre>    my @values = cookie &quot;name&quot;;
</pre>
<p>Note that if the client has sent more than one cookie with the same value, the one returned will be the last one seen. This should only happen if you have set multiple cookies with the same name but different paths. So, don't do that.</p> <h3>config</h3>
<p>Accesses the configuration of the application:</p>

<pre>    get '/appname' =&gt; sub {
        return &quot;This is &quot; . config-&gt;{appname};
    };
</pre> <h3>content_type</h3>
<p>Sets the <b>content-type</b> rendered, for the current route handler:</p>

<pre>    get '/cat/:txtfile' =&gt; sub {
        content_type 'text/plain';
        # here we can dump the contents of param('txtfile')
    };
</pre>
<p>You can use abbreviations for content types. For instance:</p>

<pre>    get '/svg/:id' =&gt; sub {
        content_type 'svg';
        # here we can dump the image with id param('id')
    };
</pre>
<p>Note that if you want to change the default content-type for every route, you have to change the &quot;content_type&quot; setting instead.</p> <h3>dance</h3>
<p>Alias for the &quot;start&quot; keyword.</p> <h3>dancer_version</h3>
<p>Returns the version of Dancer. If you need the major version, do something like:</p>

<pre>  int(dancer_version);
</pre> <h3>debug</h3>
<p>Logs a message of debug level:</p>

<pre>    debug &quot;This is a debug message&quot;;
</pre>
<p>See Dancer::Logger for details on how to configure where log messages go.</p> <h3>dirname</h3>
<p>Returns the dirname of the path given:</p>

<pre>    my $dir = dirname($some_path);
</pre> <h3>engine</h3>
<p>Given a namespace, returns the current engine object</p>

<pre>    my $template_engine = engine 'template';
    my $html = $template_engine-&gt;apply_renderer(...);
    $template_engine-&gt;apply_layout($html);
</pre> <h3>error</h3>
<p>Logs a message of error level:</p>

<pre>    error &quot;This is an error message&quot;;
</pre>
<p>See Dancer::Logger for details on how to configure where log messages go.</p> <h3>false</h3>
<p>Constant that returns a false value (0).</p> <h3>forward</h3>
<p>Runs an internal redirect of the current request to another request. This helps you avoid having to redirect the user using HTTP and set another request to your application.</p>
<p>It effectively lets you chain routes together in a clean manner.</p>

<pre>    get '/demo/articles/:article_id' =&gt; sub {
        # you'll have to implement this next sub yourself :)
        change_the_main_database_to_demo();
        forward &quot;/articles/&quot; . params-&gt;{article_id};
    };
</pre>
<p>In the above example, the users that reach <i>/demo/articles/30</i> will actually reach <i>/articles/30</i> but we've changed the database to demo before.</p>
<p>This is pretty cool because it lets us retain our paths and offer a demo database by merely going to <i>/demo/...</i>.</p>
<p>You'll notice that in the example we didn't indicate whether it was <b>GET</b> or <b>POST</b>. That is because &quot;forward&quot; chains the same type of route the user reached. If it was a <b>GET</b>, it will remain a <b>GET</b> (but if you do need to change the method, you can do so; read on below for details.)</p>
<p><b>WARNING</b> : using forward will <b>not</b> preserve session data set on the forwarding rule.</p>
<p><b>WARNING</b> : Issuing a forward immediately exits the current route, and perform the forward. Thus, any code after a forward is ignored, until the end of the route. e.g.</p>

<pre>    get '/foo/:article_id' =&gt; sub {
        if ($condition) {
            forward &quot;/articles/&quot; . params-&gt;{article_id};
            # The following code is never executed
            do_stuff();
        }
        more_stuff();
    };
</pre>
<p>So it's not necessary anymore to use &quot;return&quot; with forward.</p>
<p>Note that forward doesn't parse GET arguments. So, you can't use something like:</p>

<pre>     return forward '/home?authorized=1';
</pre>
<p>But &quot;forward&quot; supports an optional HashRef with parameters to be added to the actual parameters:</p>

<pre>     return forward '/home', { authorized =&gt; 1 };
</pre>
<p>Finally, you can add some more options to the forward method, in a third argument, also as a HashRef. That option is currently only used to change the method of your request. Use with caution.</p>

<pre>    return forward '/home', { auth =&gt; 1 }, { method =&gt; 'POST' };
</pre> <h3>from_dumper ($structure)</h3>
<p>Deserializes a Data::Dumper structure.</p> <h3>from_json ($structure, \%options)</h3>
<p>Deserializes a JSON structure. Can receive optional arguments. Those arguments are valid JSON arguments to change the behaviour of the default &quot;JSON::from_json&quot; function.</p>
<p>Compatibility notice: &quot;from_json&quot; changed in 1.3002 to take a hashref as options, instead of a hash.</p> <h3>from_yaml ($structure)</h3>
<p>Deserializes a YAML structure.</p> <h3>from_xml ($structure, %options)</h3>
<p>Deserializes a XML structure. Can receive optional arguments. These arguments are valid XML::Simple arguments to change the behaviour of the default &quot;XML::Simple::XMLin&quot; function.</p> <h3>get</h3>
<p>Defines a route for HTTP <b>GET</b> requests to the given path:</p>

<pre>    get '/' =&gt; sub {
        return &quot;Hello world&quot;;
    }
</pre>
<p>Note that a route to match <b>HEAD</b> requests is automatically created as well.</p> <h3>halt</h3>
<p>Sets a response object with the content given.</p>
<p>When used as a return value from a filter, this breaks the execution flow and renders the response immediately:</p>

<pre>    hook before sub {
        if ($some_condition) {
            halt(&quot;Unauthorized&quot;);
            # This code is not executed :
            do_stuff();
        }
    };
    get '/' =&gt; sub {
        &quot;hello there&quot;;
    };
</pre>
<p><b>WARNING</b> : Issuing a halt immediately exits the current route, and perform the halt. Thus, any code after a halt is ignored, until the end of the route. So it's not necessary anymore to use &quot;return&quot; with halt.</p> <h3>headers</h3>
<p>Adds custom headers to responses:</p>

<pre>    get '/send/headers', sub {
        headers 'X-Foo' =&gt; 'bar', X-Bar =&gt; 'foo';
    }
</pre> <h3>header</h3>
<p>adds a custom header to response:</p>

<pre>    get '/send/header', sub {
        header 'x-my-header' =&gt; 'shazam!';
    }
</pre>
<p>Note that it will overwrite the old value of the header, if any. To avoid that, see &quot;push_header&quot;.</p> <h3>push_header</h3>
<p>Do the same as &quot;header&quot;, but allow for multiple headers with the same name.</p>

<pre>    get '/send/header', sub {
        push_header 'x-my-header' =&gt; '1';
        push_header 'x-my-header' =&gt; '2';
        will result in two headers &quot;x-my-header&quot; in the response
    }
</pre> <h3>hook</h3>
<p>Adds a hook at some position. For example :</p>

<pre>  hook before_serializer =&gt; sub {
    my $response = shift;
    $response-&gt;content-&gt;{generated_at} = localtime();
  };
</pre>
<p>There can be multiple hooks assigned to a given position, and each will be executed in order. Note that <b>all</b> hooks are always called, even if they are defined in a different package loaded via &quot;load_app&quot;.</p>
<p>(For details on how to register new hooks from within plugins, see Dancer::Hook.) Supported <b>before</b> hooks (in order of execution):</p>
<dl> 
<dt>before_deserializer</dt> 
<dd>This hook receives no arguments.  <pre>  hook before_deserializer =&gt; sub {
    ...
  };
    </pre> </dd> 
<dt>before_file_render</dt> 
<dd>This hook receives as argument the path of the file to render.  <pre>  hook before_file_render =&gt; sub {
    my $path = shift;
    ...
  };
    </pre> </dd> 
<dt>before_error_init</dt> 
<dd>This hook receives as argument a Dancer::Error object.  <pre>  hook before_error_init =&gt; sub {
    my $error = shift;
    ...
  };
    </pre> </dd> 
<dt>before_error_render</dt> 
<dd>This hook receives as argument a Dancer::Error object.  <pre>  hook before_error_render =&gt; sub {
    my $error = shift;
  };
    </pre> </dd> 
<dt>before</dt> 
<dd>This hook receives one argument, the route being executed (a Dancer::Route object).  <pre>  hook before =&gt; sub {
    my $route_handler = shift;
    ...
  };
    </pre> <p>it is equivalent to the deprecated</p>  <pre>  before sub {
    ...
  };
    </pre> </dd> 
<dt>before_template_render</dt> 
<dd>This is an alias to 'before_template'. <p>This hook receives as argument a HashRef containing the tokens that will be passed to the template. You can use it to add more tokens, or delete some specific token.</p>  <pre>  hook before_template_render =&gt; sub {
    my $tokens = shift;
    delete $tokens-&gt;{user};
    $tokens-&gt;{time} = localtime;
  };
    </pre> <p>is equivalent to</p>  <pre>  hook before_template =&gt; sub {
    my $tokens = shift;
    delete $tokens-&gt;{user};
    $tokens-&gt;{time} = localtime;
  };
    </pre> </dd> 
<dt>before_layout_render</dt> 
<dd>This hook receives two arguments. The first one is a HashRef containing the tokens. The second is a ScalarRef representing the content of the template.  <pre>  hook before_layout_render =&gt; sub {
    my ($tokens, $html_ref) = @_;
    ...
  };
    </pre> </dd> 
<dt>before_serializer</dt> 
<dd>This hook receives as argument a Dancer::Response object.  <pre>  hook before_serializer =&gt; sub {
    my $response = shift;
    $response-&gt;content-&gt;{start_time} = time();
  };
    </pre> </dd>
</dl>
<p>Supported <b>after</b> hooks (in order of execution):</p>
<dl> 
<dt>after_deserializer</dt> 
<dd>This hook receives no arguments.  <pre>  hook after_deserializer =&gt; sub {
    ...
  };
    </pre> </dd> 
<dt>after_file_render</dt> 
<dd>This hook receives as argument a Dancer::Response object.  <pre>  hook after_file_render =&gt; sub {
    my $response = shift;
  };
    </pre> </dd> 
<dt>after_template_render</dt> 
<dd>This hook receives as argument a ScalarRef representing the content generated by the template.  <pre>  hook after_template_render =&gt; sub {
    my $html_ref = shift;
  };
    </pre> </dd> 
<dt>after_layout_render</dt> 
<dd>This hook receives as argument a ScalarRef representing the content generated by the layout  <pre>  hook after_layout_render =&gt; sub {
    my $html_ref = shift;
  };
    </pre> </dd> 
<dt>after</dt> 
<dd>This is an alias for &quot;after&quot;. <p>This hook runs after a request has been processed, but before the response is sent.</p> <p>It receives a Dancer::Response object, which it can modify if it needs to make changes to the response which is about to be sent.</p>  <pre>  hook after =&gt; sub {
    my $response = shift;
  };
    </pre> <p>This is equivalent to the deprecated</p>  <pre>  after sub {
    my $response = shift;
  };
    </pre> </dd> 
<dt>after_error_render</dt> 
<dd>This hook receives as argument a Dancer::Response object.  <pre>  hook after_error_render =&gt; sub {
    my $response = shift;
  };
    </pre> </dd> 
<dt>on_handler_exception</dt> 
<dd>This hook is called when an exception has been caught, at the handler level, just before creating and rendering Dancer::Error. This hook receives as argument a Dancer::Exception object.  <pre>  hook on_handler_exception =&gt; sub {
    my $exception = shift;
  };
    </pre> </dd> 
<dt>on_reset_state</dt> 
<dd>This hook is called when global state is reset to process a new request. It receives a boolean value that indicates whether the reset was called as part of a forwarded request.  <pre>  hook on_reset_state =&gt; sub {
    my $is_forward = shift;
  };
    </pre> </dd> 
<dt>on_route_exception</dt> 
<dd>This hook is called when an exception has been caught, at the route level, just before rethrowing it higher. This hook receives the exception as argument. It can be a Dancer::Exception, or a string, or whatever was used to &quot;die&quot;.  <pre>  hook on_route_exception =&gt; sub {
    my $exception = shift;
  };
    </pre> </dd>
</dl> <h3>info</h3>
<p>Logs a message of info level:</p>

<pre>    info &quot;This is a info message&quot;;
</pre>
<p>See Dancer::Logger for details on how to configure where log messages go.</p> <h3>layout</h3>
<p>This method is deprecated. Use &quot;set&quot;:</p>

<pre>    set layout =&gt; 'user';
</pre> <h3>logger</h3>
<p>Deprecated. Use &quot;&lt;set logger =&gt; 'console'&quot;&gt; to change current logger engine.</p> <h3>load</h3>
<p>Loads one or more perl scripts in the current application's namespace. Syntactic sugar around Perl's &quot;require&quot;:</p>

<pre>    load 'UserActions.pl', 'AdminActions.pl';
</pre> <h3>load_app</h3>
<p>Loads a Dancer package. This method sets the libdir to the current &quot;./lib&quot; directory:</p>

<pre>    # if we have lib/Webapp.pm, we can load it like:
    load_app 'Webapp';
    # or with options
    load_app 'Forum', prefix =&gt; '/forum', settings =&gt; {foo =&gt; 'bar'};
</pre>
<p>Note that the package loaded using load_app <b>must</b> import Dancer with the &quot;:syntax&quot; option.</p>
<p>To load multiple apps repeat load_app:</p>

<pre>    load_app 'one';
    load_app 'two';
</pre>
<p>The old way of loading multiple apps in one go (load_app 'one', 'two';) is deprecated.</p> <h3>mime</h3>
<p>Shortcut to access the instance object of Dancer::MIME. You should read the Dancer::MIME documentation for full details, but the most commonly-used methods are summarized below:</p>

<pre>    # set a new mime type
    mime-&gt;add_type( foo =&gt; 'text/foo' );
    # set a mime type alias
    mime-&gt;add_alias( f =&gt; 'foo' );
    # get mime type for an alias
    my $m = mime-&gt;for_name( 'f' );
    # get mime type for a file (based on extension)
    my $m = mime-&gt;for_file( &quot;foo.bar&quot; );
    # get current defined default mime type
    my $d = mime-&gt;default;
    # set the default mime type using config.yml
    # or using the set keyword
    set default_mime_type =&gt; 'text/plain';
</pre> <h3>params</h3>
<p><i>This method should be called from a route handler</i>. It's an alias for the Dancer::Request params accessor. In list context it returns a list of key/value pair of all defined parameters. In scalar context it returns a hash reference instead. Check &quot;param&quot; below to access quickly to a single parameter value.</p> <h3>param</h3>
<p><i>This method should be called from a route handler</i>. This method is an accessor to the parameters hash table.</p>

<pre>   post '/login' =&gt; sub {
       my $username = param &quot;user&quot;;
       my $password = param &quot;pass&quot;;
       # ...
   }
</pre> <h3>param_array</h3>
<p><i>This method should be called from a route handler</i>. Like <i>param</i>, but always returns the parameter value or values as a list. Returns the number of values in scalar context.</p>

<pre>    # if request is '/tickets?tag=open&amp;tag=closed&amp;order=desc'...
    get '/tickets' =&gt; sub {
        my @tags = param_array 'tag';  # ( 'open', 'closed' )
        my $tags = param 'tag';        # array ref
        my @order = param_array 'order';  # ( 'desc' )
        my $order = param 'order';        # 'desc'
    };
</pre> <h3>pass</h3>
<p><i>This method should be called from a route handler</i>. Tells Dancer to pass the processing of the request to the next matching route.</p>
<p><b>WARNING</b> : Issuing a pass immediately exits the current route, and performs the pass. Thus, any code after a pass is ignored until the end of the route. So it's not necessary any more to use &quot;return&quot; with pass.</p>

<pre>    get '/some/route' =&gt; sub {
        if (...) {
            # we want to let the next matching route handler process this one
            pass(...);
            # This code will be ignored
            do_stuff();
        }
    };
</pre> <h3>patch</h3>
<p>Defines a route for HTTP <b>PATCH</b> requests to the given URL:</p>

<pre>    patch '/resource' =&gt; sub { ... };
</pre>
<p>(&quot;PATCH&quot; is a relatively new and not-yet-common HTTP verb, which is intended to work as a &quot;partial-PUT&quot;, transferring just the changes; please see &lt;http://tools.ietf.org/html/rfc5789|RFC5789&gt; for further details.)</p>
<p>Please be aware that, if you run your app in standalone mode, &quot;PATCH&quot; requests will not reach your app unless you have a new version of HTTP::Server::Simple which accepts &quot;PATCH&quot; as a valid verb. The current version at time of writing, 0.44, does not. A pull request has been submitted to add this support, which you can find at:</p>
<p>&lt;https://github.com/bestpractical/http-server-simple/pull/1&gt;</p> <h3>path</h3>
<p>Concatenates multiple paths together, without worrying about the underlying operating system:</p>

<pre>    my $path = path(dirname($0), 'lib', 'File.pm');
</pre>
<p>It also normalizes (cleans) the path aesthetically. It does not verify the path exists.</p> <h3>post</h3>
<p>Defines a route for HTTP <b>POST</b> requests to the given URL:</p>

<pre>    post '/' =&gt; sub {
        return &quot;Hello world&quot;;
    }
</pre> <h3>prefix</h3>
<p>Defines a prefix for each route handler, like this:</p>

<pre>    prefix '/home';
</pre>
<p>From here, any route handler is defined to /home/*:</p>

<pre>    get '/page1' =&gt; sub {}; # will match '/home/page1'
</pre>
<p>You can unset the prefix value:</p>

<pre>    prefix undef;
    get '/page1' =&gt; sub {}; will match /page1
</pre>
<p>For a safer alternative you can use lexical prefix like this:</p>

<pre>    prefix '/home' =&gt; sub {
        ## Prefix is set to '/home' here
        get ...;
        get ...;
    };
    ## prefix reset to the previous version here
</pre>
<p>This makes it possible to nest prefixes:</p>

<pre>   prefix '/home' =&gt; sub {
       ## some routes
       
      prefix '/private' =&gt; sub {
         ## here we are under /home/private...
         ## some more routes
      };
      ## back to /home
   };
   ## back to the root
</pre>
<p><b>Notice:</b> once you have a prefix set, do not add a caret to the regex:</p>

<pre>    prefix '/foo';
    get qr{^/bar} =&gt; sub { ... } # BAD BAD BAD
    get qr{/bar}  =&gt; sub { ... } # Good!
</pre> <h3>del</h3>
<p>Defines a route for HTTP <b>DELETE</b> requests to the given URL:</p>

<pre>    del '/resource' =&gt; sub { ... };
</pre> <h3>options</h3>
<p>Defines a route for HTTP <b>OPTIONS</b> requests to the given URL:</p>

<pre>    options '/resource' =&gt; sub { ... };
</pre> <h3>put</h3>
<p>Defines a route for HTTP <b>PUT</b> requests to the given URL:</p>

<pre>    put '/resource' =&gt; sub { ... };
</pre> <h3>redirect</h3>
<p>Generates an HTTP redirect (302). You can either redirect to a completely different site or within the application:</p>

<pre>    get '/twitter', sub {
        redirect 'http://twitter.com/me';
    };
</pre>
<p>You can also force Dancer to return a specific 300-ish HTTP response code:</p>

<pre>    get '/old/:resource', sub {
        redirect '/new/'.params-&gt;{resource}, 301;
    };
</pre>
<p>It is important to note that issuing a redirect by itself does not exit and redirect immediately. Redirection is deferred until after the current route or filter has been processed. To exit and redirect immediately, use the return function, e.g.</p>

<pre>    get '/restricted', sub {
        return redirect '/login' if accessDenied();
        return 'Welcome to the restricted section';
    };
</pre> <h3>render_with_layout</h3>
<p>Allows a handler to provide plain HTML (or other content), but have it rendered within the layout still.</p>
<p>This method is <b>DEPRECATED</b>, and will be removed soon. Instead, you should be using the &quot;engine&quot; keyword:</p>

<pre>    get '/foo' =&gt; sub {
        # Do something which generates HTML directly (maybe using
        # HTML::Table::FromDatabase or something)
        my $content = ...;
        # get the template engine
        my $template_engine = engine 'template';
        # apply the layout (not the renderer), and return the result
        $template_engine-&gt;apply_layout($content)
    };
</pre>
<p>It works very similarly to &quot;template&quot; in that you can pass tokens to be used in the layout, and/or options to control the way the layout is rendered. For instance, to use a custom layout:</p>

<pre>    render_with_layout $content, {}, { layout =&gt; 'layoutname' };
</pre> <h3>request</h3>
<p>Returns a Dancer::Request object representing the current request.</p>
<p>See the Dancer::Request documentation for the methods you can call, for example:</p>

<pre>    request-&gt;referer;         # value of the HTTP referer header
    request-&gt;remote_address;  # user's IP address
    request-&gt;user_agent;      # User-Agent header value
</pre> <h3>send_error</h3>
<p>Returns an HTTP error. By default the HTTP code returned is 500:</p>

<pre>    get '/photo/:id' =&gt; sub {
        if (...) {
            send_error(&quot;Not allowed&quot;, 403);
        } else {
           # return content
        }
    }
</pre>
<p><b>WARNING</b> : Issuing a send_error immediately exits the current route, and perform the send_error. Thus, any code after a send_error is ignored, until the end of the route. So it's not necessary anymore to use &quot;return&quot; with send_error.</p>

<pre>    get '/some/route' =&gt; sub {
        if (...) {
            # we want to let the next matching route handler process this one
            send_error(..);
            # This code will be ignored
            do_stuff();
        }
    };
</pre> <h3>send_file</h3>
<p>Lets the current route handler send a file to the client. Note that the path of the file must be relative to the <b>public</b> directory unless you use the &quot;system_path&quot; option (see below).</p>

<pre>    get '/download/:file' =&gt; sub {
        send_file(params-&gt;{file});
    }
</pre>
<p><b>WARNING</b> : Issuing a send_file immediately exits the current route, and performs the send_file. Thus, any code after a send_file is ignored until the end of the route. So it's not necessary any more to use &quot;return&quot; with send_file.</p>

<pre>    get '/some/route' =&gt; sub {
        if (...) {
            # we want to let the next matching route handler process this one
            send_file(...);
            # This code will be ignored
            do_stuff();
        }
    };
</pre>
<p>Send file supports streaming possibility using PSGI streaming. The server should support it but normal streaming is supported on most, if not all.</p>

<pre>    get '/download/:file' =&gt; sub {
        send_file( params-&gt;{file}, streaming =&gt; 1 );
    }
</pre>
<p>You can control what happens using callbacks.</p>
<p>First, &quot;around_content&quot; allows you to get the writer object and the chunk of content read, and then decide what to do with each chunk:</p>

<pre>    get '/download/:file' =&gt; sub {
        send_file(
            params-&gt;{file},
            streaming =&gt; 1,
            callbacks =&gt; {
                around_content =&gt; sub {
                    my ( $writer, $chunk ) = @_;
                    $writer-&gt;write(&quot;* $chunk&quot;);
                },
            },
        );
    }
</pre>
<p>You can use &quot;around&quot; to all get all the content (whether a filehandle if it's a regular file or a full string if it's a scalar ref) and decide what to do with it:</p>

<pre>    get '/download/:file' =&gt; sub {
        send_file(
            params-&gt;{file},
            streaming =&gt; 1,
            callbacks =&gt; {
                around =&gt; sub {
                    my ( $writer, $content ) = @_;
                    # we know it's a text file, so we'll just stream
                    # line by line
                    while ( my $line = &lt;$content&gt; ) {
                        $writer-&gt;write($line);
                    }
                },
            },
        );
    }
</pre>
<p>Or you could use &quot;override&quot; to control the entire streaming callback request:</p>

<pre>    get '/download/:file' =&gt; sub {
        send_file(
            params-&gt;{file},
            streaming =&gt; 1,
            callbacks =&gt; {
                override =&gt; sub {
                    my ( $respond, $response ) = @_;
                    my $writer = $respond-&gt;( [ $newstatus, $newheaders ] );
                    $writer-&gt;write(&quot;some line&quot;);
                },
            },
        );
    }
</pre>
<p>You can also set the number of bytes that will be read at a time (default being 42K bytes) using &quot;bytes&quot;:</p>

<pre>    get '/download/:file' =&gt; sub {
        send_file(
            params-&gt;{file},
            streaming =&gt; 1,
            bytes     =&gt; 524288, # 512K
        );
    };
</pre>
<p>The content-type will be set depending on the current MIME types definition (see &quot;mime&quot; if you want to define your own).</p>
<p>If your filename does not have an extension, or you need to force a specific mime type, you can pass it to &quot;send_file&quot; as follows:</p>

<pre>    send_file(params-&gt;{file}, content_type =&gt; 'image/png');
</pre>
<p>Also, you can use your aliases or file extension names on &quot;content_type&quot;, like this:</p>

<pre>    send_file(params-&gt;{file}, content_type =&gt; 'png');
</pre>
<p>For files outside your <b>public</b> folder, you can use the &quot;system_path&quot; switch. Just bear in mind that its use needs caution as it can be dangerous.</p>

<pre>   send_file('/etc/passwd', system_path =&gt; 1);
</pre>
<p>If you have your data in a scalar variable, &quot;send_file&quot; can be useful as well. Pass a reference to that scalar, and &quot;send_file&quot; will behave as if there were a file with that contents:</p>

<pre>   send_file( \$data, content_type =&gt; 'image/png' );
</pre>
<p>Note that Dancer is unable to guess the content type from the data contents. Therefore you might need to set the &quot;content_type&quot; properly. For this kind of usage an attribute named &quot;filename&quot; can be useful. It is used as the Content-Disposition header, to hint the browser about the filename it should use.</p>

<pre>   send_file( \$data, content_type =&gt; 'image/png'
                             filename     =&gt; 'onion.png' );
</pre> <h3>set</h3>
<p>Defines a setting:</p>

<pre>    set something =&gt; 'value';
</pre>
<p>You can set more than one value at once:</p>

<pre>    set something =&gt; 'value', otherthing =&gt; 'othervalue';
</pre> <h3>setting</h3>
<p>Returns the value of a given setting:</p>

<pre>    setting('something'); # 'value'
</pre> <h3>set_cookie</h3>
<p>Creates or updates cookie values:</p>

<pre>    get '/some_action' =&gt; sub {
        set_cookie name =&gt; 'value',
                   expires =&gt; (time + 3600),
                   domain  =&gt; '.foo.com';
    };
</pre>
<p>In the example above, only 'name' and 'value' are mandatory.</p>
<p>You can also store more complex structure in your cookies:</p>

<pre>    get '/some_auth' =&gt; sub {
        set_cookie oauth =&gt; {
            token        =&gt; $twitter-&gt;request_token,
            token_secret =&gt; $twitter-&gt;secret_token,
            ...
        };
    };
</pre>
<p>You can't store more complex structure than this. All keys in the HashRef should be Scalars; storing references will not work.</p>
<p>See Dancer::Cookie for further options when creating your cookie.</p>
<p>Note that this method will be eventually deprecated in favor of the new &quot;cookie&quot; method.</p> <h3>session</h3>
<p>Provides access to all data stored in the user's session (if any).</p>
<p>It can also be used as a setter to store data in the session:</p>

<pre>    # getter example
    get '/user' =&gt; sub {
        if (session('user')) {
            return &quot;Hello, &quot;.session('user')-&gt;name;
        }
    };
    # setter example
    post '/user/login' =&gt; sub {
        ...
        if ($logged_in) {
            session user =&gt; $user;
        }
        ...
    };
</pre>
<p>You may also need to clear a session:</p>

<pre>    # destroy session
    get '/logout' =&gt; sub {
        ...
        session-&gt;destroy;
        ...
    };
</pre>
<p>If you need to fetch the session ID being used for any reason:</p>

<pre>    my $id = session-&gt;id;
</pre>
<p>In order to be able to use sessions, first you need to enable session support in one of the configuration files. A quick way to do it is to add</p>

<pre>    session: &quot;YAML&quot;
</pre>
<p>to config.yml.</p>
<p>For more details, see Dancer::Session.</p> <h3>splat</h3>
<p>Returns the list of captures made from a route handler with a route pattern which includes wildcards:</p>

<pre>    get '/file/*.*' =&gt; sub {
        my ($file, $extension) = splat;
        ...
    };
</pre>
<p>There is also the extensive splat (A.K.A. &quot;megasplat&quot;), which allows extensive greedier matching, available using two asterisks. The additional path is broken down and returned as an ArrayRef:</p>

<pre>    get '/entry/*/tags/**' =&gt; sub {
        my ( $entry_id, $tags ) = splat;
        my @tags = @{$tags};
    };
</pre>
<p>This helps with chained actions:</p>

<pre>    get '/team/*/**' =&gt; sub {
        my ($team) = splat;
        var team =&gt; $team;
        pass;
    };
    prefix '/team/*';
    get '/player/*' =&gt; sub {
        my ($player) = splat;
        # etc...
    };
    get '/score' =&gt; sub {
        return score_for( vars-&gt;{'team'} );
    };
</pre> <h3>start</h3>
<p>Starts the application or the standalone server (depending on the deployment choices).</p>
<p>This keyword should be called at the very end of the script, once all routes are defined. At this point, Dancer takes over control.</p> <h3>status</h3>
<p>Changes the status code provided by an action. By default, an action will produce an &quot;HTTP 200 OK&quot; status code, meaning everything is OK:</p>

<pre>    get '/download/:file' =&gt; {
        if (! -f params-&gt;{file}) {
            status 'not_found';
            return &quot;File does not exist, unable to download&quot;;
        }
        # serving the file...
    };
</pre>
<p>In that example Dancer will notice that the status has changed, and will render the response accordingly.</p>
<p>The status keyword receives either a numeric status code or its name in lower case, with underscores as a separator for blanks. See the list in &quot;HTTP CODES&quot; in Dancer::HTTP.</p> <h3>template</h3>
<p>Returns the response of processing the given template with the given parameters (and optional settings), wrapping it in the default or specified layout too, if layouts are in use.</p>
<p>An example of a route handler which returns the result of using template to build a response with the current template engine:</p>

<pre>    get '/' =&gt; sub {
        ...
        return template 'some_view', { token =&gt; 'value'};
    };
</pre>
<p>Note that &quot;template&quot; simply returns the content, so when you use it in a route handler, if execution of the route handler should stop at that point, make sure you use 'return' to ensure your route handler returns the content.</p>
<p>Since template just returns the result of rendering the template, you can also use it to perform other templating tasks, e.g. generating emails:</p>

<pre>    post '/some/route' =&gt; sub {
        if (...) {
            email {
                to      =&gt; 'someone@example.com',
                from    =&gt; 'foo@example.com',
                subject =&gt; 'Hello there',
                msg     =&gt; template('emails/foo', { name =&gt; params-&gt;{name} }),
            };
            return template 'message_sent';
        } else {
            return template 'error';
        }
    };
</pre>
<p>Compatibility notice: &quot;template&quot; was changed in version 1.3090 to immediately interrupt execution of a route handler and return the content, as it's typically used at the end of a route handler to return content. However, this caused issues for some people who were using &quot;template&quot; to generate emails etc, rather than accessing the template engine directly, so this change has been reverted in 1.3091.</p>
<p>The first parameter should be a template available in the views directory, the second one (optional) is a HashRef of tokens to interpolate, and the third (again optional) is a HashRef of options.</p>
<p>For example, to disable the layout for a specific request:</p>

<pre>    get '/' =&gt; sub {
        template 'index', {}, { layout =&gt; undef };
    };
</pre>
<p>Or to request a specific layout, of course:</p>

<pre>    get '/user' =&gt; sub {
        template 'user', {}, { layout =&gt; 'user' };
    };
</pre>
<p>Some tokens are automatically added to your template (&quot;perl_version&quot;, &quot;dancer_version&quot;, &quot;settings&quot;, &quot;request&quot;, &quot;params&quot;, &quot;vars&quot; and, if you have sessions enabled, &quot;session&quot;). Check Dancer::Template::Abstract for further details.</p> <h3>to_dumper ($structure)</h3>
<p>Serializes a structure with Data::Dumper.</p> <h3>to_json ($structure, \%options)</h3>
<p>Serializes a structure to JSON. Can receive optional arguments. Thoses arguments are valid JSON arguments to change the behaviour of the default &quot;JSON::to_json&quot; function.</p>
<p>Compatibility notice: &quot;to_json&quot; changed in 1.3002 to take a hashref as options, instead of a hash.</p> <h3>to_yaml ($structure)</h3>
<p>Serializes a structure to YAML.</p> <h3>to_xml ($structure, %options)</h3>
<p>Serializes a structure to XML. Can receive optional arguments. Thoses arguments are valid XML::Simple arguments to change the behaviour of the default &quot;XML::Simple::XMLout&quot; function.</p> <h3>true</h3>
<p>Constant that returns a true value (1).</p> <h3>upload</h3>
<p>Provides access to file uploads. Any uploaded file is accessible as a Dancer::Request::Upload object. You can access all parsed uploads via:</p>

<pre>    post '/some/route' =&gt; sub {
        my $file = upload('file_input_foo');
        # file is a Dancer::Request::Upload object
    };
</pre>
<p>If you named multiple inputs of type &quot;file&quot; with the same name, the upload keyword will return an Array of Dancer::Request::Upload objects:</p>

<pre>    post '/some/route' =&gt; sub {
        my ($file1, $file2) = upload('files_input');
        # $file1 and $file2 are Dancer::Request::Upload objects
    };
</pre>
<p>You can also access the raw HashRef of parsed uploads via the current request object:</p>

<pre>    post '/some/route' =&gt; sub {
        my $all_uploads = request-&gt;uploads;
        # $all_uploads-&gt;{'file_input_foo'} is a Dancer::Request::Upload object
        # $all_uploads-&gt;{'files_input'} is an ArrayRef of Dancer::Request::Upload objects
    };
</pre>
<p>Note that you can also access the filename of the upload received via the params keyword:</p>

<pre>    post '/some/route' =&gt; sub {
        # params-&gt;{'files_input'} is the filename of the file uploaded
    };
</pre>
<p>See Dancer::Request::Upload for details about the interface provided.</p> <h3>uri_for</h3>
<p>Returns a fully-qualified URI for the given path:</p>

<pre>    get '/' =&gt; sub {
        redirect uri_for('/path');
        # can be something like: http://localhost:3000/path
    };
</pre>
<p>Querystring parameters can be provided by passing a hashref as a second param, and URL-encoding can be disabled via a third parameter:</p>

<pre>    uri_for('/path', { foo =&gt; 'bar' }, 1);
    # would return e.g. http://localhost:3000/path?foo=bar
</pre> <h3>captures</h3>
<p>Returns a reference to a copy of &quot;%+&quot;, if there are named captures in the route Regexp.</p>
<p>Named captures are a feature of Perl 5.10, and are not supported in earlier versions:</p>

<pre>    get qr{
        / (?&lt;object&gt; user   | ticket | comment )
        / (?&lt;action&gt; delete | find )
        / (?&lt;id&gt; \d+ )
        /?$
    }x
    , sub {
        my $value_for = captures;
        &quot;i don't want to $$value_for{action} the $$value_for{object} $$value_for{id} !&quot;
    };
</pre> <h3>var</h3>
<p>Provides an accessor for variables shared between filters and route handlers. Given a key/value pair, it sets a variable:</p>

<pre>    hook before sub {
        var foo =&gt; 42;
    };
</pre>
<p>Later, route handlers and other filters will be able to read that variable:</p>

<pre>    get '/path' =&gt; sub {
        my $foo = var 'foo';
        ...
    };
</pre> <h3>vars</h3>
<p>Returns the HashRef of all shared variables set during the filter/route chain with the &quot;var&quot; keyword:</p>

<pre>    get '/path' =&gt; sub {
        if (vars-&gt;{foo} eq 42) {
            ...
        }
    };
</pre> <h3>warning</h3>
<p>Logs a warning message through the current logger engine:</p>

<pre>    warning &quot;This is a warning&quot;;
</pre>
<p>See Dancer::Logger for details on how to configure where log messages go.</p> <h2>AUTHOR</h2>
<p>This module has been written by Alexis Sukrieh &lt;sukria@cpan.org&gt; and others, see the AUTHORS file that comes with this distribution for details.</p> <h2>SOURCE CODE</h2>
<p>The source code for this module is hosted on GitHub &lt;https://github.com/PerlDancer/Dancer&gt;. Feel free to fork the repository and submit pull requests! (See Dancer::Development for details on how to contribute).</p>
<p>Also, why not watch the repo &lt;https://github.com/PerlDancer/Dancer/toggle_watch&gt; to keep up to date with the latest upcoming changes?</p> <h2>GETTING HELP / CONTRIBUTING</h2>
<p>The Dancer development team can be found on #dancer on irc.perl.org: &lt;irc://irc.perl.org/dancer&gt;</p>
<p>If you don't have an IRC client installed/configured, there is a simple web chat client at &lt;http://www.perldancer.org/irc&gt; for you.</p>
<p>There is also a Dancer users mailing list available. Subscribe at:</p>
<p>&lt;http://lists.preshweb.co.uk/mailman/listinfo/dancer-users&gt;</p>
<p>If you'd like to contribute to the Dancer project, please see &lt;http://www.perldancer.org/contribute&gt; for all the ways you can help!</p> <h2>DEPENDENCIES</h2>
<p>The following modules are mandatory (Dancer cannot run without them):</p>
<dl> 
<dt>HTTP::Server::Simple::PSGI</dt> 
 
<dt>HTTP::Tiny</dt> 
 
<dt>MIME::Types</dt> 
 
<dt>URI</dt> 

</dl>
<p>The following modules are optional:</p>
<dl> 
<dt>JSON : needed to use JSON serializer</dt> 
 
<dt>Plack : in order to use PSGI</dt> 
 
<dt>Template : in order to use TT for rendering views</dt> 
 
<dt>XML::Simple and &lt;XML:SAX&gt; or &lt;XML:Parser&gt; for XML serialization</dt> 
 
<dt>YAML : needed for configuration file support</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Main Dancer web site: &lt;http://perldancer.org/&gt;.</p>
<p>The concept behind this module comes from the Sinatra ruby project, see &lt;http://www.sinatrarb.com/&gt; for details.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
