---
title: "Dancer::Cookbook(3)"
name: "dancer-cookbook"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-cookbook/"
description: "Dancer::Cookbook – a quick-start guide to the Dancer web framework"
---

<p>Dancer::Cookbook – a quick-start guide to the Dancer web framework</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>A quick-start guide with examples to get you up and running with the Dancer web framework.</p> <h2>BEGINNER'S DANCE</h2> <h3>Your first Dancer web app</h3>
<p>Dancer has been designed to be easy to work with. It's trivial to write a simple web app, but still has the power to work with larger projects. To start with, let's make an incredibly simple &quot;Hello World&quot; example:</p>

<pre>    #!/usr/bin/perl
    use Dancer;
    get '/hello/:name' =&gt; sub {
        return &quot;Why, hello there &quot; . params-&gt;{name};
    };
    dance;
</pre>
<p>Yes, the above is a fully-functioning web app; running that script will launch a webserver listening on the default port (3000). Now you can make a request</p>

<pre>    $ curl http://localhost:3000/hello/Bob
    Why, hello there Bob
</pre>
<p>(or the name of the machine you ran it on, if it's not your local system), and it will say hello. The &quot;:name&quot; part is a named parameter within the route specification whose value is made available through &quot;params&quot; - more on that later.</p>
<p>Note that you don't need to use the &quot;strict&quot; and &quot;warnings&quot; pragma, they are already loaded by Dancer. (If you don't want the &quot;warnings&quot; pragma (which can lead to undesired warnings about use of undef values, for example), then set the import_warnings setting to a false value.</p> <h3>Starting a Dancer project</h3>
<p>The first simple example is fine for trivial projects, but for anything more complex you'll want a more maintainable solution - enter the &quot;dancer&quot; helper script, which will build the framework of your application with a single command:</p>

<pre>    $ dancer -a mywebapp
    + mywebapp
    + mywebapp/bin
    + mywebapp/bin/app.pl
    + mywebapp/config.yml
    + mywebapp/environments
    + mywebapp/environments/development.yml
    + mywebapp/environments/production.yml
    + mywebapp/views
    + mywebapp/views/index.tt
    + mywebapp/views/layouts
    + mywebapp/views/layouts/main.tt
    + mywebapp/MANIFEST.SKIP
    + mywebapp/lib
    + mywebapp/lib/mywebapp.pm
    + mywebapp/public
    + mywebapp/public/css
    + mywebapp/public/css/style.css
    + mywebapp/public/css/error.css
    + mywebapp/public/images
    + mywebapp/public/500.html
    + mywebapp/public/404.html
    + mywebapp/public/dispatch.fcgi
    + mywebapp/public/dispatch.cgi
    + mywebapp/public/javascripts
    + mywebapp/public/javascripts/jquery.min.js
    + mywebapp/t
    + mywebapp/t/002_index_route.t
    + mywebapp/t/001_base.t
    + mywebapp/Makefile.PL
</pre>
<p>As you can see, it creates a directory named after the name of the app, along with a configuration file, a views directory (where your templates and layouts will live), an environments directory (where environment-specific settings live), a module containing the actual guts of your application, a script to start it - or to run your web app via Plack/PSGI - more on that later.</p> <h2>DANCE ROUTINES: ROUTES</h2> <h3>Declaring routes</h3>
<p>To control what happens when a web request is received by your webapp, you'll need to declare &quot;routes&quot;. A route declaration indicates for which HTTP method(s) it is valid, the path it matches (e.g. /foo/bar), and a coderef to execute, which returns the response.</p>

<pre>    get '/hello/:name' =&gt; sub {
        return &quot;Hi there &quot; . params-&gt;{name};
    };
</pre>
<p>The above route specifies that, for GET requests to '/hello/...', the code block provided should be executed.</p> <h3>Handling multiple HTTP request methods</h3>
<p>Routes can use &quot;any&quot; to match all, or a specified list of HTTP methods.</p>
<p>The following will match any HTTP request to the path /myaction:</p>

<pre>    any '/myaction' =&gt; sub {
        # code
    }
</pre>
<p>The following will match GET or POST requests to /myaction:</p>

<pre>    any ['get', 'post'] =&gt; '/myaction' =&gt; sub {
        # code
    };
</pre>
<p>For convenience, any route which matches GET requests will also match HEAD requests.</p> <h3>Retrieving request parameters</h3>
<p>The params keyword returns a hashref of request parameters; these will be parameters supplied on the query string, within the path itself (with named placeholders), and, for HTTP POST requests, the content of the POST body.</p> <h3>Named parameters in route path declarations</h3>
<p>As seen above, you can use &quot;:somename&quot; in a route's path to capture part of the path; this will become available by calling params.</p>
<p>So, for a web app where you want to display information on a company, you might use something like:</p>

<pre>    get '/company/view/:companyid' =&gt; sub {
        my $company_id = params-&gt;{companyid};
        # Look up the company and return appropriate page
    };
</pre> <h3>Wildcard path matching and splat</h3>
<p>You can also declare wildcards in a path, and retrieve the values they matched with the splat keyword:</p>

<pre>    get '/*/*' =&gt; sub {
        my ($action, $id) = splat;
        if (my $action eq 'view') {
            return display_item($id);
        } elsif ($action eq 'delete') {
            return delete_item($id);
        } else {
            status 'not_found';
            return &quot;What?&quot;;
        }
    };
</pre> <h3>Before hooks - processed before a request</h3>
<p>A before hook declares code which should be handled before a request is passed to the appropriate route.</p>

<pre>    hook 'before' =&gt; sub {
        var note =&gt; 'Hi there';
        request-&gt;path_info('/foo/oversee')
    };
    get '/foo/*' =&gt; sub {
        my ($match) = splat; # 'oversee';
        vars-&gt;{note}; # 'Hi there'
    };
</pre>
<p>The above declares a before hook which uses &quot;var&quot; to set a variable which will later be available within the route handler, then amends the path of the request to &quot;/foo/oversee&quot;; this means that, whatever path was requested, it will be treated as though the path requested was &quot;/foo/oversee&quot;.</p> <h3>Default route</h3>
<p>In case you want to avoid a <i>404 error</i>, or handle multiple routes in the same way and you don't feel like configuring all of them, you can set up a default route handler.</p>
<p>The default route handler will handle any request that doesn't get served by any other route.</p>
<p>All you need to do is set up the following route as the <b>last</b> route:</p>

<pre>    any qr{.*} =&gt; sub {
        status 'not_found';
        template 'special_404', { path =&gt; request-&gt;path };
    };
</pre>
<p>Then you can set up the template as such:</p>

<pre>    You tried to reach &lt;% path %&gt;, but it is unavailable at the moment.
    Please try again or contact us at our email at &lt;...&gt;.
</pre> <h3>Using the auto_page feature for automatic route creation</h3>
<p>For simple &quot;static&quot; pages, you can simply enable the &quot;auto_page&quot; config setting; this means that you need not declare a route handler for those pages; if a request is for &quot;/foo/bar&quot;, Dancer will check for a matching view (e.g. &quot;/foo/bar.tt&quot; and render it with the default layout etc if found. For full details, see the documentation for the auto_page setting.</p> <h3>Why should I use the Ajax plugin</h3>
<p>As an Ajax query is just an HTTP query, it's similar to a GET or POST route. You may ask yourself why you may want to use the &quot;ajax&quot; keyword (from the Dancer::Plugin::Ajax plugin) instead of a simple &quot;get&quot;.</p>
<p>Let's say you have a path like '/user/:user' in your application. You may want to be able to serve this page, with a layout and HTML content. But you may also want to be able to call this same url from a javascript query using Ajax.</p>
<p>So, instead of having the following code:</p>

<pre>    get '/user/:user' =&gt; sub {
         if (request-&gt;is_ajax) {
             # create xml, set headers to text/xml, blablabla
              header('Content-Type' =&gt; 'text/xml');
              header('Cache-Control' =&gt;  'no-store, no-cache, must-revalidate');
              to_xml({...})
         }else{
             template users, {....}
         }
    };
</pre>
<p>you can have</p>

<pre>    get '/user/:user' =&gt; sub {
        template users, {...}
    }
</pre>
<p>and</p>

<pre>    ajax '/user/:user' =&gt; sub {
         to_xml({...}, RootName =&gt; undef);
    }
</pre>
<p>Because it's an Ajax query you know you need to return XML content, so the content type of the response is set for you.</p> <h3>Using the prefix feature to split your application</h3>
<p>For better maintainability you may want to separate some of your application components to different packages. Let's say we have a simple web app with an admin section, and want to maintain this in a different package:</p>

<pre>    package myapp;
    use Dancer ':syntax';
    use myapp::admin;
    prefix undef;
    get '/' =&gt; sub {...};
    1;
    package myapp::admin;
    use Dancer ':syntax';
    prefix '/admin';
    get '/' =&gt; sub {...};
    1;
</pre>
<p>The following routes will be generated for us:</p>

<pre>    - get /
    - get /admin/
    - head /
    - head /admin/
</pre> <h2>MUSCLE MEMORY: STORING DATA</h2> <h3>Handling sessions</h3>
<p>It's common to want to use sessions to give your web applications state; for instance, allowing a user to log in, creating a session, and checking that session on subsequent requests.</p>
<p>To make use of sessions you must first enable the session engine. Pick the session engine you want to use, then declare it in your config file:</p>

<pre>    session: Simple
</pre>
<p>The Dancer::Session::Simple backend implements very simple in-memory session storage. This will be fast and useful for testing, but sessions do not persist between restarts of your app.</p>
<p>You can also use the Dancer::Session::YAML backend included with Dancer, which stores session data on disc in YAML files (since YAML is a nice human-readable format, it makes inspecting the contents of sessions a breeze):</p>

<pre>    session: YAML
</pre>
<p>Or, to enable session support from within your code,</p>

<pre>    set session =&gt; 'YAML';
</pre>
<p>(Controlling settings is best done from your config file, though). 'YAML' in the example is the session backend to use; this is shorthand for Dancer::Session::YAML. There are other session backends you may wish to use, for instance Dancer::Session::Memcache, but the YAML backend is a simple and easy to use example which stores session data in a YAML file in sessions).</p>
<p>You can then use the session keyword to manipulate the session:</p>
<p><i>Storing data in the session</i></p>
<p>Storing data in the session is as easy as:</p>

<pre>    session varname =&gt; 'value';
</pre>
<p><i>Retrieving data from the session</i></p>
<p>Retrieving data from the session is as easy as:</p>

<pre>    session('varname')
</pre>
<p>Or, alternatively,</p>

<pre>    session-&gt;{varname}
</pre>
<p><i>Controlling where sessions are stored</i></p>
<p>For disc-based session back ends like Dancer::Session::YAML, Dancer::Session::Storable etc, session files are written to the session dir specified by the &quot;session_dir&quot; setting, which defaults to &quot;appdir/sessions&quot;.</p>
<p>If you need to control where session files are created, you can do so quickly and easily within your config file. For example:</p>

<pre>    session_dir: /tmp/dancer-sessions
</pre>
<p>If the directory you specify does not exist, Dancer will attempt to create it for you.</p>
<p><i>Destroying a session</i></p>
<p>When you're done with your session, you can destroy it:</p>

<pre>    session-&gt;destroy
</pre> <h3>Sessions and logging in</h3>
<p>A common requirement is to check the user is logged in, and, if not, require them to log in before continuing.</p>
<p>This can easily be handled with a before hook to check their session:</p>

<pre>    hook 'before' =&gt; sub {
        if (! session('user') &amp;&amp; request-&gt;path_info !~ m{^/login}) {
            var requested_path =&gt; request-&gt;path_info;
            request-&gt;path_info('/login');
        }
    };
    get '/login' =&gt; sub {
        # Display a login page; the original URL they requested is available as
        # vars-&gt;{requested_path}, so could be put in a hidden field in the form
        template 'login', { path =&gt; vars-&gt;{requested_path} };
    };
    post '/login' =&gt; sub {
        # Validate the username and password they supplied
        if (params-&gt;{user} eq 'bob' &amp;&amp; params-&gt;{pass} eq 'letmein') {
            session user =&gt; params-&gt;{user};
            redirect params-&gt;{path} || '/';
        } else {
            redirect '/login?failed=1';
        }
    };
</pre>
<p>In your login page template, you'll want a text field named user, a password field named pass, and a hidden field named path, which will be populated with the path originally requested, so that it's sent back in the POST submission, and can be used by the post route to redirect onwards to the page originally requested once you're logged in.</p>
<p>Of course you'll probably want to validate your users against a database table, or maybe via IMAP/LDAP/SSH/POP3/local system accounts via PAM etc. Authen::Simple is probably a good starting point here!</p>
<p>A simple working example of handling authentication against a database table yourself (using Dancer::Plugin::Database which provides the &quot;database&quot; keyword, and Crypt::SaltedHash to handle salted hashed passwords (well, you wouldn't store your users' passwords in the clear, would you?)) follows:</p>

<pre>    post '/login' =&gt; sub {
        my $user = database-&gt;quick_select('users', 
            { username =&gt; params-&gt;{user} }
        );
        if (!$user) {
            warning &quot;Failed login for unrecognised user &quot; . params-&gt;{user};
            redirect '/login?failed=1';
        } else {
            if (Crypt::SaltedHash-&gt;validate($user-&gt;{password}, params-&gt;{pass}))
            {
                debug &quot;Password correct&quot;;
                # Logged in successfully
                session user =&gt; $user;
                redirect params-&gt;{path} || '/';
            } else {
                debug(&quot;Login failed - password incorrect for &quot; . params-&gt;{user});
                redirect '/login?failed=1';
            }
        }
    };
</pre>
<p><i>Retrieve complete hash stored in session</i></p>
<p>Get complete hash stored in session:</p>

<pre>    my $hash = session;
</pre> <h2>APPEARANCE</h2> <h3>Using templates - views and layouts</h3>
<p>Returning plain content is all well and good for examples or trivial apps, but soon you'll want to use templates to maintain separation between your code and your content. Dancer makes this easy.</p>
<p>Your route handlers can use the template keyword to render templates.</p>
<p><i>Views</i></p>
<p>It's possible to render the action's content with a template, this is called a view. The `appdir/views' directory is the place where views are located.</p>
<p>You can change this location by changing the setting 'views'.</p>
<p>By default, the internal template engine Dancer::Template::Simple is used, but you may want to upgrade to Template::Toolkit. If you do so, you have to enable this engine in your settings as explained in Dancer::Template::TemplateToolkit. If you do so, you'll also have to import the Template module in your application code.</p>
<p>Note that, by default, Dancer configures the Template::Toolkit engine to use &quot;&lt;% %&quot;&gt; brackets instead of its default &quot;[% %]&quot; brackets. You can change this by using the following in your config file:</p>

<pre>    template: template_toolkit
    engines:
        template_toolkit:
            start_tag: '[%'
            stop_tag: '%]'
</pre>
<p>All views must have a '.tt' extension. This may change in the future.</p>
<p>To render a view just call the &quot;template|Dancer/template&quot; keyword at the end of the action by giving the view name and the HASHREF of tokens to interpolate in the view (note that for convenience, the request, session, params and vars are automatically accessible in the view, named &quot;request&quot;, &quot;session&quot;, &quot;params&quot; and &quot;vars&quot;). For example:</p>

<pre>    hook 'before' =&gt; sub { var time =&gt; scalar(localtime) };
    get '/hello/:name' =&gt; sub {
        my $name = params-&gt;{name};
        template 'hello.tt', { name =&gt; $name };
    };
</pre>
<p>The template 'hello.tt' could contain, for example:</p>

<pre>    &lt;p&gt;Hi there, &lt;% name %&gt;!&lt;/p&gt;
    &lt;p&gt;You're using &lt;% request.user_agent %&gt;&lt;/p&gt;
    &lt;% IF session.username %&gt;
        &lt;p&gt;You're logged in as &lt;% session.username %&gt;
    &lt;% END %&gt;
    It's currently &lt;% vars.time %&gt;
</pre>
<p>For a full list of the tokens automatically added to your template (like &quot;session&quot;, &quot;request&quot; and &quot;vars&quot;, refer to Dancer::Template::Abstract).</p>
<p><i>Layouts</i></p>
<p>A layout is a special view, located in the 'layouts' directory (inside the views directory) which must have a token named 'content'. That token marks the place to render the action view. This lets you define a global layout for your actions, and have each individual view contain only the specific content. This is a good thing to avoid lots of needless duplication of HTML :)</p>
<p>Here is an example of a layout: &quot;views/layouts/main.tt&quot; :</p>

<pre>    &lt;html&gt;
        &lt;head&gt;...&lt;/head&gt;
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
<p>You can tell your app which layout to use with &quot;layout: name&quot; in the config file, or within your code:</p>

<pre>    set layout =&gt; 'main';
</pre>
<p>You can control which layout to use (or whether to use a layout at all) for a specific request without altering the layout setting by passing an options hashref as the third param to the template keyword:</p>

<pre>    template 'index.tt', {}, { layout =&gt; undef };
</pre>
<p>If your application is not mounted under root (<b>/</b>), you can use a before_template_render hook instead of hardcoding the path to your application for your css, images and javascript:</p>

<pre>    hook 'before_template_render' =&gt; sub {
        my $tokens = shift;
        $tokens-&gt;{uri_base} = request-&gt;base-&gt;path;
    };
</pre>
<p>Then in your layout, modify your css inclusion as follows:</p>

<pre>    &lt;link rel=&quot;stylesheet&quot; href=&quot;&lt;% uri_base %&gt;/css/style.css&quot; /&gt;
</pre>
<p>From now on, you can mount your application wherever you want, without any further modification of the css inclusion</p>
<p><i>template and unicode</i></p>
<p>If you use Plack and have some unicode problem with your Dancer application, don't forget to check if you have set your template engine to use unicode, and set the default charset to UTF-8. So, if you are using template toolkit, your config.yml will look like this:</p>

<pre>    charset: UTF-8
    engines:
      template_toolkit:
        ENCODING: utf8
</pre>
<p><i>TT's WRAPPER directive in Dancer (META variables, SETs)</i></p>
<p>Dancer already provides a WRAPPER-like ability, which we call a &quot;layout&quot;. The reason we do not use TT's WRAPPER (which also makes it incompatible with Dancer) is because not all template systems support it. Actually, most don't.</p>
<p>However, you might want to use it, and be able to define META variables and regular Template::Toolkit variables.</p>
<p>These few steps will get you there:</p>
<ul> <li>Disable the layout in Dancer <p>You can do this by simply commenting (or removing) the &quot;layout&quot; configuration in the <i>config.yml</i> file.</p> </li> <li>Use Template Toolkit template engine <p>Change the configuration of the template to Template Toolkit:</p>  <pre>    # in config.yml
    template: &quot;template_toolkit&quot;
    </pre> </li> <li>Tell the Template Toolkit engine who's your wrapper  <pre>    # in config.yml
    # ...
    engines:
        template_toolkit:
            WRAPPER: layouts/main.tt
    </pre> </li>
</ul>
<p>Done! Everything will work fine out of the box, including variables and META variables.</p> <h2>SETTING THE STAGE: CONFIGURATION AND LOGGING</h2> <h3>Configuration and environments</h3>
<p>Configuring a Dancer application can be done in many ways. The easiest one (and maybe the dirtiest) is to put all your settings statements at the top of your script, before calling the <b>dance()</b> method.</p>
<p>Other ways are possible. You can define all your settings in the file `appdir/config.yml'. For this, you must have installed the YAML module, and of course, write the config file in YAML.</p>
<p>That's better than the first option, but it's still not perfect as you can't switch easily from one environment to another without rewriting the config.yml file.</p>
<p>The better way is to have one config.yml file with default global settings, like the following:</p>

<pre>    # appdir/config.yml
    logger: 'file'
    layout: 'main'
</pre>
<p>And then write as many environment files as you like in &quot;appdir/environments&quot;. That way the appropriate environment config file will be loaded according to the running environment (if none is specified, it will be 'development').</p>
<p>Note that you can change the running environment using the &quot;--environment&quot; command line switch.</p>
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
</pre> <h3>Accessing configuration information from your app</h3>
<p>A Dancer application can use the 'config' keyword to easily access the settings within its config file, for instance:</p>

<pre>    get '/appname' =&gt; sub {
        return &quot;This is &quot; . config-&gt;{appname};
    };
</pre>
<p>This makes keeping your application's settings all in one place simple and easy. You shouldn't need to worry about implementing all that yourself :)</p> <h3>Accessing configuration information from a separate script</h3>
<p>You may well want to access your webapp's configuration from outside your webapp. You could, of course, use the YAML module of your choice and load your webapps's config.yml, but chances are that this is not convenient.</p>
<p>Use Dancer instead. Without any ado, magic or too big jumps, you can use the values from config.yml and some additional default values:</p>

