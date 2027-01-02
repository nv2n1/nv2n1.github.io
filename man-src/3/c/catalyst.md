---
title: "Catalyst(3)"
name: "catalyst"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst/"
description: "Catalyst – The Elegant MVC Web Application Framework"
---

<p>Catalyst – The Elegant MVC Web Application Framework</p> <h2>SYNOPSIS</h2>
<p>See the Catalyst::Manual distribution for comprehensive documentation and tutorials.</p><pre><code>    # Install Catalyst::Devel for helpers and other development tools
    # use the helper to create a new application
    catalyst.pl MyApp
    # add models, views, controllers
    script/myapp_create.pl model MyDatabase DBIC::Schema create=static dbi:SQLite:/path/to/db
    script/myapp_create.pl view MyTemplate TT
    script/myapp_create.pl controller Search
    # built in testserver -- use -r to restart automatically on changes
    # --help to see all available options
    script/myapp_server.pl
    # command line testing interface
    script/myapp_test.pl /yada
    ### in lib/MyApp.pm
    use Catalyst qw/-Debug/; # include plugins here as well
    ### In lib/MyApp/Controller/Root.pm (autocreated)
    sub foo : Chained('/') Args() { # called for /foo, /foo/1, /foo/1/2, etc.
        my ( $self, $c, @args ) = @_; # args are qw/1 2/ for /foo/1/2
        $c-&gt;stash-&gt;{template} = 'foo.tt'; # set the template
        # lookup something from db -- stash vars are passed to TT
        $c-&gt;stash-&gt;{data} =
          $c-&gt;model('Database::Foo')-&gt;search( { country =&gt; $args[0] } );
        if ( $c-&gt;req-&gt;params-&gt;{bar} ) { # access GET or POST parameters
            $c-&gt;forward( 'bar' ); # process another action
            # do something else after forward returns
        }
    }
    # The foo.tt TT template can use the stash data from the database
    [% WHILE (item = data.next) %]
        [% item.foo %]
    [% END %]
    # called for /bar/of/soap, /bar/of/soap/10, etc.
    sub bar : Chained('/') PathPart('/bar/of/soap') Args() { ... }
    # called after all actions are finished
    sub end : Action {
        my ( $self, $c ) = @_;
        if ( scalar @{ $c-&gt;error } ) { ... } # handle errors
        return if $c-&gt;res-&gt;body; # already have a response
        $c-&gt;forward( 'MyApp::View::TT' ); # render template
    }</code></pre><p>See Catalyst::Manual::Intro for additional information.</p><h2>DESCRIPTION</h2>
<p>Catalyst is a modern framework for making web applications without the pain usually associated with this process. This document is a reference to the main Catalyst application. If you are a new user, we suggest you start with Catalyst::Manual::Tutorial or Catalyst::Manual::Intro.</p>
<p>See Catalyst::Manual for more documentation.</p>
<p>Catalyst plugins can be loaded by naming them as arguments to the &quot;use Catalyst&quot; statement. Omit the &quot;Catalyst::Plugin::&quot; prefix from the plugin name, i.e., &quot;Catalyst::Plugin::My::Module&quot; becomes &quot;My::Module&quot;.</p>

<pre>    use Catalyst qw/My::Module/;
</pre>
<p>If your plugin starts with a name other than &quot;Catalyst::Plugin::&quot;, you can fully qualify the name by using a unary plus:</p>

<pre>    use Catalyst qw/
        My::Module
        +Fully::Qualified::Plugin::Name
    /;
</pre>
<p>Special flags like &quot;-Debug&quot; can also be specified as arguments when Catalyst is loaded:</p>

<pre>    use Catalyst qw/-Debug My::Module/;
</pre>
<p>The position of plugins and flags in the chain is important, because they are loaded in the order in which they appear.</p>
<p>The following flags are supported:</p> <h3>-Debug</h3>
<p>Enables debug output. You can also force this setting from the system environment with CATALYST_DEBUG or &lt;MYAPP&gt;_DEBUG. The environment settings override the application, with &lt;MYAPP&gt;_DEBUG having the highest priority.</p>
<p>This sets the log level to 'debug' and enables full debug output on the error screen. If you only want the latter, see &quot;$c-&gt;debug&quot;.</p> <h3>-Home</h3>
<p>Forces Catalyst to use a specific home directory, e.g.:</p>

<pre>    use Catalyst qw[-Home=/usr/mst];
</pre>
<p>This can also be done in the shell environment by setting either the &quot;CATALYST_HOME&quot; environment variable or &quot;MYAPP_HOME&quot;; where &quot;MYAPP&quot; is replaced with the uppercased name of your application, any &quot;::&quot; in the name will be replaced with underscores, e.g. MyApp::Web should use MYAPP_WEB_HOME. If both variables are set, the MYAPP_HOME one will be used.</p>
<p>If none of these are set, Catalyst will attempt to automatically detect the home directory. If you are working in a development environment, Catalyst will try and find the directory containing either Makefile.PL, Build.PL, dist.ini, or cpanfile. If the application has been installed into the system (i.e. you have done &quot;make install&quot;), then Catalyst will use the path to your application module, without the .pm extension (e.g., /foo/MyApp if your application was installed at /foo/MyApp.pm)</p> <h3>-Log</h3>
<pre>    use Catalyst '-Log=warn,fatal,error';
</pre>
<p>Specifies a comma-delimited list of log levels.</p> <h3>-Stats</h3>
<p>Enables statistics collection and reporting.</p>

<pre>   use Catalyst qw/-Stats=1/;
</pre>
<p>You can also force this setting from the system environment with CATALYST_STATS or &lt;MYAPP&gt;_STATS. The environment settings override the application, with &lt;MYAPP&gt;_STATS having the highest priority.</p>
<p>Stats are also enabled if debugging is enabled.</p> <h2>METHODS</h2> <h3>INFORMATION ABOUT THE CURRENT REQUEST</h3> <h3>$c-&gt;action</h3>
<p>Returns a Catalyst::Action object for the current action, which stringifies to the action name. See Catalyst::Action.</p> <h3>$c-&gt;namespace</h3>
<p>Returns the namespace of the current action, i.e., the URI prefix corresponding to the controller of the current action. For example:</p>

<pre>    # in Controller::Foo::Bar
    $c-&gt;namespace; # returns 'foo/bar';
</pre> <h3>$c-&gt;request</h3> <h3>$c-&gt;req</h3>
<p>Returns the current Catalyst::Request object, giving access to information about the current client request (including parameters, cookies, HTTP headers, etc.). See Catalyst::Request.</p>
<p>There is a predicate method &quot;has_request&quot; that returns true if the request object has been created. This is something you might need to check if you are writing plugins that run before a request is finalized.</p> <h3>REQUEST FLOW HANDLING</h3> <h3>$c-&gt;forward( $action [, \@arguments ] )</h3> <h3>$c-&gt;forward( $class, $method, [, \@arguments ] )</h3> <h3>$c-&gt;forward( $component_instance, $method, [, \@arguments ] )</h3>
<p>This is one way of calling another action (method) in the same or a different controller. You can also use &quot;$self-&gt;my_method($c, @args)&quot; in the same controller or &quot;$c-&gt;controller('MyController')-&gt;my_method($c, @args)&quot; in a different controller. The main difference is that 'forward' uses some of the Catalyst request cycle overhead, including debugging, which may be useful to you. On the other hand, there are some complications to using 'forward', restrictions on values returned from 'forward', and it may not handle errors as you prefer. Whether you use 'forward' or not is up to you; it is not considered superior to the other ways to call a method.</p>
<p>'forward' calls another action, by its private name. If you give a class name but no method, process() is called. You may also optionally pass arguments in an arrayref. The action will receive the arguments in @_ and &quot;$c-&gt;req-&gt;args&quot;. Upon returning from the function, &quot;$c-&gt;req-&gt;args&quot; will be restored to the previous values.</p>
<p>Any data &quot;return&quot;ed from the action forwarded to, will be returned by the call to forward.</p>

<pre>    my $foodata = $c-&gt;forward('/foo');
    $c-&gt;forward('index');
    $c-&gt;forward(qw/Model::DBIC::Foo do_stuff/);
    $c-&gt;forward('View::TT');
</pre>
<p>Note that forward implies an &quot;eval { }&quot; around the call (actually execute does), thus rendering all exceptions thrown by the called action non-fatal and pushing them onto $c-&gt;error instead. If you want &quot;die&quot; to propagate you need to do something like:</p>

<pre>    $c-&gt;forward('foo');
    die join &quot;\n&quot;, @{ $c-&gt;error } if @{ $c-&gt;error };
</pre>
<p>Or make sure to always return true values from your actions and write your code like this:</p>

<pre>    $c-&gt;forward('foo') || return;
</pre>
<p>Another note is that &quot;$c-&gt;forward&quot; always returns a scalar because it actually returns $c-&gt;state which operates in a scalar context. Thus, something like:</p>

<pre>    return @array;
</pre>
<p>in an action that is forwarded to is going to return a scalar, i.e. how many items are in that array, which is probably not what you want. If you need to return an array then return a reference to it, or stash it like so:</p>

