---
title: "Dancer::Introduction(3)"
name: "dancer-introduction"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-introduction/"
description: "Dancer::Introduction – A gentle introduction to Dancer"
---

<p>Dancer::Introduction – A gentle introduction to Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>Dancer is a free and open source micro web application framework written in Perl.</p> <h2>INSTALL</h2>
<p>Installation of Dancer is simple:</p>

<pre>    perl -MCPAN -e 'install Dancer'
</pre>
<p>Thanks to the magic of cpanminus, if you do not have CPAN.pm configured, or just want a quickfire way to get running, the following should work, at least on Unix-like systems:</p>

<pre>    wget -O - http://cpanmin.us | sudo perl - Dancer
</pre>
<p>(If you don't have root access, omit the 'sudo', and cpanminus will install Dancer and prereqs into &quot;~/perl5&quot;.)</p> <h2>SETUP</h2>
<p>Create a web application using the dancer script:</p>

<pre>    dancer -a MyApp
</pre>
<p>Run the web application:</p>

<pre>    cd MyApp
    bin/app.pl
</pre>
<p>You can read the output of &quot;bin/app.pl --help&quot; to change any settings such as the port number.</p>
<p>View the web application at:</p>

<pre>    http://localhost:3000
</pre> <h2>USAGE</h2>
<p>When Dancer is imported to a script, that script becomes a webapp, and at this point, all the script has to do is declare a list of <b>routes</b>. A route handler is composed by an HTTP method, a path pattern and a code block. &quot;strict&quot; and &quot;warnings&quot; pragmas are also imported with Dancer.</p>
<p>The code block given to the route handler has to return a string which will be used as the content to render to the client.</p>
<p>Routes are defined for a given HTTP method. For each method supported, a keyword is exported by the module.</p>
<p>The following is an example of a route definition. The route is defined for the method 'get', so only GET requests will be honoured by that route:</p>

<pre>    get '/hello/:name' =&gt; sub {
        # do something
        return &quot;Hello &quot;.param('name');
    };
</pre> <h3>HTTP METHODS</h3>
<p>Here are some of the standard HTTP methods which you can use to define your route handlers.</p>
<dl> 
<dt><b>GET</b></dt> 
<dd>The GET method retrieves information (when defining a route handler for the GET method, Dancer automatically defines a route handler for the HEAD method, in order to honour HEAD requests for each of your GET route handlers). To define a GET action, use the <b>get</b> keyword.</dd> 
<dt><b>POST</b></dt> 
<dd>The POST method is used to create a resource on the server. To define a POST action, use the <b>post</b> keyword.</dd> 
<dt><b>PUT</b></dt> 
<dd>The PUT method is used to update an existing resource. To define a PUT action, use the <b>put</b> keyword.</dd> 
<dt><b>DELETE</b></dt> 
<dd>The DELETE method requests that the origin server delete the resource identified by the Request-URI. To define a DELETE action, use the <b>del</b> keyword.</dd>
</dl>
<p>To define a route for multiple methods you can also use the special keyword <b>any</b>. This example illustrates how to define a route for both GET and POST methods:</p>

<pre>    any ['get', 'post'] =&gt; '/myaction' =&gt; sub {
        # code
    };
</pre>
<p>Or even, a route handler that would match any HTTP methods:</p>

<pre>    any '/myaction' =&gt; sub {
        # code
    };
</pre> <h3>ROUTE HANDLERS</h3>
<p>The route action is the code reference declared. It can access parameters through the `params' keyword, which returns a hashref. This hashref is a merge of the route pattern matches and the request params.</p>
<p>You can have more details about how params are built and how to access them in the Dancer::Request documentation.</p> <h3>NAMED MATCHING</h3>
<p>A route pattern can contain one or more tokens (a word prefixed with ':'). Each token found in a route pattern is used as a named-pattern match. Any match will be set in the params hashref.</p>

<pre>    get '/hello/:name' =&gt; sub {
        &quot;Hey &quot;.param('name').&quot;, welcome here!&quot;;
    };
</pre>
<p>Tokens can be optional, for example:</p>

<pre>    get '/hello/:name?' =&gt; sub {
        &quot;Hello there &quot; . (param('name') || &quot;whoever you are!&quot;);
    };
</pre> <h3>WILDCARDS MATCHING</h3>
<p>A route can contain a wildcard (represented by a '*'). Each wildcard match will be returned in an arrayref, accessible via the `splat' keyword.</p>

<pre>    get '/download/*.*' =&gt; sub {
        my ($file, $ext) = splat;
        # do something with $file.$ext here
    };
</pre> <h3>REGULAR EXPRESSION MATCHING</h3>
<p>A route can be defined with a Perl regular expression.</p>
<p>In order to tell Dancer to consider the route as a real regexp, the route must be defined explicitly with &quot;qr{}&quot;, like the following:</p>

<pre>    get qr{/hello/([\w]+)} =&gt; sub {
        my ($name) = splat;
        return &quot;Hello $name&quot;;
    };
</pre> <h3>CONDITIONAL MATCHING</h3>
<p>Routes may include some matching conditions (on the useragent and the hostname at the moment):</p>

<pre>    get '/foo', {agent =&gt; 'Songbird (\d\.\d)[\d\/]*?'} =&gt; sub {
      'foo method for songbird'
    }
    get '/foo' =&gt; sub {
      'all browsers except songbird'
    }
</pre> <h3>PREFIX</h3>
<p>A prefix can be defined for each route handler, like this:</p>

<pre>    prefix '/home';
</pre>
<p>From here, any route handler is defined to /home/*</p>

<pre>    get '/page1' =&gt; sub {}; # will match '/home/page1'
</pre>
<p>You can unset the prefix value</p>

<pre>    prefix '/'; # or: prefix undef;
    get '/page1' =&gt; sub {}; # will match '/page1'
</pre>
<p>Alternatively, to prevent you from ever forgetting to undef the prefix, you can use lexical prefix like this:</p>

<pre>    prefix '/home' =&gt; sub {
      get '/page1' =&gt; sub {}; # will match '/home/page1'
    }; ## prefix reset to previous value on exit
    
    get '/page1' =&gt; sub {}; # will match '/page1'
</pre> <h2>ACTION SKIPPING</h2>
<p>An action can choose not to serve the current request and ask Dancer to process the request with the next matching route.</p>
<p>This is done with the <b>pass</b> keyword, like in the following example</p>

<pre>    get '/say/:word' =&gt; sub {
        return pass if (params-&gt;{word} =~ /^\d+$/);
        &quot;I say a word: &quot;.params-&gt;{word};
    };
    get '/say/:number' =&gt; sub {
        &quot;I say a number: &quot;.params-&gt;{number};
    };
</pre> <h3>DEFAULT ERROR PAGES</h3>
<p>When an error is rendered (the action responded with a status code different than 200), Dancer first looks in the public directory for an HTML file matching the error code (eg: 500.html or 404.html).</p>
<p>If such a file exists, it's used to render the error, otherwise, a default error page will be rendered on the fly.</p> <h3>EXECUTION ERRORS</h3>
<p>When an error occurs during the route execution, Dancer will render an error page with the HTTP status code 500.</p>
<p>It's possible either to display the content of the error message or to hide it with a generic error page.</p>
<p>This is a choice left to the end-user and can be set with the <b>show_errors</b> setting.</p>
<p>Note that you can also choose to consider all warnings in your route handlers as errors when the setting <b>warnings</b> is set to 1.</p> <h2>HOOKS</h2> <h3>Before hooks</h3>
<p>Before hooks are evaluated before each request within the context of the request and can modify the request and response. It's possible to define variables which will be accessible in the action blocks with the keyword 'var'.</p>

<pre>    hook 'before' =&gt; sub {
        var note =&gt; 'Hi there';
        request-&gt;path_info('/foo/oversee')
    };
    get '/foo/*' =&gt; sub {
        my ($match) = splat; # 'oversee';
        vars-&gt;{note}; # 'Hi there'
    };
</pre>
<p>For another example, this can be used along with session support to easily give non-logged-in users a login page:</p>

<pre>    hook 'before' =&gt; sub {
        if (!session('user') &amp;&amp; request-&gt;path_info !~ m{^/login}) {
            # Pass the original path requested along to the handler:
            var requested_path =&gt; request-&gt;path_info;
            request-&gt;path_info('/login');
        }
    };
</pre>
<p>The request keyword returns the current Dancer::Request object representing the incoming request. See the documentation of the Dancer::Request module for details.</p> <h3>After hooks</h3>
<p>&quot;after&quot; hooks are evaluated after the response has been built by a route handler, and can alter the response itself, just before it's sent to the client.</p>
<p>The hook is given the response object as its first argument:</p>

<pre>    hook 'after' =&gt; sub {
        my $response = shift;
        $response-&gt;{content} = 'after hook got here!';
    };
</pre> <h3>Before template hook</h3>
<p>&quot;before_template_render&quot; hooks are called whenever a template is going to be processed, they are passed the tokens hash which they can alter.</p>

<pre>    hook 'before_template_render' =&gt; sub {
        my $tokens = shift;
        $tokens-&gt;{foo} = 'bar';
    };
</pre>
<p>The tokens hash will then be passed to the template with all the modifications performed by the hook. This is a good way to setup some global vars you like to have in all your templates, like the name of the user logged in or a section name.</p> <h2>CONFIGURATION AND ENVIRONMENTS</h2>
<p>Configuring a Dancer application can be done in many ways. The easiest one (and maybe the dirtiest) is to put all your settings statements at the top of your script, before calling the <b>dance()</b> method.</p>
<p>Other ways are possible, you can write all your setting calls in the file `appdir/config.yml'. For this, you must have installed the YAML module, and of course, write the conffile in YAML.</p>
<p>That's better than the first option, but it's still not perfect as you can't switch easily from an environment to another without rewriting the config.yml file.</p>
<p>The better way is to have one config.yml file with default global settings, like the following:</p>

<pre>    # appdir/config.yml
    logger: 'file'
    layout: 'main'
</pre>
<p>And then write as many environment files as you like in appdir/environments. That way, the appropriate environment config file will be loaded according to the running environment (if none is specified, it will be 'development').</p>
<p>Note that you can change the running environment using the --environment command line switch.</p>
<p>Typically, you'll want to set the following values in a development config file:</p>

<pre>    # appdir/environments/development.yml
    log: 'debug'
    startup_info: 1
    show_errors:  1
</pre>
<p>And in a production one:</p>

<pre>    # appdir/environments/production.yml
    log: 'warning'
    startup_info: 0
    show_errors:  0
</pre> <h3>load</h3>
<p>You can use the load method to include additional routes into your application:</p>

<pre>    get '/go/:value', sub {
        # foo
    };
    load 'more_routes.pl';
    # then, in the file more_routes.pl:
    get '/yes', sub {
        'orly?';
    };
</pre>
<p><b>load</b> is just a wrapper for <b>require</b>, but you can also specify a list of routes files:</p>

<pre>    load 'login_routes.pl', 'session_routes.pl', 'misc_routes.pl';
</pre> <h3>Accessing configuration data</h3>
<p>A Dancer application can access the information from its config file easily with the config keyword:</p>

<pre>    get '/appname' =&gt; sub {
        return &quot;This is &quot; . config-&gt;{appname};
    };
</pre> <h2>Importing just the syntax</h2>
<p>If you want to use more complex file hierarchies, you can import just the syntax of Dancer.</p>

<pre>    package App;
    use Dancer;            # App may contain generic routes
    use App::User::Routes; # user-related routes
</pre>
<p>Then in App/User/Routes.pm:</p>

<pre>    use Dancer ':syntax';
    get '/user/view/:id' =&gt; sub {
        ...
    };
</pre> <h2>LOGGING</h2>
<p>It's possible to log messages sent by the application. In the current version, only one method is possible for logging messages but future releases may add additional logging methods, for instance logging to syslog.</p>
<p>In order to enable the logging system for your application, you first have to start the logger engine in your config.yml</p>

<pre>    logger: 'file'
</pre>
<p>Then you can choose which kind of messages you want to actually log:</p>

<pre>    log: 'debug'     # will log debug, warning, error and info messages
    log: 'info'      # will log info, warning and error messages
    log: 'warning'   # will log warning and error messages
    log: 'error'     # will log error messages
</pre>
<p>A directory appdir/logs will be created and will host one logfile per environment. The log message contains the time it was written, the PID of the current process, the message and the caller information (file and line).</p>
<p>To log messages, use the debug, info, warning and error functions. For instance:</p>

<pre>    debug &quot;This is a debug message&quot;;
</pre>  <h2>VIEWS</h2>
<p>It's possible to render the action's content with a template; this is called a view. The `appdir/views' directory is the place where views are located.</p>
<p>You can change this location by changing the setting 'views', for instance if your templates are located in the 'templates' directory, do the following:</p>

<pre>    set views =&gt; path(dirname(__FILE__), 'templates');
</pre>
<p>By default, the internal template engine is used (Dancer::Template::Simple) but you may want to upgrade to Template::Toolkit. If you do so, you have to enable this engine in your settings as explained in Dancer::Template::TemplateToolkit. If you do so, you'll also have to import the Template module in your application code. Note that Dancer configures the Template::Toolkit engine to use &lt;% %&gt; brackets instead of its default [% %] brackets, although you can change this in your config file.</p>
<p>All views must have a '.tt' extension. This may change in the future.</p>
<p>In order to render a view, just call the 'template' keyword at the end of the action by giving the view name and the HASHREF of tokens to interpolate in the view (note that the request, session and route params are automatically accessible in the view, named request, session and params):</p>

<pre>    use Dancer;
    use Template;
    get '/hello/:name' =&gt; sub {
        template 'hello' =&gt; { number =&gt; 42 };
    };
</pre>
<p>And the appdir/views/hello.tt view can contain the following code:</p>

<pre>   &lt;html&gt;
    &lt;head&gt;&lt;/head&gt;
    &lt;body&gt;
        &lt;h1&gt;Hello &lt;% params.name %&gt;&lt;/h1&gt;
        &lt;p&gt;Your lucky number is &lt;% number %&gt;&lt;/p&gt;
        &lt;p&gt;You are using &lt;% request.user_agent %&gt;&lt;/p&gt;
        &lt;% IF session.user %&gt;
            &lt;p&gt;You're logged in as &lt;% session.user %&gt;&lt;/p&gt;
        &lt;% END %&gt;
    &lt;/body&gt;
   &lt;/html&gt;
</pre> <h3>LAYOUTS</h3>
<p>A layout is a special view, located in the 'layouts' directory (inside the views directory) which must have a token named `content'. That token marks the place where to render the action view. This lets you define a global layout for your actions. Any tokens that you defined when you called the 'template' keyword are available in the layouts, as well as the standard session, request, and params tokens. This allows you to insert per-page content into the HTML boilerplate, such as page titles, current-page tags for navigation, etc.</p>
<p>Here is an example of a layout: views/layouts/main.tt:</p>

<pre>    &lt;html&gt;
        &lt;head&gt;&lt;% page_title %&gt;&lt;/head&gt;
        &lt;body&gt;
        &lt;div id=&quot;header&quot;&gt;
        ...
        &lt;/div&gt;
        &lt;div id=&quot;content&quot;&gt;
        &lt;% content %&gt;
        &lt;/div&gt;
        &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>This layout can be used like the following:</p>

<pre>    use Dancer;
    set layout =&gt; 'main';
    get '/' =&gt; sub {
        template 'index' =&gt; { page_title =&gt; &quot;Your website Homepage&quot; };
    };
</pre>
<p>Of course, if a layout is set, it can also be disabled for a specific action, like the following:</p>

<pre>    use Dancer;
    set layout =&gt; 'main';
    get '/nolayout' =&gt; sub {
        template 'some_ajax_view',
            { tokens_var =&gt; &quot;42&quot; },
            { layout =&gt; 0 };
    };
</pre> <h2>STATIC FILES</h2> <h3>STATIC DIRECTORY</h3>
<p>Static files are served from the ./public directory. You can specify a different location by setting the 'public' option:</p>

<pre>    set public =&gt; path(dirname(__FILE__), 'static');
</pre>
<p>Note that the public directory name is not included in the URL. A file ./public/css/style.css is made available as example.com/css/style.css.</p> <h3>STATIC FILE FROM A ROUTE HANDLER</h3>
<p>It's possible for a route handler to send a static file, as follows:</p>

<pre>    get '/download/*' =&gt; sub {
        my $params = shift;
        my ($file) = @{ $params-&gt;{splat} };
        send_file $file;
    };
</pre>
<p>Or even if you want your index page to be a plain old index.html file, just do:</p>

<pre>    get '/' =&gt; sub {
        send_file '/index.html'
    };
</pre> <h2>SETTINGS</h2>
<p>It's possible to change quite every parameter of the application via the settings mechanism.</p>
<p>A setting is key/value pair assigned by the keyword <b>set</b>:</p>

<pre>    set setting_name =&gt; 'setting_value';
</pre>
<p>More usefully, settings can be defined in a YAML configuration file. Environment-specific settings can also be defined in environment-specific files (for instance, you might want extra logging in development). See the cookbook for examples.</p>
<p>See Dancer::Config for complete details about supported settings.</p> <h2>SERIALIZERS</h2>
<p>When writing a webservice, data serialization/deserialization is a common issue to deal with. Dancer can automatically handle that for you, via a serializer.</p>
<p>When setting up a serializer, a new behaviour is authorized for any route handler you define: any response that is a reference will be rendered as a serialized string, via the current serializer.</p>
<p>Here is an example of a route handler that will return a HashRef</p>

<pre>    use Dancer;
    set serializer =&gt; 'JSON';
    get '/user/:id/' =&gt; sub {
        { foo =&gt; 42,
          number =&gt; 100234,
          list =&gt; [qw(one two three)],
        }
    };
</pre>
<p>As soon as the content is a reference - and a serializer is set, which is not the case by default - Dancer renders the response via the current serializer.</p>
<p>Hence, with the JSON serializer set, the route handler above would result in a content like the following:</p>

<pre>    {&quot;number&quot;:100234,&quot;foo&quot;:42,&quot;list&quot;:[&quot;one&quot;,&quot;two&quot;,&quot;three&quot;]}
</pre>
<p>The following serializers are available, be aware they dynamically depend on Perl modules you may not have on your system.</p>
<dl> 
<dt><b>JSON</b></dt> 
<dd>requires JSON</dd> 
<dt><b>YAML</b></dt> 
<dd>requires YAML</dd> 
<dt><b>XML</b></dt> 
<dd>requires XML::Simple</dd> 
<dt><b>Mutable</b></dt> 
<dd>will try to find the appropriate serializer using the <b>Content-Type</b> and <b>Accept-type</b> header of the request.</dd>
</dl> <h2>EXAMPLE</h2>
<p>This is a possible webapp created with Dancer:</p>

<pre>    #!/usr/bin/perl
    # make this script a webapp
    use Dancer;
    # declare routes/actions
    get '/' =&gt; sub {
        &quot;Hello World&quot;;
    };
    get '/hello/:name' =&gt; sub {
        &quot;Hello &quot;.param('name');
    };
    # run the webserver
    Dancer-&gt;dance;
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