<pre>        # bin/script1.pl
        use Dancer ':script';
        print &quot;template:&quot;.config-&gt;{template}.&quot;\n&quot;; #simple
        print &quot;log:&quot;.config-&gt;{log}.&quot;\n&quot;; #undef
</pre>
<p>Note that config-&gt;{log} should result in an undef error on a default scaffold since you did not load the environment and in the default scaffold log is defined in the environment and not in config.yml. Hence undef.</p>
<p>If you want to load an environment you need to tell Dancer where to look for it. One way to do so, is to tell Dancer where the webapp lives. From there Dancer deduces where the config.yml file is (typically $webapp/config.yml).</p>

<pre>        # bin/script2.pl
        use FindBin;
        use Cwd qw/realpath/;
        use Dancer ':script';
        #tell the Dancer where the app lives
        my $appdir=realpath( &quot;$FindBin::Bin/..&quot;);
        Dancer::Config::setting('appdir',$appdir);
        Dancer::Config::load();
        #getter
        print &quot;environment:&quot;.config-&gt;{environment}.&quot;\n&quot;; #development
        print &quot;log:&quot;.config-&gt;{log}.&quot;\n&quot;; #value from development environment
</pre>
<p>By default Dancer loads development environment (typically $webapp/environment/development.yml). In contrast to the example before, you do have a value from the development environment (environment/development.yml) now. Also note that in the above example Cwd and FindBin are used. They are likely to be already loaded by Dancer anyways, so it's not a big overhead. You could just as well hand over a simple path for the app if you like that better, e.g.:</p>

