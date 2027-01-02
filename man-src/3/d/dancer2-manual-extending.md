---
title: "Dancer2::Manual::Extending(3)"
name: "dancer2-manual-extending"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-manual-extending/"
description: "Dancer2::Extending – How to Extend Dancer2 by Writing Your Own Engines, Handlers, and Plugins"
---

<p>Dancer2::Manual::Extending – A guide to extending Dancer2 via engines and plugins</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>Name</h2>
<p>Dancer2::Extending - How to Extend Dancer2 by Writing Your Own Engines, Handlers, and Plugins</p> <h2>Introduction</h2>
<p>Dancer2 is designed to be flexible and extensible. Whether you need a custom template engine, session engine, serializer, or file handler, Dancer2 provides a clean API that makes it easy to extend its core functionality.</p>
<p>In this document, we’ll cover how to write your own engines, handlers, and plugins for Dancer2. The goal is to give you the tools you need to build custom components that integrate seamlessly into your Dancer2 applications.</p> <h2>Writing Your Own Engine</h2>
<p>In Dancer2, engines are used to handle various aspects of your application, such as templates, sessions, serializers, and loggers. Each engine follows a standard interface, making it easy to plug in new implementations.</p>
<p>Engines can live in the Dancer2 namespace:</p>

<pre>    set serializer =&gt; 'JSON';
    set template =&gt; 'Mason';
</pre>
<p>(these resolve to Dancer2::Serializer::JSON and Dancer2::Template::Mason respectively)</p>
<p>Or you can provide the fully qualified namespace using the &quot;+&quot; indicator:</p>

<pre>    set serializer =&gt; `+My::Awesome::Serializer`;
    set template =&gt; `+My::Template::DWIM`;
</pre>
<p>The latter is similar to how Plack handles this.</p> <h3>Writing a Template Engine</h3>
<p>A custom template engine must implement the Dancer2::Core::Role::Template role. This role defines the basic methods that any template engine needs to implement.</p>
<p><i>Example: Custom Template Engine</i></p>

<pre>    package Dancer2::Template::MyTemplateEngine;
    use Moo;
    with 'Dancer2::Core::Role::Template';
    # Define the required methods
    # ...
    sub render {
        my ($self, $template, $tokens) = @_;
        # Your rendering logic here
        return &quot;&lt;html&gt;&lt;body&gt;Welcome to Danceyland, $tokens-&gt;{'visitor_name'}!&lt;/body&gt;&lt;/html&gt;&quot;;
    }
    1;
</pre>
<p>In this example, &quot;render&quot; is the method responsible for processing the template and returning the final output.</p>
<p>To use your custom engine, configure it in your &quot;config.yml&quot; file:</p>

<pre>    template: &quot;MyTemplateEngine&quot;
</pre> <h3>Writing a Session Engine</h3>
<p>Session engines handle storing and retrieving session data. All session engines must implement the Dancer2::Core::Role::SessionFactory role.</p>
<p><i>Example: Custom Session Engine</i></p>

<pre>    package Dancer2::Session::MySessionEngine;
    use Moo;
    with 'Dancer2::Core::Role::SessionFactory';
    sub retrieve {
        my ($self, $id) = @_;
        # Fetch session data based on session ID
    }
    sub create {
        my ($self, $data) = @_;
        # Create a new session
    }
    sub destroy {
        my ($self, $id) = @_;
        # Destroy the session identified by $id
    }
    sub flush {
        my ($self, $id, $data) = @_;
        # Save session data
    }
    1;
</pre>
<p>This engine defines the basic methods to manage session data.</p> <h3>Writing a Serializer Engine</h3>
<p>Serializer engines handle serializing and deserializing data between Perl data structures and different formats like JSON, YAML, or XML.</p>
<p>All serializer engines must implement the Dancer2::Core::Role::Serializer role.</p>
<p><i>Example: Custom Serializer Engine</i></p>

<pre>    package Dancer2::Serializer::MySerializer;
    use Moo;
    with 'Dancer2::Core::Role::Serializer';
    sub serialize {
        my ($self, $content) = @_;
        # Convert $content to a custom format
    }
    sub deserialize {
        my ($self, $content) = @_;
        # Convert custom format back to Perl data structure
    }
    sub content_type {
        return 'application/custom';
    }
    1;
