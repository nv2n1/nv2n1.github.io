---
title: "JSON::RPC(3)"
name: "json-rpc"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc/"
description: "JSON::RPC – JSON RPC 2.0 Server Implementation"
---

<p>JSON::RPC – JSON RPC 2.0 Server Implementation</p> <h2>SYNOPSIS</h2>
<pre><code>    # app.psgi
    use strict;
    use JSON::RPC::Dispatch;
    my $dispatch = JSON::RPC::Dispatch-&gt;new(
        prefix =&gt; "MyApp::JSONRPC::Handler",
        router =&gt; Router::Simple-&gt;new( ... )
    );
    sub {
        my $env = shift;
        $dispatch-&gt;handle_psgi($env);
    };</code></pre><h2>DESCRIPTION</h2>
<p>JSON::RPC is a set of modules that implement JSON RPC 2.0 protocol.</p>

<pre>    If you are using old JSON::RPC code (up to 0.96), DO NOT EXPECT
    YOUR CODE TO WORK WITH THIS VERSION. THIS VERSION IS 
    ****BACKWARDS INCOMPATIBLE****
</pre> <h2>BASIC USAGE</h2>
<p>The JSON::RPC::Dispatch object is responsible for marshalling the request.</p>

<pre>    my $dispatch = JSON::RPC::Dispatch-&gt;new(
        router =&gt; ...,
    );
</pre>
<p>The routing between the JSON RPC methods and their implementors are handled by Router::Simple. For example, if you want to map method &quot;foo&quot; to a &quot;MyApp::JSONRPC::Handler&quot; object instance's &quot;handle_foo&quot; method, you specify something like the following in your router instance:</p>

<pre>    use Router::Simple::Declare;
    my $router = router {
        connect &quot;foo&quot; =&gt; {
            handler =&gt; &quot;+MyApp::JSONRPC::Handler&quot;,
            action  =&gt; &quot;handle_foo&quot;
        };
    };
    my $dispatch = JSON::RPC::Dispatch-&gt;new(
        router =&gt; $router,
    );
</pre>
<p>The &quot;+&quot; prefix in the handler classname denotes that it is already a fully qualified classname. Without the prefix, the value of &quot;prefix&quot; in the dispatch object will be used to qualify the classname. If you specify it in your Dispatch instance, you may omit the prefix part to save you some typing:</p>

<pre>    use JSON::RPC::Dispatch;
    use Router::Simple::Declare;
    my $router = router {
        connect &quot;foo&quot; =&gt; {
            handler =&gt; &quot;Foo&quot;,
            action  =&gt; &quot;process&quot;,
        };
        connect &quot;bar&quot; =&gt; {
            handler =&gt; &quot;Bar&quot;,
            action =&gt; &quot;process&quot;
        }
    };
    my $dispatch = JSON::RPC::Dispatch-&gt;new(
        prefix =&gt; &quot;MyApp::JSONRPC::Handler&quot;,
        router =&gt; $router,
    );
    # The above will roughly translate to the following:
    #
    # for method &quot;foo&quot;
    #    my $handler = MyApp::JSONRPC::Handler::Foo-&gt;new;
    #    $handler-&gt;process( ... );
    #
    # for method &quot;bar&quot;
    #    my $handler = MyApp::JSONRPC::Handler::Bar-&gt;new;
    #    $handler-&gt;process( ... );
</pre>
<p>The implementors are called handlers. Handlers are simple objects, and will be instantiated automatically for you. Their return values are converted to JSON objects automatically.</p>
<p>You may also choose to pass objects in the handler argument to connect in your router. This will save you the cost of instantiating the handler object, and you also don't have to rely on us instantiating your handler object.</p>

<pre>    use Router::Simple::Declare;
    use MyApp::JSONRPC::Handler;
    my $handler = MyApp::JSONRPC::Handler-&gt;new;
    my $router = router {
        connect &quot;foo&quot; =&gt; {
            handler =&gt; $handler,
            action  =&gt; &quot;handle_foo&quot;
        };
    };
</pre> <h2>HANDLERS</h2>
<p>Your handlers are objects responsible for returning some sort of reference structure that can be properly encoded via JSON/JSON::XS. The handler only needs to implement the methods that you specified in your router.</p>
<p>The handler methods will receive the following parameters:</p>

<pre>    sub your_handler_method {
        my ($self, $params, $procedure, @extra_args) = @_;
        return $some_structure;
    }
</pre>
<p>In most cases you will only need the parameters. The exact format of the $params is dependent on the caller -- you will be passed whatever JSON structure that caller used to call your handler.</p>
<p>$procedure is an instance of JSON::RPC::Procedure. Use it if you need to figure out more about the procedure.</p>
<p>@extra_args is optional, and will be filled with whatever extra arguments you passed to <b>handle_psgi()</b>. For example,</p>