<pre>    $c-&gt;stash-&gt;{array} = \@array;
</pre>
<p>and access it from the stash.</p>
<p>Keep in mind that the &quot;end&quot; method used is that of the caller action. So a &quot;$c-&gt;detach&quot; inside a forwarded action would run the &quot;end&quot; method from the original action requested.</p>
<p>If you call &quot;forward&quot; with the name of a component class or instance, rather than an action name or instance, we invoke the &quot;process&quot; action on that class or instance, or whatever action you specify via the second argument $method.</p> <h3>$c-&gt;detach( $action [, \@arguments ] )</h3> <h3>$c-&gt;detach( $class, $method, [, \@arguments ] )</h3> <h3>$c-&gt;<b>detach()</b></h3>
<p>The same as forward, but doesn't return to the previous action when processing is finished.</p>
<p>When called with no arguments it escapes the processing chain entirely.</p> <h3>$c-&gt;visit( $action [, \@arguments ] )</h3> <h3>$c-&gt;visit( $action [, \@captures, \@arguments ] )</h3> <h3>$c-&gt;visit( $class, $method, [, \@arguments ] )</h3> <h3>$c-&gt;visit( $class, $method, [, \@captures, \@arguments ] )</h3>
<p>Almost the same as forward, but does a full dispatch, instead of just calling the new $action / &quot;$class-&gt;$method&quot;. This means that &quot;begin&quot;, &quot;auto&quot; and the method you go to are called, just like a new request.</p>
<p>In addition both &quot;$c-&gt;action&quot; and &quot;$c-&gt;namespace&quot; are localized. This means, for example, that &quot;$c-&gt;action&quot; methods such as name, class and reverse return information for the visited action when they are invoked within the visited action. This is different from the behavior of forward, which continues to use the $c-&gt;action object from the caller action even when invoked from the called action.</p>
<p>&quot;$c-&gt;stash&quot; is kept unchanged.</p>
<p>In effect, visit allows you to &quot;wrap&quot; another action, just as it would have been called by dispatching from a URL, while the analogous go allows you to transfer control to another action as if it had been reached directly from a URL.</p> <h3>$c-&gt;go( $action [, \@arguments ] )</h3> <h3>$c-&gt;go( $action [, \@captures, \@arguments ] )</h3> <h3>$c-&gt;go( $class, $method, [, \@arguments ] )</h3> <h3>$c-&gt;go( $class, $method, [, \@captures, \@arguments ] )</h3>
<p>The relationship between &quot;go&quot; and visit is the same as the relationship between forward and detach. Like &quot;$c-&gt;visit&quot;, &quot;$c-&gt;go&quot; will perform a full dispatch on the specified action or method, with localized &quot;$c-&gt;action&quot; and &quot;$c-&gt;namespace&quot;. Like &quot;detach&quot;, &quot;go&quot; escapes the processing of the current request chain on completion, and does not return to its caller.</p>
<p>@arguments are arguments to the final destination of $action. @captures are arguments to the intermediate steps, if any, on the way to the final sub of $action.</p> <h3>$c-&gt;response</h3> <h3>$c-&gt;res</h3>
<p>Returns the current Catalyst::Response object, see there for details.</p>
<p>There is a predicate method &quot;has_response&quot; that returns true if the request object has been created. This is something you might need to check if you are writing plugins that run before a request is finalized.</p> <h3>$c-&gt;stash</h3>
<p>Returns a hashref to the stash, which may be used to store data and pass it between components during a request. You can also set hash keys by passing arguments. The stash is automatically sent to the view. The stash is cleared at the end of a request; it cannot be used for persistent storage (for this you must use a session; see Catalyst::Plugin::Session for a complete system integrated with Catalyst).</p>

<pre>    $c-&gt;stash-&gt;{foo} = $bar;
    $c-&gt;stash( { moose =&gt; 'majestic', qux =&gt; 0 } );
    $c-&gt;stash( bar =&gt; 1, gorch =&gt; 2 ); # equivalent to passing a hashref
    # stash is automatically passed to the view for use in a template
    $c-&gt;forward( 'MyApp::View::TT' );
</pre>
<p>The stash hash is currently stored in the PSGI $env and is managed by Catalyst::Middleware::Stash. Since it's part of the $env items in the stash can be accessed in sub applications mounted under your main Catalyst application. For example if you delegate the response of an action to another Catalyst application, that sub application will have access to all the stash keys of the main one, and if can of course add more keys of its own. However those new keys will not 'bubble' back up to the main application.</p>
<p>For more information the best thing to do is to review the test case: t/middleware-stash.t in the distribution /t directory.</p> <h3>$c-&gt;error</h3> <h3>$c-&gt;error($error, ...)</h3> <h3>$c-&gt;error($arrayref)</h3>
<p>Returns an arrayref containing error messages. If Catalyst encounters an error while processing a request, it stores the error in $c-&gt;error. This method should only be used to store fatal error messages.</p>

<pre>    my @error = @{ $c-&gt;error };
</pre>
<p>Add a new error.</p>