</pre>
<p>This engine defines the methods needed to serialize and deserialize data.</p> <h3>Writing a Logger Engine</h3>
<p>Logger engines are responsible for handling log messages in your application. All logger engines must implement the Dancer2::Core::Role::Logger role.</p>
<p><i>Example: Custom Logger Engine</i></p>

<pre>    package Dancer2::Logger::MyLogger;
    use Moo;
    with 'Dancer2::Core::Role::Logger';
    sub log {
        my ($self, $level, $message) = @_;
        # Custom logging logic here
        warn &quot;[$level] $message&quot;;
    }
    1;
</pre>
<p>This logger will output log messages to &quot;warn&quot;, and you can configure it in your &quot;config.yml&quot; file:</p>

<pre>    logger: &quot;MyLogger&quot;
</pre> <h2>Writing Your Own File Handler</h2>
<p>File handlers in Dancer2 are responsible for serving static files from disk. If you need custom logic for serving files (such as restricting access or adding dynamic features), you can create your own file handler by consuming the Dancer2::Core::Role::Handler role.</p> <h3>Example: Custom File Handler</h3>
<pre>    package Dancer2::Handler::MyFileHandler;
    use Moo;
    with 'Dancer2::Core::Role::Handler';
    sub methods { qw(GET) }
    sub regexp { '/static/:file' }
    sub code {
        return sub {
            my $app = shift;
            my $file = $app-&gt;request-&gt;params-&gt;{file};
            # Add custom logic for serving files
            my $file_path = &quot;/path/to/static/files/$file&quot;;
            if (-e $file_path) {
                $app-&gt;send_file($file_path);
            } else {
                $app-&gt;send_error('File not found', 404);
            }
        };
    }
    sub register {
        my ($self, $app) = @_;
        $app-&gt;add_route(
            method =&gt; $_,
            regexp =&gt; $self-&gt;regexp,
            code   =&gt; $self-&gt;code,
        ) for $self-&gt;methods;
    }
    1;
</pre>
<p>This handler will serve static files from the specified directory, but it also checks if the file exists before serving it.</p> <h2>Writing A Dancer2 Plugin</h2>
<p>Plugins in Dancer2 are reusable components that extend your app's functionality. They are often used for tasks like authentication, database management, or form validation.</p>
<p>All plugins must consume the Dancer2::Core::Role::Plugin role.</p> <h3>Example: Custom Dancer2 Plugin</h3>
<pre>    package Dancer2::Plugin::MyPlugin;
    use Dancer2::Plugin;
    register 'greet' =&gt; sub {
        my ($dsl, $name) = @_;
        return &quot;Hello, $name! Welcome to Danceyland!&quot;;
    };
    register_plugin;
</pre>
<p>In this example, a &quot;greet&quot; keyword is created, and can be called within any Dancer2 route to display a greeting. To use the plugin, just include it in your app:</p>

<pre>    use Dancer2::Plugin::MyPlugin;
    get '/hello/:name' =&gt; sub {
        return greet( route_parameters-&gt;get('name') );
    };
</pre> <h2>Custom Session Storage Mechanisms</h2>
<p>Dancer2 allows you to define your own custom session storage mechanism by implementing the Dancer2::Core::Role::SessionFactory role. This is useful if you need to store session data in a format or storage medium that isn’t supported out-of-the-box, such as a proprietary database or external service.</p> <h3>Example: Custom Session Storage</h3>
<p>Here’s how you can create a custom session storage engine that stores session data in a simple hash in memory. In practice, you’d likely store data in a more robust medium like a database or external cache.</p>

<pre>    package Dancer2::Session::MySessionStorage;
    use Moo;
    with 'Dancer2::Core::Role::SessionFactory';
    # Simple in-memory session store (not suitable for production use)
    my %session_store;
    sub retrieve {
        my ($self, $id) = @_;
        return $session_store{$id};
    }
    sub create {
        my ($self, $data) = @_;
        my $session_id = $self-&gt;generate_session_id;
        $session_store{$session_id} = $data;
        return $session_id;
    }
    sub destroy {
        my ($self, $id) = @_;
        delete $session_store{$id};
    }
    sub flush {
        my ($self, $id, $data) = @_;
        $session_store{$id} = $data;
    }
    1;