<pre>    # app.psgi
    sub {
        $dispatch-&gt;handle_psgi($env, &quot;arg1&quot;, &quot;arg2&quot;, &quot;arg3&quot;);
    }
</pre>
<p>will cause your handlers to receive the following arguments:</p>

<pre>    sub your_handler_method {
        my ($self, $params, $procedure, $arg1, $arg2, $arg3) = @_;
    }
</pre>
<p>This is convenient if you have application-specific data that needs to be passed to your handlers.</p> <h2>EMBED IT IN YOUR WEBAPP</h2>
<p>If you already have a web app (and whatever framework you might already have), you may choose to embed JSON::RPC in your webapp instead of directly calling it in your PSGI application.</p>
<p>For example, if you would like to your webapp's &quot;rpc&quot; handler to marshall the JSON RPC request, you can do something like the following:</p>

<pre>    package MyApp;
    use My::Favorite::WebApp;
    sub rpc {
        my ($self, $context) = @_;
        my $dispatch =  ...; # grab it from somewhere
        $dispatch-&gt;handle_psgi( $context-&gt;env );
    }
</pre> <h2>ERRORS</h2>
<p>When your handler dies, it is automatically included in the response hash, unless no response was requested (see &quot;NOTIFICATIONS&quot;).</p>
<p>For example, something like below</p>

<pre>    sub rpc {
        ...
        if ($bad_thing_happend) {
            die &quot;Argh! I failed!&quot;;
        }
    }
</pre>
<p>Would result in a response like</p>

<pre>    {
        error =&gt; {
            code =&gt; -32603,
            message =&gt; &quot;Argh! I failed! at ...&quot;,
        }
    }
</pre>
<p>However, you can include custom data by <b>die()</b>'ing with a hash:</p>

<pre>    sub rpc {
        ...
        if ($bad_thing_happend) {
            die { message =&gt; &quot;Argh! I failed!&quot;, data =&gt; time() };
        }
    }
</pre>
<p>This would result in:</p>

<pre>    {
        error =&gt; {
            code =&gt; -32603,
            message =&gt; &quot;Argh! I failed! at ...&quot;,
            data =&gt; 1339817722,
        }
    }
</pre> <h2>NOTIFICATIONS</h2>
<p>Notifications are defined as procedures without an id. Notification handling does not produce a response. When all procedures are notifications no content is returned (if the request is valid). To maintain some basic compatibility with relaxed client implementations, JSON::RPC::Dispatch includes responses when procedures do not have a &quot;jsonrpc&quot; field set to &quot;2.0&quot;.</p>
<p>Note that no error is returned in response to a notification when the handler dies or when the requested method is not available.</p>
<p>For example, a request structure like this:</p>

<pre>    [
        {&quot;jsonrpc&quot;: &quot;2.0&quot;, &quot;method&quot;: &quot;sum&quot;, &quot;params&quot;: [1,2,4], &quot;id&quot;: &quot;1&quot;},
        {&quot;jsonrpc&quot;: &quot;2.0&quot;, &quot;method&quot;: &quot;notify_hello&quot;, &quot;params&quot;: [7]},
        {&quot;jsonrpc&quot;: &quot;2.0&quot;, &quot;method&quot;: &quot;keep_alive&quot;},
        {&quot;jsonrpc&quot;: &quot;2.0&quot;, &quot;method&quot;: &quot;get_data&quot;, &quot;id&quot;: &quot;9&quot;}
    ]
</pre>
<p>Would result in a response like</p>

<pre>    [
        {&quot;jsonrpc&quot;: &quot;2.0&quot;, &quot;result&quot;: 7, &quot;id&quot;: &quot;1&quot;},
        {&quot;jsonrpc&quot;: &quot;2.0&quot;, &quot;result&quot;: [&quot;hello&quot;, 5], &quot;id&quot;: &quot;9&quot;}
    ]
</pre> <h2>BACKWARDS COMPATIBILITY</h2>
<p>Eh, not compatible at all. JSON RPC 0.xx was fine, but it predates PSGI, and things are just... different before and after PSGI.</p>
<p>Code at version 0.96 has been moved to JSON::RPC::Legacy namespace, so change your application to use JSON::RPC::Legacy if you were using the old version.</p> <h2>AUTHORS</h2>
<p>Daisuke Maki</p>
<p>Shinichiro Aska</p>
<p>Yoshimitsu Torii</p> <h2>AUTHOR EMERITUS</h2>
<p>Makamaka Hannyaharamitu, &lt;makamaka[at]cpan.org&gt; - JSON::RPC modules up to 0.96</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>The JSON::RPC module is</p>
<p>Copyright (C) 2011 by Daisuke Maki</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.0 or, at your option, any later version of Perl 5 you may have available.</p>
<p>See JSON::RPC::Legacy for copyrights and license for previous versions.</p>