<pre>    $c-&gt;error('Something bad happened');
</pre>
<p>Calling this will always return an arrayref (if there are no errors it will be an empty arrayref.</p> <h3>$c-&gt;state</h3>
<p>Contains the return value of the last executed action. Note that &lt;&lt; $c-&gt;state &gt;&gt; operates in a scalar context which means that all values it returns are scalar.</p>
<p>Please note that if an action throws an exception, the value of state should no longer be considered the return if the last action. It is generally going to be 0, which indicates an error state. Examine $c-&gt;error for error details.</p> <h3>$c-&gt;clear_errors</h3>
<p>Clear errors. You probably don't want to clear the errors unless you are implementing a custom error screen.</p>
<p>This is equivalent to running</p>

<pre>    $c-&gt;error(0);
</pre> <h3>$c-&gt;has_errors</h3>
<p>Returns true if you have errors</p> <h3>$c-&gt;last_error</h3>
<p>Returns the most recent error in the stack (the one most recently added...) or nothing if there are no errors. This does not modify the contents of the error stack.</p> <h3>shift_errors</h3>
<p>shifts the most recently added error off the error stack and returns it. Returns nothing if there are no more errors.</p> <h3>pop_errors</h3>
<p>pops the most recently added error off the error stack and returns it. Returns nothing if there are no more errors.</p> <h3>COMPONENT ACCESSORS</h3> <h3>$c-&gt;controller($name)</h3>
<p>Gets a Catalyst::Controller instance by name.</p>

<pre>    $c-&gt;controller('Foo')-&gt;do_stuff;
</pre>
<p>If the name is omitted, will return the controller for the dispatched action.</p>
<p>If you want to search for controllers, pass in a regexp as the argument.</p>

<pre>    # find all controllers that start with Foo
    my @foo_controllers = $c-&gt;controller(qr{^Foo});
</pre> <h3>$c-&gt;model($name)</h3>
<p>Gets a Catalyst::Model instance by name.</p>

<pre>    $c-&gt;model('Foo')-&gt;do_stuff;
</pre>
<p>Any extra arguments are directly passed to ACCEPT_CONTEXT, if the model defines ACCEPT_CONTEXT. If it does not, the args are discarded.</p>
<p>If the name is omitted, it will look for <br/> - a model object in $c-&gt;stash-&gt;{current_model_instance}, then <br/> - a model name in $c-&gt;stash-&gt;{current_model}, then <br/> - a config setting 'default_model', or <br/> - check if there is only one model, and return it if that's the case.</p>
<p>If you want to search for models, pass in a regexp as the argument.</p>

<pre>    # find all models that start with Foo
    my @foo_models = $c-&gt;model(qr{^Foo});
</pre> <h3>$c-&gt;view($name)</h3>
<p>Gets a Catalyst::View instance by name.</p>

<pre>    $c-&gt;view('Foo')-&gt;do_stuff;
</pre>
<p>Any extra arguments are directly passed to ACCEPT_CONTEXT.</p>
<p>If the name is omitted, it will look for <br/> - a view object in $c-&gt;stash-&gt;{current_view_instance}, then <br/> - a view name in $c-&gt;stash-&gt;{current_view}, then <br/> - a config setting 'default_view', or <br/> - check if there is only one view, and return it if that's the case.</p>
<p>If you want to search for views, pass in a regexp as the argument.</p>

<pre>    # find all views that start with Foo
    my @foo_views = $c-&gt;view(qr{^Foo});
</pre> <h3>$c-&gt;controllers</h3>
<p>Returns the available names which can be passed to $c-&gt;controller</p> <h3>$c-&gt;models</h3>
<p>Returns the available names which can be passed to $c-&gt;model</p> <h3>$c-&gt;views</h3>
<p>Returns the available names which can be passed to $c-&gt;view</p> <h3>$c-&gt;comp($name)</h3> <h3>$c-&gt;component($name)</h3>
<p>Gets a component object by name. This method is not recommended, unless you want to get a specific component by full class. &quot;$c-&gt;controller&quot;, &quot;$c-&gt;model&quot;, and &quot;$c-&gt;view&quot; should be used instead.</p>
<p>If $name is a regexp, a list of components matched against the full component name will be returned.</p>
<p>If Catalyst can't find a component by name, it will fallback to regex matching by default. To disable this behaviour set disable_component_resolution_regex_fallback to a true value.</p>

<pre>    __PACKAGE__-&gt;config( disable_component_resolution_regex_fallback =&gt; 1 );
</pre> <h3>CLASS DATA AND HELPER CLASSES</h3> <h3>$c-&gt;config</h3>
<p>Returns or takes a hashref containing the application's configuration.</p>

<pre>    __PACKAGE__-&gt;config( { db =&gt; 'dsn:SQLite:foo.db' } );
</pre>
<p>You can also use a &quot;YAML&quot;, &quot;XML&quot; or Config::General config file like &quot;myapp.conf&quot; in your applications home directory. See Catalyst::Plugin::ConfigLoader.</p>
<p><i>Cascading configuration</i></p>
<p>The config method is present on all Catalyst components, and configuration will be merged when an application is started. Configuration loaded with Catalyst::Plugin::ConfigLoader takes precedence over other configuration, followed by configuration in your top level &quot;MyApp&quot; class. These two configurations are merged, and then configuration data whose hash key matches a component name is merged with configuration for that component.</p>
<p>The configuration for a component is then passed to the &quot;new&quot; method when a component is constructed.</p>
<p>For example:</p>

<pre>    MyApp-&gt;config({ 'Model::Foo' =&gt; { bar =&gt; 'baz', overrides =&gt; 'me' } });
    MyApp::Model::Foo-&gt;config({ quux =&gt; 'frob', overrides =&gt; 'this' });
</pre>
<p>will mean that &quot;MyApp::Model::Foo&quot; receives the following data when constructed:</p>

<pre>    MyApp::Model::Foo-&gt;new({
        bar =&gt; 'baz',
        quux =&gt; 'frob',
        overrides =&gt; 'me',
    });
</pre>
<p>It's common practice to use a Moose attribute on the receiving component to access the config value.</p>

<pre>    package MyApp::Model::Foo;
    use Moose;
    # this attr will receive 'baz' at construction time
    has 'bar' =&gt; (
        is  =&gt; 'rw',
        isa =&gt; 'Str',
    );
</pre>
<p>You can then get the value 'baz' by calling $c-&gt;model('Foo')-&gt;bar (or $self-&gt;bar inside code in the model).</p>
<p><b>NOTE:</b> you MUST NOT call &quot;$self-&gt;config&quot; or &quot;__PACKAGE__-&gt;config&quot; as a way of reading config within your code, as this <b>will not</b> give you the correctly merged config back. You <b>MUST</b> take the config values supplied to the constructor and use those instead.</p> <h3>$c-&gt;log</h3>
<p>Returns the logging object instance. Unless it is already set, Catalyst sets this up with a Catalyst::Log object. To use your own log class, set the logger with the &quot;__PACKAGE__-&gt;log&quot; method prior to calling &quot;__PACKAGE__-&gt;setup&quot;.</p>

<pre> __PACKAGE__-&gt;log( MyLogger-&gt;new );
 __PACKAGE__-&gt;setup;
</pre>
<p>And later:</p>

<pre>    $c-&gt;log-&gt;info( 'Now logging with my own logger!' );
</pre>
<p>Your log class should implement the methods described in Catalyst::Log.</p> <h3>has_encoding</h3>
<p>Returned True if there's a valid encoding</p> <h3>clear_encoding</h3>
<p>Clears the encoding for the current context</p> <h3>encoding</h3>
<p>Sets or gets the application encoding. Setting encoding takes either an Encoding object or a string that we try to resolve via Encode::find_encoding.</p>
<p>You would expect to get the encoding object back if you attempt to set it. If there is a failure you will get undef returned and an error message in the log.</p> <h3>$c-&gt;debug</h3>
<p>Returns 1 if debug mode is enabled, 0 otherwise.</p>
<p>You can enable debug mode in several ways:</p>
<dl> 
<dt>By calling myapp_server.pl with the -d flag</dt> 
 
<dt>With the environment variables MYAPP_DEBUG, or CATALYST_DEBUG</dt> 
 
<dt>The -Debug option in your MyApp.pm</dt> 
 
<dt>By declaring &quot;sub debug { 1 }&quot; in your MyApp.pm.</dt> 

</dl>
<p>The first three also set the log level to 'debug'.</p>
<p>Calling &quot;$c-&gt;debug(1)&quot; has no effect.</p> <h3>$c-&gt;dispatcher</h3>
<p>Returns the dispatcher instance. See Catalyst::Dispatcher.</p> <h3>$c-&gt;engine</h3>
<p>Returns the engine instance. See Catalyst::Engine.</p> <h3>UTILITY METHODS</h3> <h3>$c-&gt;path_to(@path)</h3>
<p>Merges @path with &quot;$c-&gt;config-&gt;{home}&quot; and returns a Path::Class::Dir object. Note you can usually use this object as a filename, but sometimes you will have to explicitly stringify it yourself by calling the &quot;-&gt;stringify&quot; method.</p>
<p>For example:</p>

<pre>    $c-&gt;path_to( 'db', 'sqlite.db' );
</pre> <h3>MyApp-&gt;setup</h3>
<p>Initializes the dispatcher and engine, loads any plugins, and loads the model, view, and controller components. You may also specify an array of plugins to load here, if you choose to not load them in the &quot;use Catalyst&quot; line.</p>

<pre>    MyApp-&gt;setup;
    MyApp-&gt;setup( qw/-Debug/ );
</pre>
<p><b>Note:</b> You <b>should not</b> wrap this method with method modifiers or bad things will happen - wrap the &quot;setup_finalize&quot; method instead.</p>
<p><b>Note:</b> You can create a custom setup stage that will execute when the application is starting. Use this to customize setup.</p>

<pre>    MyApp-&gt;setup(-Custom=value);
    sub setup_custom {
      my ($class, $value) = @_;
    }
</pre>
<p>Can be handy if you want to hook into the setup phase.</p> <h3>$app-&gt;setup_finalize</h3>
<p>A hook to attach modifiers to. This method does not do anything except set the &quot;setup_finished&quot; accessor.</p>
<p>Applying method modifiers to the &quot;setup&quot; method doesn't work, because of quirky things done for plugin setup.</p>
<p>Example:</p>

<pre>    after setup_finalize =&gt; sub {
        my $app = shift;
        ## do stuff here..
    };
</pre> <h3>$c-&gt;uri_for( $path?, @args?, \%query_values?, \$fragment? )</h3> <h3>$c-&gt;uri_for( $action, \@captures?, @args?, \%query_values?, \$fragment? )</h3> <h3>$c-&gt;uri_for( $action, [@captures, @args], \%query_values?, \$fragment? )</h3>
<p>Constructs an absolute URI object based on the application root, the provided path, and the additional arguments and query parameters provided. When used as a string, provides a textual URI. If you need more flexibility than this (i.e. the option to provide relative URIs etc.) see Catalyst::Plugin::SmartURI.</p>
<p>If no arguments are provided, the URI for the current action is returned. To return the current action and also provide @args, use &quot;$c-&gt;uri_for( $c-&gt;action, @args )&quot;.</p>
<p>If the first argument is a string, it is taken as a public URI path relative to &quot;$c-&gt;namespace&quot; (if it doesn't begin with a forward slash) or relative to the application root (if it does). It is then merged with &quot;$c-&gt;request-&gt;base&quot;; any @args are appended as additional path components; and any %query_values are appended as &quot;?foo=bar&quot; parameters.</p>
<p><b>NOTE</b> If you are using this 'stringy' first argument, we skip encoding and allow you to declare something like:</p>

<pre>    $c-&gt;uri_for('/foo/bar#baz')
</pre>
<p>Where 'baz' is a URI fragment. We consider this first argument string to be 'expert' mode where you are expected to create a valid URL and we for the most part just pass it through without a lot of internal effort to escape and encode.</p>
<p>If the first argument is a Catalyst::Action it represents an action which will have its path resolved using &quot;$c-&gt;dispatcher-&gt;uri_for_action&quot;. The optional &quot;\@captures&quot; argument (an arrayref) allows passing the captured variables that are needed to fill in the paths of Chained and Regex actions; once the path is resolved, &quot;uri_for&quot; continues as though a path was provided, appending any arguments or parameters and creating an absolute URI.</p>
<p>The captures for the current request can be found in &quot;$c-&gt;request-&gt;captures&quot;, and actions can be resolved using &quot;Catalyst::Controller-&gt;action_for($name)&quot;. If you have a private action path, use &quot;$c-&gt;uri_for_action&quot; instead.</p>

<pre>  # Equivalent to $c-&gt;req-&gt;uri
  $c-&gt;uri_for($c-&gt;action, $c-&gt;req-&gt;captures,
      @{ $c-&gt;req-&gt;args }, $c-&gt;req-&gt;params);
  # For the Foo action in the Bar controller
  $c-&gt;uri_for($c-&gt;controller('Bar')-&gt;action_for('Foo'));
  # Path to a static resource
  $c-&gt;uri_for('/static/images/logo.png');
</pre>
<p>In general the scheme of the generated URI object will follow the incoming request however if your targeted action or action chain has the Scheme attribute it will use that instead.</p>
<p>Also, if the targeted Action or Action chain declares Args/CaptureArgs that have type constraints, we will require that your proposed URL verify on those declared constraints.</p> <h3>$c-&gt;uri_for_action( $path, \@captures_and_args?, @args?, \%query_values? )</h3> <h3>$c-&gt;uri_for_action( $action, \@captures_and_args?, @args?, \%query_values? )</h3>
<dl> 
<dt>$path</dt> 
<dd>A private path to the Catalyst action you want to create a URI for. <p>This is a shortcut for calling &quot;$c-&gt;dispatcher-&gt;get_action_by_path($path)&quot; and passing the resulting $action and the remaining arguments to &quot;$c-&gt;uri_for&quot;.</p> <p>You can also pass in a Catalyst::Action object, in which case it is passed to &quot;$c-&gt;uri_for&quot;.</p> <p>Note that although the path looks like a URI that dispatches to the wanted action, it is not a URI, but an internal path to that action.</p> <p>For example, if the action looks like:</p>  <pre> package MyApp::Controller::Users;
 sub lst : Path('the-list') {}
    </pre> <p>You can use:</p>  <pre> $c-&gt;uri_for_action('/users/lst')
    </pre> <p>and it will create the URI /users/the-list.</p> </dd> 
<dt>\@captures_and_args?</dt> 
<dd>Optional array reference of Captures (i.e. &quot;CaptureArgs&quot; or &quot;$c-&gt;req-&gt;captures&quot;) and arguments to the request. Usually used with Catalyst::DispatchType::Chained to interpolate all the parameters in the URI.</dd> 
<dt>@args?</dt> 
<dd>Optional list of extra arguments - can be supplied in the &quot;\@captures_and_args?&quot; array ref, or here - whichever is easier for your code. <p>Your action can have zero, a fixed or a variable number of args (e.g. Args(1) for a fixed number or Args() for a variable number)..</p> </dd> 
<dt>\%query_values?</dt> 
<dd>Optional array reference of query parameters to append. E.g.  <pre>  { foo =&gt; 'bar' }
    </pre> <p>will generate</p>  <pre>  /rest/of/your/uri?foo=bar
    </pre> </dd>
</dl> <h3>$c-&gt;welcome_message</h3>
<p>Returns the Catalyst welcome HTML page.</p> <h3>run_options</h3>
<p>Contains a hash of options passed from the application script, including the original ARGV the script received, the processed values from that ARGV and any extra arguments to the script which were not processed.</p>
<p>This can be used to add custom options to your application's scripts and setup your application differently depending on the values of these options.</p> <h2>INTERNAL METHODS</h2>
<p>These methods are not meant to be used by end users.</p> <h3>$c-&gt;components</h3>
<p>Returns a hash of components.</p> <h3>$c-&gt;context_class</h3>
<p>Returns or sets the context class.</p> <h3>$c-&gt;counter</h3>
<p>Returns a hashref containing coderefs and execution counts (needed for deep recursion detection).</p> <h3>$c-&gt;depth</h3>
<p>Returns the number of actions on the current internal execution stack.</p> <h3>$c-&gt;dispatch</h3>
<p>Dispatches a request to actions.</p> <h3>$c-&gt;dispatcher_class</h3>
<p>Returns or sets the dispatcher class.</p> <h3>$c-&gt;dump_these</h3>
<p>Returns a list of 2-element array references (name, structure) pairs that will be dumped on the error page in debug mode.</p> <h3>$c-&gt;engine_class</h3>
<p>Returns or sets the engine class.</p> <h3>$c-&gt;execute( $class, $coderef )</h3>
<p>Execute a coderef in given class and catch exceptions. Errors are available via $c-&gt;error.</p> <h3>$c-&gt;finalize</h3>
<p>Finalizes the request.</p> <h3>$c-&gt;log_stats</h3>
<p>Logs statistics.</p> <h3>$c-&gt;finalize_body</h3>
<p>Finalizes body.</p> <h3>$c-&gt;finalize_cookies</h3>
<p>Finalizes cookies.</p> <h3>$c-&gt;finalize_error</h3>
<p>Finalizes error. If there is only one error in &quot;error&quot; and it is an object that does &quot;as_psgi&quot; or &quot;code&quot; we rethrow the error and presume it caught by middleware up the ladder. Otherwise we return the debugging error page (in debug mode) or we return the default error page (production mode).</p> <h3>$c-&gt;finalize_headers</h3>
<p>Finalizes headers.</p> <h3>$c-&gt;finalize_encoding</h3>
<p>Make sure your body is encoded properly IF you set an encoding. By default the encoding is UTF-8 but you can disable it by explicitly setting the encoding configuration value to undef.</p>
<p>We can only encode when the body is a scalar. Methods for encoding via the streaming interfaces (such as &quot;write&quot; and &quot;write_fh&quot; on Catalyst::Response are available).</p>
<p>See &quot;ENCODING&quot;.</p> <h3>$c-&gt;finalize_output</h3>
<p>An alias for finalize_body.</p> <h3>$c-&gt;finalize_read</h3>
<p>Finalizes the input after reading is complete.</p> <h3>$c-&gt;finalize_uploads</h3>
<p>Finalizes uploads. Cleans up any temporary files.</p> <h3>$c-&gt;get_action( $action, $namespace )</h3>
<p>Gets an action in a given namespace.</p> <h3>$c-&gt;get_actions( $action, $namespace )</h3>
<p>Gets all actions of a given name in a namespace and all parent namespaces.</p> <h3>$app-&gt;handle_request( @arguments )</h3>
<p>Called to handle each HTTP request.</p> <h3>$class-&gt;prepare( @arguments )</h3>
<p>Creates a Catalyst context from an engine-specific request (Apache, CGI, etc.).</p> <h3>$c-&gt;prepare_action</h3>
<p>Prepares action. See Catalyst::Dispatcher.</p> <h3>$c-&gt;prepare_body</h3>
<p>Prepares message body.</p> <h3>$c-&gt;prepare_body_chunk( $chunk )</h3>
<p>Prepares a chunk of data before sending it to HTTP::Body.</p>
<p>See Catalyst::Engine.</p> <h3>$c-&gt;prepare_body_parameters</h3>
<p>Prepares body parameters.</p> <h3>$c-&gt;prepare_connection</h3>
<p>Prepares connection.</p> <h3>$c-&gt;prepare_cookies</h3>
<p>Prepares cookies by ensuring that the attribute on the request object has been built.</p> <h3>$c-&gt;prepare_headers</h3>
<p>Prepares request headers by ensuring that the attribute on the request object has been built.</p> <h3>$c-&gt;prepare_parameters</h3>
<p>Prepares parameters.</p> <h3>$c-&gt;prepare_path</h3>
<p>Prepares path and base.</p> <h3>$c-&gt;prepare_query_parameters</h3>
<p>Prepares query parameters.</p> <h3>$c-&gt;log_request</h3>
<p>Writes information about the request to the debug logs. This includes:</p>
<ul> <li>Request method, path, and remote IP address</li> <li>Query keywords (see &quot;query_keywords&quot; in Catalyst::Request)</li> <li>Request parameters</li> <li>File uploads</li>
</ul> <h3>$c-&gt;log_response</h3>
<p>Writes information about the response to the debug logs by calling &quot;$c-&gt;log_response_status_line&quot; and &quot;$c-&gt;log_response_headers&quot;.</p> <h3>$c-&gt;log_response_status_line($response)</h3>
<p>Writes one line of information about the response to the debug logs. This includes:</p>
<ul> <li>Response status code</li> <li>Content-Type header (if present)</li> <li>Content-Length header (if present)</li>
</ul> <h3>$c-&gt;log_response_headers($headers);</h3>
<p>Hook method which can be wrapped by plugins to log the response headers. No-op in the default implementation.</p> <h3>$c-&gt;log_request_parameters( query =&gt; {}, body =&gt; {} )</h3>
<p>Logs request parameters to debug logs</p> <h3>$c-&gt;log_request_uploads</h3>
<p>Logs file uploads included in the request to the debug logs. The parameter name, filename, file type, and file size are all included in the debug logs.</p> <h3>$c-&gt;log_request_headers($headers);</h3>
<p>Hook method which can be wrapped by plugins to log the request headers. No-op in the default implementation.</p> <h3>$c-&gt;log_headers($type =&gt; $headers)</h3>
<p>Logs HTTP::Headers (either request or response) to the debug logs.</p> <h3>$c-&gt;prepare_read</h3>
<p>Prepares the input for reading.</p> <h3>$c-&gt;prepare_request</h3>
<p>Prepares the engine request.</p> <h3>$c-&gt;prepare_uploads</h3>
<p>Prepares uploads.</p> <h3>$c-&gt;prepare_write</h3>
<p>Prepares the output for writing.</p> <h3>$c-&gt;request_class</h3>
<p>Returns or sets the request class. Defaults to Catalyst::Request.</p> <h3>$app-&gt;request_class_traits</h3>
<p>An arrayref of Moose::Roles which are applied to the request class. You can name the full namespace of the role, or a namespace suffix, which will then be tried against the following standard namespace prefixes.</p>

<pre>    $MyApp::TraitFor::Request::$trait_suffix
    Catalyst::TraitFor::Request::$trait_suffix
</pre>
<p>So for example if you set:</p>

<pre>    MyApp-&gt;request_class_traits(['Foo']);
</pre>
<p>We try each possible role in turn (and throw an error if none load)</p>

<pre>    Foo
    MyApp::TraitFor::Request::Foo
    Catalyst::TraitFor::Request::Foo
</pre>
<p>The namespace part 'TraitFor::Request' was chosen to assist in backwards compatibility with CatalystX::RoleApplicator which previously provided these features in a stand alone package.</p> <h3>$app-&gt;composed_request_class</h3>
<p>This is the request class which has been composed with any request_class_traits.</p> <h3>$c-&gt;response_class</h3>
<p>Returns or sets the response class. Defaults to Catalyst::Response.</p> <h3>$app-&gt;response_class_traits</h3>
<p>An arrayref of Moose::Roles which are applied to the response class. You can name the full namespace of the role, or a namespace suffix, which will then be tried against the following standard namespace prefixes.</p>

<pre>    $MyApp::TraitFor::Response::$trait_suffix
    Catalyst::TraitFor::Response::$trait_suffix
</pre>
<p>So for example if you set:</p>

<pre>    MyApp-&gt;response_class_traits(['Foo']);
</pre>
<p>We try each possible role in turn (and throw an error if none load)</p>

<pre>    Foo
    MyApp::TraitFor::Response::Foo
    Catalyst::TraitFor::Responset::Foo
</pre>
<p>The namespace part 'TraitFor::Response' was chosen to assist in backwards compatibility with CatalystX::RoleApplicator which previously provided these features in a stand alone package.</p> <h3>$app-&gt;composed_response_class</h3>
<p>This is the request class which has been composed with any response_class_traits.</p> <h3>$c-&gt;read( [$maxlength] )</h3>
<p>Reads a chunk of data from the request body. This method is designed to be used in a while loop, reading $maxlength bytes on every call. $maxlength defaults to the size of the request if not specified.</p>
<p>You have to set &quot;MyApp-&gt;config(parse_on_demand =&gt; 1)&quot; to use this directly.</p>
<p>Warning: If you use <b>read()</b>, Catalyst will not process the body, so you will not be able to access POST parameters or file uploads via $c-&gt;request. You must handle all body parsing yourself.</p> <h3>$c-&gt;run</h3>
<p>Starts the engine.</p> <h3>$c-&gt;set_action( $action, $code, $namespace, $attrs )</h3>
<p>Sets an action in a given namespace.</p> <h3>$c-&gt;setup_actions($component)</h3>
<p>Sets up actions for a component.</p> <h3>$c-&gt;setup_components</h3>
<p>This method is called internally to set up the application's components.</p>
<p>It finds modules by calling the locate_components method, expands them to package names with the expand_component_module method, and then installs each component into the application.</p>
<p>The &quot;setup_components&quot; config option is passed to both of the above methods.</p>
<p>Installation of each component is performed by the setup_component method, below.</p> <h3>$app-&gt;setup_injected_components</h3>
<p>Called by setup_compoents to setup components that are injected.</p> <h3>$app-&gt;setup_injected_component( $injected_component_name, $config )</h3>
<p>Setup a given injected component.</p> <h3>$app-&gt;inject_component($MyApp_Component_name =&gt; \%args);</h3>
<p>Add a component that is injected at setup:</p>

<pre>    MyApp-&gt;inject_component( 'Model::Foo' =&gt; { from_component =&gt; 'Common::Foo' } );
</pre>
<p>Must be called before -&gt;setup. Expects a component name for your current application and \%args where</p>
<dl> 
<dt>from_component</dt> 
<dd>The target component being injected into your application</dd> 
<dt>roles</dt> 
<dd>An arrayref of Moose::Roles that are applied to your component.</dd>
</dl>
<p>Example</p>

<pre>    MyApp-&gt;inject_component(
      'Model::Foo' =&gt; {
        from_component =&gt; 'Common::Model::Foo',
        roles =&gt; ['Role1', 'Role2'],
      });
</pre> <h3>$app-&gt;inject_components</h3>
<p>Inject a list of components:</p>

<pre>    MyApp-&gt;inject_components(
      'Model::FooOne' =&gt; {
        from_component =&gt; 'Common::Model::Foo',
        roles =&gt; ['Role1', 'Role2'],
      },
      'Model::FooTwo' =&gt; {
        from_component =&gt; 'Common::Model::Foo',
        roles =&gt; ['Role1', 'Role2'],
      });
</pre> <h3>$c-&gt;locate_components( $setup_component_config )</h3>
<p>This method is meant to provide a list of component modules that should be setup for the application. By default, it will use Module::Pluggable.</p>
<p>Specify a &quot;setup_components&quot; config option to pass additional options directly to Module::Pluggable. To add additional search paths, specify a key named &quot;search_extra&quot; as an array reference. Items in the array beginning with &quot;::&quot; will have the application class name prepended to them.</p> <h3>$c-&gt;expand_component_module( $component, $setup_component_config )</h3>
<p>Components found by &quot;locate_components&quot; will be passed to this method, which is expected to return a list of component (package) names to be set up.</p> <h3>$app-&gt;delayed_setup_component</h3>
<p>Returns a coderef that points to a setup_component instance. Used internally for when you want to delay setup until the first time the component is called.</p> <h3>$c-&gt;setup_component</h3> <h3>$app-&gt;config_for( $component_name )</h3>
<p>Return the application level configuration (which is not yet merged with any local component configuration, via $component_class-&gt;config) for the named component or component object. Example:</p>

<pre>    MyApp-&gt;config(
      'Model::Foo' =&gt; { a =&gt; 1, b =&gt; 2},
    );
    my $config = MyApp-&gt;config_for('MyApp::Model::Foo');
</pre>
<p>In this case $config is the hashref &quot;{a=&gt;1, b=&gt;2}&quot;.</p>
<p>This is also handy for looking up configuration for a plugin, to make sure you follow existing Catalyst standards for where a plugin should put its configuration.</p> <h3>$c-&gt;setup_dispatcher</h3>
<p>Sets up dispatcher.</p> <h3>$c-&gt;setup_engine</h3>
<p>Sets up engine.</p> <h3>$c-&gt;apply_default_middlewares</h3>
<p>Adds the following Plack middlewares to your application, since they are useful and commonly needed:</p>
<p>Plack::Middleware::LighttpdScriptNameFix (if you are using Lighttpd), Plack::Middleware::IIS6ScriptNameFix (always applied since this middleware is smart enough to conditionally apply itself).</p>
<p>We will also automatically add Plack::Middleware::ReverseProxy if we notice that your HTTP $env variable &quot;REMOTE_ADDR&quot; is '127.0.0.1'. This is usually an indication that your server is running behind a proxy frontend. However in 2014 this is often not the case. We preserve this code for backwards compatibility however I <b>highly</b> recommend that if you are running the server behind a front end proxy that you clearly indicate so with the &quot;using_frontend_proxy&quot; configuration setting to true for your environment configurations that run behind a proxy. This way if you change your front end proxy address someday your code would inexplicably stop working as expected.</p>
<p>Additionally if we detect we are using Nginx, we add a bit of custom middleware to solve some problems with the way that server handles $ENV{PATH_INFO} and $ENV{SCRIPT_NAME}.</p>
<p>Please <b>NOTE</b> that if you do use &quot;using_frontend_proxy&quot; the middleware is now adding via &quot;registered_middleware&quot; rather than this method.</p>
<p>If you are using Lighttpd or IIS6 you may wish to apply these middlewares. In general this is no longer a common case but we have this here for backward compatibility.</p> <h3>App-&gt;psgi_app</h3> <h3>App-&gt;to_app</h3>
<p>Returns a PSGI application code reference for the catalyst application $c. This is the bare application created without the &quot;apply_default_middlewares&quot; method called. We do however apply &quot;registered_middleware&quot; since those are integral to how Catalyst functions. Also, unlike starting your application with a generated server script (via Catalyst::Devel and &quot;catalyst.pl&quot;) we do not attempt to return a valid PSGI application using any existing &quot;${myapp}.psgi&quot; scripts in your $HOME directory.</p>
<p><b>NOTE</b> &quot;apply_default_middlewares&quot; was originally created when the first PSGI port was done for v5.90000. These are middlewares that are added to achieve backward compatibility with older applications. If you start your application using one of the supplied server scripts (generated with Catalyst::Devel and the project skeleton script &quot;catalyst.pl&quot;) we apply &quot;apply_default_middlewares&quot; automatically. This was done so that pre and post PSGI port applications would work the same way.</p>
<p>This is what you want to be using to retrieve the PSGI application code reference of your Catalyst application for use in a custom <i>.psgi</i> or in your own created server modules.</p> <h3>$c-&gt;setup_home</h3>
<p>Sets up the home directory.</p> <h3>$c-&gt;setup_encoding</h3>
<p>Sets up the input/output encoding. See ENCODING</p> <h3>handle_unicode_encoding_exception</h3>
<p>Hook to let you customize how encoding errors are handled. By default we just throw an exception and the default error page will pick it up. Receives a hashref of debug information. Example of call (from the Catalyst internals):</p>

<pre>  my $decoded_after_fail = $c-&gt;handle_unicode_encoding_exception({
        param_value =&gt; $value,
        error_msg =&gt; $_,
        encoding_step =&gt; 'params',
   });
</pre>
<p>The calling code expects to receive a decoded string or an exception.</p>
<p>You can override this for custom handling of unicode errors. By default we just die. If you want a custom response here, one approach is to throw an HTTP style exception, instead of returning a decoded string or throwing a generic exception.</p>

<pre>    sub handle_unicode_encoding_exception {
      my ($c, $params) = @_;
      HTTP::Exception::BAD_REQUEST-&gt;throw(status_message=&gt;$params-&gt;{error_msg});
    }
</pre>
<p>Alternatively you can 'catch' the error, stash it and write handling code later in your application:</p>

<pre>    sub handle_unicode_encoding_exception {
      my ($c, $params) = @_;
      $c-&gt;stash(BAD_UNICODE_DATA=&gt;$params);
      # return a dummy string.
      return 1;
    }
</pre>
<p>&lt;B&gt;NOTE:&lt;/b&gt; Please keep in mind that once an error like this occurs, the request setup is still ongoing, which means the state of $c and related context parts like the request and response may not be setup up correctly (since we haven't finished the setup yet). If you throw an exception the setup is aborted.</p> <h3>$c-&gt;setup_log</h3>
<p>Sets up log by instantiating a Catalyst::Log object and passing it to log(). Pass in a comma-delimited list of levels to set the log to.</p>
<p>This method also installs a &quot;debug&quot; method that returns a true value into the catalyst subclass if the &quot;debug&quot; level is passed in the comma-delimited list, or if the $CATALYST_DEBUG environment variable is set to a true value.</p>
<p>Note that if the log has already been setup, by either a previous call to &quot;setup_log&quot; or by a call such as &quot;__PACKAGE__-&gt;log( MyLogger-&gt;new )&quot;, that this method won't actually set up the log object.</p> <h3>$c-&gt;setup_plugins</h3>
<p>Sets up plugins.</p> <h3>$c-&gt;setup_stats</h3>
<p>Sets up timing statistics class.</p> <h3>$c-&gt;registered_plugins</h3>
<p>Returns a sorted list of the plugins which have either been stated in the import list.</p>
<p>If passed a given plugin name, it will report a boolean value indicating whether or not that plugin is loaded. A fully qualified name is required if the plugin name does not begin with &quot;Catalyst::Plugin::&quot;.</p>

<pre> if ($c-&gt;registered_plugins('Some::Plugin')) {
     ...
 }
</pre> <h3>default_middleware</h3>
<p>Returns a list of instantiated PSGI middleware objects which is the default middleware that is active for this application (taking any configuration options into account, excluding your custom added middleware via the &quot;psgi_middleware&quot; configuration option). You can override this method if you wish to change the default middleware (although do so at risk since some middleware is vital to application function.)</p>
<p>The current default middleware list is:</p>

<pre>      Catalyst::Middleware::Stash
      Plack::Middleware::HTTPExceptions
      Plack::Middleware::RemoveRedundantBody
      Plack::Middleware::FixMissingBodyInRedirect
      Plack::Middleware::ContentLength
      Plack::Middleware::MethodOverride
      Plack::Middleware::Head
</pre>
<p>If the configuration setting &quot;using_frontend_proxy&quot; is true we add:</p>

<pre>      Plack::Middleware::ReverseProxy
</pre>
<p>If the configuration setting &quot;using_frontend_proxy_path&quot; is true we add:</p>

<pre>      Plack::Middleware::ReverseProxyPath
</pre>
<p>But <b>NOTE</b> that Plack::Middleware::ReverseProxyPath is not a dependency of the Catalyst distribution so if you want to use this option you should add it to your project distribution file.</p>
<p>These middlewares will be added at &quot;setup_middleware&quot; during the &quot;setup&quot; phase of application startup.</p> <h3>registered_middlewares</h3>
<p>Read only accessor that returns an array of all the middleware in the order that they were added (which is the REVERSE of the order they will be applied).</p>
<p>The values returned will be either instances of Plack::Middleware or of a compatible interface, or a coderef, which is assumed to be inlined middleware</p> <h3>setup_middleware (?@middleware)</h3>
<p>Read configuration information stored in configuration key &quot;psgi_middleware&quot; or from passed @args.</p>
<p>See under &quot;CONFIGURATION&quot; information regarding &quot;psgi_middleware&quot; and how to use it to enable Plack::Middleware</p>
<p>This method is automatically called during 'setup' of your application, so you really don't need to invoke it. However you may do so if you find the idea of loading middleware via configuration weird :). For example:</p>

<pre>    package MyApp;
    use Catalyst;
    __PACKAGE__-&gt;setup_middleware('Head');
    __PACKAGE__-&gt;setup;
</pre>
<p>When we read middleware definitions from configuration, we reverse the list which sounds odd but is likely how you expect it to work if you have prior experience with Plack::Builder or if you previously used the plugin Catalyst::Plugin::EnableMiddleware (which is now considered deprecated)</p>
<p>So basically your middleware handles an incoming request from the first registered middleware, down and handles the response from the last middleware up.</p> <h3>registered_data_handlers</h3>
<p>A read only copy of registered Data Handlers returned as a Hash, where each key is a content type and each value is a subref that attempts to decode that content type.</p> <h3>setup_data_handlers (?@data_handler)</h3>
<p>Read configuration information stored in configuration key &quot;data_handlers&quot; or from passed @args.</p>
<p>See under &quot;CONFIGURATION&quot; information regarding &quot;data_handlers&quot;.</p>
<p>This method is automatically called during 'setup' of your application, so you really don't need to invoke it.</p> <h3>default_data_handlers</h3>
<p>Default Data Handlers that come bundled with Catalyst. Currently there are only two default data handlers, for 'application/json' and an alternative to 'application/x-www-form-urlencoded' which supposed nested form parameters via CGI::Struct or via CGI::Struct::XS IF you've installed it.</p>
<p>The 'application/json' data handler is used to parse incoming JSON into a Perl data structure. It uses JSON::MaybeXS. This allows you to fail back to JSON::PP, which is a Pure Perl JSON decoder, and has the smallest dependency impact.</p>
<p>Because we don't wish to add more dependencies to Catalyst, if you wish to use this new feature we recommend installing Cpanel::JSON::XS in order to get the best performance. You should add either to your dependency list (Makefile.PL, dist.ini, cpanfile, etc.)</p> <h3>$c-&gt;stack</h3>
<p>Returns an arrayref of the internal execution stack (actions that are currently executing).</p> <h3>$c-&gt;stats</h3>
<p>Returns the current timing statistics object. By default Catalyst uses Catalyst::Stats, but can be set otherwise with stats_class.</p>
<p>Even if -Stats is not enabled, the stats object is still available. By enabling it with &quot;$c-&gt;stats-&gt;enabled(1)&quot;, it can be used to profile explicitly, although MyApp.pm still won't profile nor output anything by itself.</p> <h3>$c-&gt;stats_class</h3>
<p>Returns or sets the stats (timing statistics) class. Catalyst::Stats is used by default.</p> <h3>$app-&gt;stats_class_traits</h3>
<p>A arrayref of Moose::Roles that are applied to the stats_class before creating it.</p> <h3>$app-&gt;composed_stats_class</h3>
<p>this is the stats_class composed with any 'stats_class_traits'. You can name the full namespace of the role, or a namespace suffix, which will then be tried against the following standard namespace prefixes.</p>

<pre>    $MyApp::TraitFor::Stats::$trait_suffix
    Catalyst::TraitFor::Stats::$trait_suffix
</pre>
<p>So for example if you set:</p>

<pre>    MyApp-&gt;stats_class_traits(['Foo']);
</pre>
<p>We try each possible role in turn (and throw an error if none load)</p>

<pre>    Foo
    MyApp::TraitFor::Stats::Foo
    Catalyst::TraitFor::Stats::Foo
</pre>
<p>The namespace part 'TraitFor::Stats' was chosen to assist in backwards compatibility with CatalystX::RoleApplicator which previously provided these features in a stand alone package.</p> <h3>$c-&gt;use_stats</h3>
<p>Returns 1 when stats collection is enabled.</p>
<p>Note that this is a static method, not an accessor and should be overridden by declaring &quot;sub use_stats { 1 }&quot; in your MyApp.pm, not by calling &quot;$c-&gt;use_stats(1)&quot;.</p> <h3>$c-&gt;write( $data )</h3>
<p>Writes $data to the output stream. When using this method directly, you will need to manually set the &quot;Content-Length&quot; header to the length of your output data, if known.</p> <h3>version</h3>
<p>Returns the Catalyst version number. Mostly useful for &quot;powered by&quot; messages in template systems.</p> <h2>CONFIGURATION</h2>
<p>There are a number of 'base' config variables which can be set:</p>
<ul> <li>&quot;always_catch_http_exceptions&quot; - As of version 5.90060 Catalyst rethrows errors conforming to the interface described by Plack::Middleware::HTTPExceptions and lets the middleware deal with it. Set true to get the deprecated behaviour and have Catalyst catch HTTP exceptions.</li> <li>&quot;default_model&quot; - The default model picked if you say &quot;$c-&gt;model&quot;. See &quot;$c-&gt;model($name)&quot;.</li> <li>&quot;default_view&quot; - The default view to be rendered or returned when &quot;$c-&gt;view&quot; is called. See &quot;$c-&gt;view($name)&quot;.</li> <li>&quot;disable_component_resolution_regex_fallback&quot; - Turns off the deprecated component resolution functionality so that if any of the component methods (e.g. &quot;$c-&gt;controller('Foo')&quot;) are called then regex search will not be attempted on string values and instead &quot;undef&quot; will be returned.</li> <li>&quot;home&quot; - The application home directory. In an uninstalled application, this is the top level application directory. In an installed application, this will be the directory containing &quot;MyApp.pm&quot;.</li> <li>&quot;ignore_frontend_proxy&quot; - See &quot;PROXY SUPPORT&quot;</li> <li>&quot;name&quot; - The name of the application in debug messages and the debug and welcome screens</li> <li>&quot;parse_on_demand&quot; - The request body (for example file uploads) will not be parsed until it is accessed. This allows you to (for example) check authentication (and reject the upload) before actually receiving all the data. See &quot;ON-DEMAND PARSER&quot;</li> <li>&quot;root&quot; - The root directory for templates. Usually this is just a subdirectory of the home directory, but you can set it to change the templates to a different directory.</li> <li>&quot;search_extra&quot; - Array reference passed to Module::Pluggable to for additional namespaces from which components will be loaded (and constructed and stored in &quot;$c-&gt;components&quot;).</li> <li>&quot;show_internal_actions&quot; - If true, causes internal actions such as &quot;_DISPATCH&quot; to be shown in hit debug tables in the test server.</li> <li>&quot;use_request_uri_for_path&quot; - Controls if the &quot;REQUEST_URI&quot; or &quot;PATH_INFO&quot; environment variable should be used for determining the request path. <p>Most web server environments pass the requested path to the application using environment variables, from which Catalyst has to reconstruct the request base (i.e. the top level path to / in the application, exposed as &quot;$c-&gt;request-&gt;base&quot;) and the request path below that base.</p> <p>There are two methods of doing this, both of which have advantages and disadvantages. Which method is used is determined by the &quot;$c-&gt;config(use_request_uri_for_path)&quot; setting (which can either be true or false).</p> </li>
</ul> <dl> 
<dt>use_request_uri_for_path =&gt; 0</dt> 
<dd>This is the default (and the) traditional method that Catalyst has used for determining the path information. The path is generated from a combination of the &quot;PATH_INFO&quot; and &quot;SCRIPT_NAME&quot; environment variables. The allows the application to behave correctly when &quot;mod_rewrite&quot; is being used to redirect requests into the application, as these variables are adjusted by mod_rewrite to take account for the redirect. <p>However this method has the major disadvantage that it is impossible to correctly decode some elements of the path, as RFC 3875 says: &quot;&quot;Unlike a URI path, the PATH_INFO is not URL-encoded, and cannot contain path-segment parameters.&quot;&quot; This means PATH_INFO is <b>always</b> decoded, and therefore Catalyst can't distinguish / vs %2F in paths (in addition to other encoded values).</p> </dd> 
<dt>use_request_uri_for_path =&gt; 1</dt> 
<dd>This method uses the &quot;REQUEST_URI&quot; and &quot;SCRIPT_NAME&quot; environment variables. As &quot;REQUEST_URI&quot; is never decoded, this means that applications using this mode can correctly handle URIs including the %2F character (i.e. with &quot;AllowEncodedSlashes&quot; set to &quot;On&quot; in Apache). <p>Given that this method of path resolution is provably more correct, it is recommended that you use this unless you have a specific need to deploy your application in a non-standard environment, and you are aware of the implications of not being able to handle encoded URI paths correctly.</p> <p>However it also means that in a number of cases when the app isn't installed directly at a path, but instead is having paths rewritten into it (e.g. as a .cgi/fcgi in a public_html directory, with mod_rewrite in a .htaccess file, or when SSI is used to rewrite pages into the app, or when sub-paths of the app are exposed at other URIs than that which the app is 'normally' based at with &quot;mod_rewrite&quot;), the resolution of &quot;$c-&gt;request-&gt;base&quot; will be incorrect.</p> </dd>
</dl> 
<ul> <li>&quot;using_frontend_proxy&quot; - See &quot;PROXY SUPPORT&quot;.</li> <li>&quot;using_frontend_proxy_path&quot; - Enabled Plack::Middleware::ReverseProxyPath on your application (if installed, otherwise log an error). This is useful if your application is not running on the 'root' (or /) of your host server. <b>NOTE</b> if you use this feature you should add the required middleware to your project dependency list since its not automatically a dependency of Catalyst. This has been done since not all people need this feature and we wish to restrict the growth of Catalyst dependencies.</li> <li>&quot;encoding&quot; - See &quot;ENCODING&quot; <p>This now defaults to 'UTF-8'. You my turn it off by setting this configuration value to undef.</p> </li> <li>&quot;abort_chain_on_error_fix&quot; <p>Defaults to true.</p> <p>When there is an error in an action chain, the default behavior is to abort the processing of the remaining actions to avoid running them when the application is in an unexpected state.</p> <p>Before version 5.90070, the default used to be false. To keep the old behaviour, you can explicitly set the value to false. E.g.</p>  <pre>    __PACKAGE__-&gt;config(abort_chain_on_error_fix =&gt; 0);
    </pre> <p>If this setting is set to false, then the remaining actions are performed and the error is caught at the end of the chain.</p> </li> <li>&quot;use_hash_multivalue_in_request&quot; <p>In Catalyst::Request the methods &quot;query_parameters&quot;, &quot;body_parametes&quot; and &quot;parameters&quot; return a hashref where values might be scalar or an arrayref depending on the incoming data. In many cases this can be undesirable as it leads one to writing defensive code like the following:</p>  <pre>    my ($val) = ref($c-&gt;req-&gt;parameters-&gt;{a}) ?
      @{$c-&gt;req-&gt;parameters-&gt;{a}} :
        $c-&gt;req-&gt;parameters-&gt;{a};
    </pre> <p>Setting this configuration item to true will make Catalyst populate the attributes underlying these methods with an instance of Hash::MultiValue which is used by Plack::Request and others to solve this very issue. You may prefer this behavior to the default, if so enable this option (be warned if you enable it in a legacy application we are not sure if it is completely backwardly compatible).</p> </li> <li>&quot;skip_complex_post_part_handling&quot; <p>When creating body parameters from a POST, if we run into a multipart POST that does not contain uploads, but instead contains inlined complex data (very uncommon) we cannot reliably convert that into field =&gt; value pairs. So instead we create an instance of Catalyst::Request::PartData. If this causes issue for you, you can disable this by setting &quot;skip_complex_post_part_handling&quot; to true (default is false).</p> </li> <li>&quot;skip_body_param_unicode_decoding&quot; <p>Generally we decode incoming POST params based on your declared encoding (the default for this is to decode UTF-8). If this is causing you trouble and you do not wish to turn all encoding support off (with the &quot;encoding&quot; configuration parameter) you may disable this step atomically by setting this configuration parameter to true.</p> </li> <li>&quot;do_not_decode_query&quot; <p>If true, then do not try to character decode any wide characters in your request URL query or keywords. Most readings of the relevant specifications suggest these should be UTF-* encoded, which is the default that Catalyst will use, however if you are creating a lot of URLs manually or have external evil clients, this might cause you trouble. If you find the changes introduced in Catalyst version 5.90080+ break some of your query code, you may disable the UTF-8 decoding globally using this configuration.</p> <p>This setting takes precedence over &quot;default_query_encoding&quot;</p> </li> <li>&quot;do_not_check_query_encoding&quot; <p>Catalyst versions 5.90080 - 5.90106 would decode query parts of an incoming request but would not raise an exception when the decoding failed due to incorrect unicode. It now does, but if this change is giving you trouble you may disable it by setting this configuration to true.</p> </li> <li>&quot;default_query_encoding&quot; <p>By default we decode query and keywords in your request URL using UTF-8, which is our reading of the relevant specifications. This setting allows one to specify a fixed value for how to decode your query. You might need this if you are doing a lot of custom encoding of your URLs and not using UTF-8.</p> </li> <li>&quot;use_chained_args_0_special_case&quot; <p>In older versions of Catalyst, when more than one action matched the same path AND all those matching actions declared <b>Args</b>(0), we'd break the tie by choosing the first action defined. We now normalized how <b>Args</b>(0) works so that it follows the same rule as Args(N), which is to say when we need to break a tie we choose the LAST action defined. If this breaks your code and you don't have time to update to follow the new normalized approach, you may set this value to true and it will globally revert to the original chaining behavior.</p> </li> <li>&quot;psgi_middleware&quot; - See &quot;PSGI MIDDLEWARE&quot;.</li> <li>&quot;data_handlers&quot; - See &quot;DATA HANDLERS&quot;.</li> <li>&quot;stats_class_traits&quot; <p>An arrayref of Moose::Roles that get composed into your stats class.</p> </li> <li>&quot;request_class_traits&quot; <p>An arrayref of Moose::Roles that get composed into your request class.</p> </li> <li>&quot;response_class_traits&quot; <p>An arrayref of Moose::Roles that get composed into your response class.</p> </li> <li>&quot;inject_components&quot; <p>A Hashref of Catalyst::Component subclasses that are 'injected' into configuration. For example:</p>  <pre>    MyApp-&gt;config({
      inject_components =&gt; {
        'Controller::Err' =&gt; { from_component =&gt; 'Local::Controller::Errors' },
        'Model::Zoo' =&gt; { from_component =&gt; 'Local::Model::Foo' },
        'Model::Foo' =&gt; { from_component =&gt; 'Local::Model::Foo', roles =&gt; ['TestRole'] },
      },
      'Controller::Err' =&gt; { a =&gt; 100, b=&gt;200, namespace=&gt;'error' },
      'Model::Zoo' =&gt; { a =&gt; 2 },
      'Model::Foo' =&gt; { a =&gt; 100 },
    });
    </pre> <p>Generally Catalyst looks for components in your Model/View or Controller directories. However for cases when you which to use an existing component and you don't need any customization (where for when you can apply a role to customize it) you may inject those components into your application. Please note any configuration should be done 'in the normal way', with a key under configuration named after the component affix, as in the above example.</p> <p>Using this type of injection allows you to construct significant amounts of your application with only configuration!. This may or may not lead to increased code understanding.</p> <p>Please not you may also call the -&gt;inject_components application method as well, although you must do so BEFORE setup.</p> </li>
</ul> <h2>EXCEPTIONS</h2>
<p>Generally when you throw an exception inside an Action (or somewhere in your stack, such as in a model that an Action is calling) that exception is caught by Catalyst and unless you either catch it yourself (via eval or something like Try::Tiny or by reviewing the &quot;error&quot; stack, it will eventually reach &quot;finalize_errors&quot; and return either the debugging error stack page, or the default error page. However, if your exception can be caught by Plack::Middleware::HTTPExceptions, Catalyst will instead rethrow it so that it can be handled by that middleware (which is part of the default middleware). For example this would allow</p>

<pre>    use HTTP::Throwable::Factory 'http_throw';
    sub throws_exception :Local {
      my ($self, $c) = @_;
      http_throw(SeeOther =&gt; { location =&gt;
        $c-&gt;uri_for($self-&gt;action_for('redirect')) });
    }
</pre> <h2>INTERNAL ACTIONS</h2>
<p>Catalyst uses internal actions like &quot;_DISPATCH&quot;, &quot;_BEGIN&quot;, &quot;_AUTO&quot;, &quot;_ACTION&quot;, and &quot;_END&quot;. These are by default not shown in the private action table, but you can make them visible with a config parameter.</p>

<pre>    MyApp-&gt;config(show_internal_actions =&gt; 1);
</pre> <h2>ON-DEMAND PARSER</h2>
<p>The request body is usually parsed at the beginning of a request, but if you want to handle input yourself, you can enable on-demand parsing with a config parameter.</p>

<pre>    MyApp-&gt;config(parse_on_demand =&gt; 1);
</pre> <h2>PROXY SUPPORT</h2>
<p>Many production servers operate using the common double-server approach, with a lightweight frontend web server passing requests to a larger backend server. An application running on the backend server must deal with two problems: the remote user always appears to be 127.0.0.1 and the server's hostname will appear to be &quot;localhost&quot; regardless of the virtual host that the user connected through.</p>
<p>Catalyst will automatically detect this situation when you are running the frontend and backend servers on the same machine. The following changes are made to the request.</p>

<pre>    $c-&gt;req-&gt;address is set to the user's real IP address, as read from
    the HTTP X-Forwarded-For header.
    The host value for $c-&gt;req-&gt;base and $c-&gt;req-&gt;uri is set to the real
    host, as read from the HTTP X-Forwarded-Host header.
</pre>
<p>Additionally, you may be running your backend application on an insecure connection (port 80) while your frontend proxy is running under SSL. If there is a discrepancy in the ports, use the HTTP header &quot;X-Forwarded-Port&quot; to tell Catalyst what port the frontend listens on. This will allow all URIs to be created properly.</p>
<p>In the case of passing in:</p>

<pre>    X-Forwarded-Port: 443
</pre>
<p>All calls to &quot;uri_for&quot; will result in an https link, as is expected.</p>
<p>Obviously, your web server must support these headers for this to work.</p>
<p>In a more complex server farm environment where you may have your frontend proxy server(s) on different machines, you will need to set a configuration option to tell Catalyst to read the proxied data from the headers.</p>

<pre>    MyApp-&gt;config(using_frontend_proxy =&gt; 1);
</pre>
<p>If you do not wish to use the proxy support at all, you may set:</p>

<pre>    MyApp-&gt;config(ignore_frontend_proxy =&gt; 1);
</pre> <h3>Note about psgi files</h3>
<p>Note that if you supply your own .psgi file, calling &quot;MyApp-&gt;psgi_app(@_);&quot;, then <b>this will not happen automatically</b>.</p>
<p>You either need to apply Plack::Middleware::ReverseProxy yourself in your psgi, for example:</p>

<pre>    builder {
        enable &quot;Plack::Middleware::ReverseProxy&quot;;
        MyApp-&gt;psgi_app
    };
</pre>
<p>This will unconditionally add the ReverseProxy support, or you need to call &quot;$app = MyApp-&gt;apply_default_middlewares($app)&quot; (to conditionally apply the support depending upon your config).</p>
<p>See Catalyst::PSGI for more information.</p> <h2>THREAD SAFETY</h2>
<p>Catalyst has been tested under Apache 2's threading &quot;mpm_worker&quot;, &quot;mpm_winnt&quot;, and the standalone forking HTTP server on Windows. We believe the Catalyst core to be thread-safe.</p>
<p>If you plan to operate in a threaded environment, remember that all other modules you are using must also be thread-safe. Some modules, most notably DBD::SQLite, are not thread-safe.</p> <h2>DATA HANDLERS</h2>
<p>The Catalyst::Request object uses HTTP::Body to populate 'classic' HTML form parameters and URL search query fields. However it has become common for various alternative content types to be PUT or POSTed to your controllers and actions. People working on RESTful APIs, or using AJAX often use JSON, XML and other content types when communicating with an application server. In order to better support this use case, Catalyst defines a global configuration option, &quot;data_handlers&quot;, which lets you associate a content type with a coderef that parses that content type into something Perl can readily access.</p>

<pre>    package MyApp::Web;
    use Catalyst;
    use JSON::MaybeXS;
    __PACKAGE__-&gt;config(
      data_handlers =&gt; {
        'application/json' =&gt; sub { local $/; decode_json $_-&gt;getline },
      },
      ## Any other configuration.
    );
    __PACKAGE__-&gt;setup;
</pre>
<p>By default Catalyst comes with a generic JSON data handler similar to the example given above, which uses JSON::MaybeXS to provide either JSON::PP (a pure Perl, dependency free JSON parser) or Cpanel::JSON::XS if you have it installed (if you want the faster XS parser, add it to you project Makefile.PL or dist.ini, cpanfile, etc.)</p>
<p>The &quot;data_handlers&quot; configuration is a hashref whose keys are HTTP Content-Types (matched against the incoming request type using a regexp such as to be case insensitive) and whose values are coderefs that receive a localized version of $_ which is a filehandle object pointing to received body.</p>
<p>This feature is considered an early access release and we reserve the right to alter the interface in order to provide a performant and secure solution to alternative request body content. Your reports welcomed!</p> <h2>PSGI MIDDLEWARE</h2>
<p>You can define middleware, defined as Plack::Middleware or a compatible interface in configuration. Your middleware definitions are in the form of an arrayref under the configuration key &quot;psgi_middleware&quot;. Here's an example with details to follow:</p>

<pre>    package MyApp::Web;
    use Catalyst;
    use Plack::Middleware::StackTrace;
    my $stacktrace_middleware = Plack::Middleware::StackTrace-&gt;new;
    __PACKAGE__-&gt;config(
      'psgi_middleware', [
        'Debug',
        '+MyApp::Custom',
        $stacktrace_middleware,
        'Session' =&gt; {store =&gt; 'File'},
        sub {
          my $app = shift;
          return sub {
            my $env = shift;
            $env-&gt;{myapp.customkey} = 'helloworld';
            $app-&gt;($env);
          },
        },
      ],
    );
    __PACKAGE__-&gt;setup;
</pre>
<p>So the general form is:</p>

<pre>    __PACKAGE__-&gt;config(psgi_middleware =&gt; \@middleware_definitions);
</pre>
<p>Where @middleware is one or more of the following, applied in the REVERSE of the order listed (to make it function similarly to Plack::Builder:</p>
<p>Alternatively, you may also define middleware by calling the &quot;setup_middleware&quot; package method:</p>

<pre>    package MyApp::Web;
    use Catalyst;
    __PACKAGE__-&gt;setup_middleware( \@middleware_definitions);
    __PACKAGE__-&gt;setup;
</pre>
<p>In the case where you do both (use 'setup_middleware' and configuration) the package call to setup_middleware will be applied earlier (in other words its middleware will wrap closer to the application). Keep this in mind since in some cases the order of middleware is important.</p>
<p>The two approaches are not exclusive.</p>
<dl> 
<dt>Middleware Object</dt> 
<dd>An already initialized object that conforms to the Plack::Middleware specification:  <pre>    my $stacktrace_middleware = Plack::Middleware::StackTrace-&gt;new;
    __PACKAGE__-&gt;config(
      'psgi_middleware', [
        $stacktrace_middleware,
      ]);
    </pre> </dd> 
<dt>coderef</dt> 
<dd>A coderef that is an inlined middleware:  <pre>    __PACKAGE__-&gt;config(
      'psgi_middleware', [
        sub {
          my $app = shift;
          return sub {
            my $env = shift;
            if($env-&gt;{PATH_INFO} =~m/forced/) {
              Plack::App::File
                -&gt;new(file=&gt;TestApp-&gt;path_to(qw/share static forced.txt/))
                -&gt;call($env);
            } else {
              return $app-&gt;($env);
            }
         },
      },
    ]);
    </pre> </dd> 
<dt>a scalar</dt> 
<dd>We assume the scalar refers to a namespace after normalizing it using the following rules: <p>(1) If the scalar is prefixed with a &quot;+&quot; (as in &quot;+MyApp::Foo&quot;) then the full string is assumed to be 'as is', and we just install and use the middleware.</p> <p>(2) If the scalar begins with &quot;Plack::Middleware&quot; or your application namespace (the package name of your Catalyst application subclass), we also assume then that it is a full namespace, and use it.</p> <p>(3) Lastly, we then assume that the scalar is a partial namespace, and attempt to resolve it first by looking for it under your application namespace (for example if you application is &quot;MyApp::Web&quot; and the scalar is &quot;MyMiddleware&quot;, we'd look under &quot;MyApp::Web::Middleware::MyMiddleware&quot;) and if we don't find it there, we will then look under the regular Plack::Middleware namespace (i.e. for the previous we'd try &quot;Plack::Middleware::MyMiddleware&quot;). We look under your application namespace first to let you 'override' common Plack::Middleware locally, should you find that a good idea.</p> <p>Examples:</p>  <pre>    package MyApp::Web;
    __PACKAGE__-&gt;config(
      'psgi_middleware', [
        'Debug',  ## MyAppWeb::Middleware::Debug-&gt;wrap or Plack::Middleware::Debug-&gt;wrap
        'Plack::Middleware::Stacktrace', ## Plack::Middleware::Stacktrace-&gt;wrap
        '+MyApp::Custom',  ## MyApp::Custom-&gt;wrap
      ],
    );
    </pre> </dd> 
<dt>a scalar followed by a hashref</dt> 
<dd>Just like the previous, except the following &quot;HashRef&quot; is used as arguments to initialize the middleware object.  <pre>    __PACKAGE__-&gt;config(
      'psgi_middleware', [
         'Session' =&gt; {store =&gt; 'File'},
    ]);
    </pre> </dd>
</dl>
<p>Please see PSGI for more on middleware.</p> <h2>ENCODING</h2>
<p>Starting in Catalyst version 5.90080 encoding is automatically enabled and set to encode all body responses to UTF8 when possible and applicable. Following is documentation on this process. If you are using an older version of Catalyst you should review documentation for that version since a lot has changed.</p>
<p>By default encoding is now 'UTF-8'. You may turn it off by setting the encoding configuration to undef.</p>

<pre>    MyApp-&gt;config(encoding =&gt; undef);
</pre>
<p>This is recommended for temporary backwards compatibility only.</p>
<p>To turn it off for a single request use the clear_encoding method to turn off encoding for this request. This can be useful when you are setting the body to be an arbitrary block of bytes, especially if that block happens to be a block of UTF8 text.</p>
<p>Encoding is automatically applied when the content-type is set to a type that can be encoded. Currently we encode when the content type matches the following regular expression:</p>

<pre>    $content_type =~ /^text|xml$|javascript$/
</pre>
<p>Encoding is set on the application, but it is copied to the context object so that you can override it on a request basis.</p>
<p>Be default we don't automatically encode 'application/json' since the most common approaches to generating this type of response (Either via Catalyst::View::JSON or Catalyst::Action::REST) will do so already and we want to avoid double encoding issues.</p>
<p>If you are producing JSON response in an unconventional manner (such as via a template or manual strings) you should perform the UTF8 encoding manually as well such as to conform to the JSON specification.</p>
<p>NOTE: We also examine the value of $c-&gt;response-&gt;content_encoding. If you set this (like for example 'gzip', and manually gzipping the body) we assume that you have done all the necessary encoding yourself, since we cannot encode the gzipped contents. If you use a plugin like Catalyst::Plugin::Compress you need to update to a modern version in order to have this function correctly with the new UTF8 encoding code, or you can use Plack::Middleware::Deflater or (probably best) do your compression on a front end proxy.</p> <h3>Methods</h3>
<dl> 
<dt>encoding</dt> 
<dd>Returns an instance of an &quot;Encode&quot; encoding  <pre>    print $c-&gt;encoding-&gt;name
    </pre> </dd> 
<dt>handle_unicode_encoding_exception ($exception_context)</dt> 
<dd>Method called when decoding process for a request fails. <p>An $exception_context hashref is provided to allow you to override the behaviour of your application when given data with incorrect encodings.</p> <p>The default method throws exceptions in the case of invalid request parameters (resulting in a 500 error), but ignores errors in upload filenames.</p> <p>The keys passed in the $exception_context hash are:</p> </dd>
</dl> <dl> 
<dt>param_value</dt> 
<dd>The value which was not able to be decoded.</dd> 
<dt>error_msg</dt> 
<dd>The exception received from Encode.</dd> 
<dt>encoding_step</dt> 
<dd>What type of data was being decoded. Valid values are (currently) &quot;params&quot; - for request parameters / arguments / captures and &quot;uploads&quot; - for request upload filenames.</dd>
</dl>  <h2>SUPPORT</h2>
<p>IRC:</p>

<pre>    Join #catalyst on irc.perl.org.
</pre>
<p>Mailing Lists:</p>

<pre>    http://lists.scsys.co.uk/cgi-bin/mailman/listinfo/catalyst
    http://lists.scsys.co.uk/cgi-bin/mailman/listinfo/catalyst-dev
</pre>
<p>Web:</p>

<pre>    http://catalyst.perl.org
</pre>
<p>Wiki:</p>

<pre>    http://dev.catalyst.perl.org
</pre> <h2>SEE ALSO</h2> <h3>Task::Catalyst - All you need to start with Catalyst</h3> <h3>Catalyst::Manual - The Catalyst Manual</h3> <h3>Catalyst::Component, Catalyst::Controller - Base classes for components</h3> <h3>Catalyst::Engine - Core engine</h3> <h3>Catalyst::Log - Log class.</h3> <h3>Catalyst::Request - Request object</h3> <h3>Catalyst::Response - Response object</h3> <h3>Catalyst::Test - The test suite.</h3> <h2>PROJECT FOUNDER</h2>
<p>sri: Sebastian Riedel &lt;sri@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>abw: Andy Wardley</p>
<p>acme: Leon Brocard &lt;leon@astray.com&gt;</p>
<p>abraxxa: Alexander Hartmaier &lt;abraxxa@cpan.org&gt;</p>
<p>andrewalker: André Walker &lt;andre@cpan.org&gt;</p>
<p>Andrew Bramble</p>
<p>Andrew Ford &lt;A.Ford@ford-mason.co.uk&gt;</p>
<p>Andrew Ruthven</p>
<p>andyg: Andy Grundman &lt;andy@hybridized.org&gt;</p>
<p>audreyt: Audrey Tang</p>
<p>bricas: Brian Cassidy &lt;bricas@cpan.org&gt;</p>
<p>Caelum: Rafael Kitover &lt;rkitover@io.com&gt;</p>
<p>chansen: Christian Hansen</p>
<p>Chase Venters &lt;chase.venters@gmail.com&gt;</p>
<p>chicks: Christopher Hicks</p>
<p>Chisel Wright &lt;pause@herlpacker.co.uk&gt;</p>
<p>Danijel Milicevic &lt;me@danijel.de&gt;</p>
<p>davewood: David Schmidt &lt;davewood@cpan.org&gt;</p>
<p>David Kamholz &lt;dkamholz@cpan.org&gt;</p>
<p>David Naughton &lt;naughton@umn.edu&gt;</p>
<p>David E. Wheeler</p>
<p>dhoss: Devin Austin &lt;dhoss@cpan.org&gt;</p>
<p>dkubb: Dan Kubb &lt;dan.kubb-cpan@onautopilot.com&gt;</p>
<p>Drew Taylor</p>
<p>dwc: Daniel Westermann-Clark &lt;danieltwc@cpan.org&gt;</p>
<p>esskar: Sascha Kiefer</p>
<p>fireartist: Carl Franks &lt;cfranks@cpan.org&gt;</p>
<p>frew: Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux@gmail.com&gt;</p>
<p>gabb: Danijel Milicevic</p>
<p>Gary Ashton Jones</p>
<p>Gavin Henry &lt;ghenry@perl.me.uk&gt;</p>
<p>Geoff Richards</p>
<p>groditi: Guillermo Roditi &lt;groditi@gmail.com&gt;</p>
<p>hobbs: Andrew Rodland &lt;andrew@cleverdomain.org&gt;</p>
<p>ilmari: Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</p>
<p>jcamacho: Juan Camacho</p>
<p>jester: Jesse Sheidlower &lt;jester@panix.com&gt;</p>
<p>jhannah: Jay Hannah &lt;jay@jays.net&gt;</p>
<p>Jody Belka</p>
<p>Johan Lindstrom</p>
<p>jon: Jon Schutz &lt;jjschutz@cpan.org&gt;</p>
<p>Jonathan Rockway &lt;jrockway@cpan.org&gt;</p>
<p>Kieren Diment &lt;kd@totaldatasolution.com&gt;</p>
<p>konobi: Scott McWhirter &lt;konobi@cpan.org&gt;</p>
<p>marcus: Marcus Ramberg &lt;mramberg@cpan.org&gt;</p>
<p>miyagawa: Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>mgrimes: Mark Grimes &lt;mgrimes@cpan.org&gt;</p>
<p>mst: Matt S. Trout &lt;mst@shadowcatsystems.co.uk&gt;</p>
<p>mugwump: Sam Vilain</p>
<p>naughton: David Naughton</p>
<p>ningu: David Kamholz &lt;dkamholz@cpan.org&gt;</p>
<p>nothingmuch: Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p>
<p>numa: Dan Sully &lt;daniel@cpan.org&gt;</p>
<p>obra: Jesse Vincent</p>
<p>Octavian Rasnita</p>
<p>omega: Andreas Marienborg</p>
<p>Oleg Kostyuk &lt;cub.uanic@gmail.com&gt;</p>
<p>phaylon: Robert Sedlacek &lt;phaylon@dunkelheit.at&gt;</p>
<p>rafl: Florian Ragwitz &lt;rafl@debian.org&gt;</p>
<p>random: Roland Lammel &lt;lammel@cpan.org&gt;</p>
<p>revmischa: Mischa Spiegelmock &lt;revmischa@cpan.org&gt;</p>
<p>Robert Sedlacek &lt;rs@474.at&gt;</p>
<p>rrwo: Robert Rothenberg &lt;rrwo@cpan.org&gt;</p>
<p>SpiceMan: Marcel Montes</p>
<p>sky: Arthur Bergman</p>
<p>szbalint: Balint Szilakszi &lt;szbalint@cpan.org&gt;</p>
<p>t0m: Tomas Doran &lt;bobtfish@bobtfish.net&gt;</p>
<p>Ulf Edvinsson</p>
<p>vanstyn: Henry Van Styn &lt;vanstyn@cpan.org&gt;</p>
<p>Viljo Marrandi &lt;vilts@yahoo.com&gt;</p>
<p>Will Hawes &lt;info@whawes.co.uk&gt;</p>
<p>willert: Sebastian Willert &lt;willert@cpan.org&gt;</p>
<p>wreis: Wallace Reis &lt;wreis@cpan.org&gt;</p>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p>
<p>rainboxx: Matthias Dietrich &lt;perl@rainboxx.de&gt;</p>
<p>dd070: Dhaval Dhanani &lt;dhaval070@gmail.com&gt;</p>
<p>Upasana &lt;me@upasana.me&gt;</p>
<p>John Napiorkowski (jnap) &lt;jjnapiork@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2015, the above named PROJECT FOUNDER and CONTRIBUTORS.</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