</pre>
<p><i>Using the Custom Session Storage</i></p>
<p>To use your custom session storage mechanism, configure it in your <i>config.yml</i> file:</p>

<pre>    session: &quot;MySessionStorage&quot;
</pre>
<p>This simple example uses an in-memory hash to store sessions, but you can adapt it to any storage medium, such as Redis, MongoDB, or a relational database. Be sure to implement locking mechanisms and persistence for production usage.</p> <h2>Custom Middleware</h2>
<p>Middleware is code that runs before or after the core request handler in Dancer2. It allows you to intercept, modify, or even short-circuit the request/response cycle before it reaches your app’s route handlers or after they return a response.</p> <h3>How Middleware Works</h3>
<p>When a request is received, middleware runs in a predefined order:</p>
<dl> 
<dt>1.</dt> 
<dd>Before the app handler is executed (&quot;before&quot; stage).</dd> 
<dt>2.</dt> 
<dd>The app's route handlers process the request.</dd> 
<dt>3.</dt> 
<dd>After the app handler processes the request and returns a response (&quot;after&quot; stage).</dd>
</dl>
<p>Middleware gives you the ability to modify the request before it's passed to the app handler, or to change the response after it has been generated. You can also prevent the app handler from running altogether and return a custom response directly from the middleware.</p> <h3>Example: Custom Middleware</h3>
<p>Here’s an example of custom middleware that runs before and after the app handler. It logs the incoming request, processes the app’s routes, and then modifies the response by appending a footer message.</p>

<pre>    package Dancer2::Middleware::MyCustomMiddleware;
    use Plack::Middleware;
    use parent 'Plack::Middleware';
    sub call {
        my ($self, $env) = @_;
        # BEFORE the app handler: Log the request method and path
        warn &quot;Incoming request: $env-&gt;{REQUEST_METHOD} $env-&gt;{PATH_INFO}&quot;;
        # Call the app handler (if you want the app to continue processing)
        my $res = $self-&gt;app-&gt;($env);
        # AFTER the app handler: Modify the response (e.g., add a footer)
        return sub {
            my $respond = shift;
            my $writer = $respond-&gt;(
                [
                    $res-&gt;[0],    # HTTP status code
                    $res-&gt;[1],    # HTTP headers
                    $res-&gt;[2],    # HTTP body
                ]
            );
            # Append a footer to the response body
            $writer-&gt;write(&quot;\n-- Thank you for visiting Danceyland!&quot;);
            $writer-&gt;close;
        };
    }
    1;
</pre> <h3>Using the Custom Middleware</h3>
<p>To enable this middleware, modify your <i>app.psgi</i> file to use it with Dancer2’s built-in support for Plack middleware:</p>

<pre>    use Dancer2;
    use MyApp;
    builder {
        enable 'Dancer2::Middleware::MyCustomMiddleware';
        MyApp-&gt;to_app;
    };
</pre>
<p><i>How Middleware Can Control the Flow</i></p>
<p>In the example above, the middleware logs the request before it reaches the app and modifies the response after the app handler runs. However, if you don’t want to call the app handler (for example, to short-circuit the request and return a custom response), you can skip the call to &quot;$self-&gt;app-&gt;($env)&quot; and return a response directly from the middleware:</p>

<pre>    sub call {
        my ($self, $env) = @_;
        # If the request matches a certain condition, bypass the app handler
        if ($env-&gt;{PATH_INFO} =~ m{/secret}) {
            return [403, ['Content-Type' =&gt; 'text/plain'], [&quot;Forbidden&quot;]];
        }
        # Otherwise, continue to the app handler
        my $res = $self-&gt;app-&gt;($env);
        # Modify the response as needed
        ...
    }
</pre>
<p>In this case, if the request path contains &quot;/secret&quot;, the middleware returns a 403 Forbidden response, skipping the app handler entirely.</p>
<p><i>Order of Operations</i></p>
<p>Middleware executes in the following order:</p>
<ul> <li>Any code in the &quot;before&quot; stage is executed before your app processes the request. You can modify or reject the request here.</li> <li>Your app processes the request and generates a response.</li> <li>Any code in the &quot;after&quot; stage is executed after the response has been generated. You can modify or append to the response here before it’s sent to the client.</li>
</ul>
<p>Custom middleware provides great flexibility for pre- and post-processing requests and responses in your Dancer2 app.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