<pre>        Dancer::Config::setting('appdir','/path/to/app/dir');
</pre>
<p>If you want to load an environment other than the default, try this:</p>

<pre>        # bin/script2.pl
        use Dancer ':script';
        #tell the Dancer where the app lives
        Dancer::Config::setting('appdir','/path/to/app/dir');
        #which environment to load
        config-&gt;{environment}='production';
        Dancer::Config::load();
        #getter
        print &quot;log:&quot;.config-&gt;{log}.&quot;\n&quot;; #has value from production environment
</pre>
<p>By the way, you not only get values, you can also set values straightforward like we do above with config-&gt;{environment}='production'. Of course, this value does not get written in any file; it only lives in memory and your webapp doesn't have access to it, but you can use it inside your script.</p>
<p>If you don't want to make your script environment-specific, or add extra arguments to it, you can also set the environment using a shell variable, DANCER_ENVIRONMENT. See also &quot;DANCER_CONFDIR-and-DANCER_ENVDIR&quot; in Dancer::Config</p> <h3>Logging</h3>
<p><i>Configuring logging</i></p>
<p>It's possible to log messages generated by the application and by Dancer itself.</p>
<p>To start logging, select the logging engine you wish to use with the &quot;logger&quot; setting; Dancer includes built-in log engines named &quot;file&quot; and &quot;console&quot;, which log to a logfile and to the console respectively.</p>
<p>To enable logging to a file, add the following to your config.yml:</p>

<pre>    logger: 'file'
</pre>
<p>Then you can choose which kind of messages you want to actually log:</p>

<pre>    log: 'core'      # will log all messages, including messages from
                     # Dancer itself
    log: 'debug'     # will log debug, info, warning and error messages
    log: 'info'      # will log info, warning and error messages
    log: 'warning'   # will log warning and error messages
    log: 'error'     # will log error messages
</pre>
<p>If you're using the &quot;file&quot; logging engine, a directory &quot;appdir/logs&quot; will be created and will host one logfile per environment. The log message contains the time it was written, the PID of the current process, the message and the caller information (file and line).</p>
<p><i>Logging your own messages</i></p>
<p>Just call debug, warning, error or info with your message:</p>

<pre>    debug &quot;This is a debug message from my app.&quot;;
</pre> <h2>RESTING</h2> <h3>Writing a REST application</h3>
<p>With Dancer, it's easy to write REST applications. Dancer provides helpers to serialize and deserialize for the following data formats:</p>
<dl> 
<dt>JSON</dt> 
 
<dt>YAML</dt> 
 
<dt>XML</dt> 
 
<dt>Data::Dumper</dt> 

</dl>
<p>To activate this feature, you only have to set the &quot;serializer&quot; setting to the format you require, for instance in your config.yml:</p>

<pre>   serializer: JSON
</pre>
<p>Or right in your code:</p>

<pre>   set serializer =&gt; 'JSON';
</pre>
<p>From now, all HashRefs or ArrayRefs returned by a route will be serialized to the format you chose, and all data received from <b>POST</b> or <b>PUT</b> requests will be automatically deserialized.</p>

<pre>    get '/hello/:name' =&gt; sub {
        # this structure will be returned to the client as
        # {&quot;name&quot;:&quot;$name&quot;}
        return {name =&gt; params-&gt;{name}};
    };
</pre>
<p>It's possible to let the client choose which serializer he wants to use. For this, use the <b>mutable</b> serializer, and an appropriate serializer will be chosen from the <b>Content-Type</b> header.</p>
<p>It's also possible to return a custom error, using the send_error keyword.. When you don't use a serializer, the &quot;send_error&quot; function will take a string as the first parameter (the message), and an optional HTTP code. When using a serializer, the message can be a string, an ArrayRef or a HashRef:</p>

<pre>    get '/hello/:name' =&gt; sub {
        if (...) {
           send_error(&quot;you can't do that&quot;);
           # or
           send_error({reason =&gt; 'access denied', message =&gt; &quot;no&quot;});
        }
    };
</pre>
<p>The content of the error will be serialized using the appropriate serializer.</p> <h3>Deploying your Dancer applications</h3>
<p>For examples on deploying your Dancer applications including standalone, behind proxy/load-balancing software, and using common web servers including Apache to run via CGI/FastCGI etc, see Dancer::Deployment.</p> <h2>DANCER ON THE STAGE: DEPLOYMENT</h2> <h3>Plack middlewares</h3>
<p>If you deploy with Plack and use some Plack middlewares, you can enable them directly from Dancer's configuration files.</p>
<p><i>Generic middlewares</i></p>
<p>To enable middlewares in Dancer, you just have to set the plack_middlewares setting like the following:</p>

<pre>    set plack_middlewares =&gt; [
        [ 'SomeMiddleware' =&gt; qw(some options for somemiddleware) ],
    ];
</pre>
<p>For instance, if you want to enable Plack::Middleware::Debug in your Dancer application, all you have to do is to set &quot;plack_middlewares&quot; like that:</p>

<pre>    set plack_middlewares =&gt; [
        [ 'Debug' =&gt; ( 'panels' =&gt; [qw(DBITrace Memory Timer)] ) ],
    ];
</pre>
<p>Of course, you can also put this configuration into your config.yml file, or even in your environment configuration files:</p>

<pre>    # environments/development.yml
    ...
    plack_middlewares:
      -
        - Debug          # first element of the array is the name of the middleware
        - panels         # following elements are the configuration of the middleware
        -
            - DBITrace
            - Memory
            - Timer
</pre>
<p><i>Path-based middlewares</i></p>
<p>If you want to set up a middleware for a specific path, you can do that using &quot;plack_middlewares_map&quot;. You'll need Plack::App::URLMap to do that.</p>

<pre>    plack_middlewares_map:
        '/':      ['Debug']
        '/timer': ['Timer'],
</pre> <h2>DEVELOPMENT TOOLS</h2> <h3>Auto-reloading code</h3>
<p>When you are furiously hacking on your Dancer app, it might come in handy to have the application auto-detect changes in the code and reload itself.</p>
<p>To do that, you can use Plack::Loader::Shotgun, Plack::Middleware::Refresh, or plackup with the &quot;-r&quot; switch:</p>

<pre>   plackup -r bin/appl.pl  (will restart the app whenever a file in ./bin or ./lib is modified
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
