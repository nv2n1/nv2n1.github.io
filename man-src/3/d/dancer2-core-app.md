---
title: "Dancer2::Core::App(3)"
name: "dancer2-core-app"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-app/"
description: "Dancer2::Core::App – encapsulation of Dancer2 packages"
---

<p>Dancer2::Core::App – encapsulation of Dancer2 packages</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>Everything a package that uses Dancer2 does is encapsulated into a &quot;Dancer2::Core::App&quot; instance. This class defines all that can be done in such objects.</p>
<p>Mainly, it will contain all the route handlers, the configuration settings and the hooks that are defined in the calling package.</p>
<p>Note that with Dancer2, everything that is done within a package is scoped to that package, thanks to that encapsulation.</p> <h2>ATTRIBUTES</h2> <h3>plugins</h3> <h3>runner_config</h3> <h3>default_config</h3> <h3>with_return</h3>
<p>Used to cache the coderef that will return from back to the dispatcher, across an arbitrary number of stack frames.</p> <h3>destroyed_session</h3>
<p>We cache a destroyed session here; once this is set we must not attempt to retrieve the session from the cookie in the request. If no new session is created, this is set (with expiration) as a cookie to force the browser to expire the cookie.</p> <h2>METHODS</h2> <h3>has_session</h3>
<p>Returns true if session engine has been defined and if either a session object has been instantiated or if a session cookie was found and not subsequently invalidated.</p> <h3>change_session_id</h3>
<p>Changes the session ID used by the current session. This should be used on any change of privilege level, for example on login. Returns the new session ID.</p> <h3>destroy_session</h3>
<p>Destroys the current session and ensures any subsequent session is created from scratch and not from the request session cookie</p> <h3>register_plugin</h3> <h3>with_plugins( @plugin_names )</h3>
<p>Creates instances of the given plugins and tie them to the app. The plugin classes are automatically loaded. Returns the newly created plugins.</p>
<p>The plugin names are expected to be without the leading &quot;Dancer2::Plugin&quot;. I.e., use &quot;Foo&quot; to mean &quot;Dancer2::Plugin::Foo&quot;.</p>
<p>If a given plugin is already tied to the app, the already-existing instance will be used and returned by &quot;with_plugins&quot; (think of it as using a role).</p>

<pre>    my @plugins = $app-&gt;with_plugins( 'Foo', 'Bar' );
    # now $app uses the plugins Dancer2::Plugin::Foo
    # and Dancer2::Plugin::Bar
</pre> <h3>with_plugin( $plugin_name )</h3>
<p>Just like &quot;with_plugin&quot;, but for a single plugin.</p>

<pre>    my $plugin = $app-&gt;with_plugin('Foo');
</pre> <h3>add_route</h3>
<p>Register a new route handler.</p>

<pre>    $app-&gt;add_route(
        method  =&gt; 'get',
        regexp  =&gt; '/somewhere',
        code    =&gt; sub { ... },
        options =&gt; $conditions,
    );
</pre>
<p>Returns a new Dancer2::Core::Route object created with the passed arguments.</p> <h3>route_exists</h3>
<p>Returns a true value if a route already exists, otherwise false.</p>

<pre>    my $route = Dancer2::Core::Route-&gt;new(...);
    if ($app-&gt;route_exists($route)) {
        ...
    }
</pre> <h3>routes_regexps_for</h3>
<p>Sugar for getting the ordered list of all registered route regexps by method.</p>

<pre>    my $regexps = $app-&gt;routes_regexps_for( 'get' );
</pre>
<p>Returns an ArrayRef with the results.</p> <h3>redirect($destination, $status)</h3>
<p>Sets a redirect in the response object. If $destination is not an absolute URI, then it will be made into an absolute URI, relative to the URI in the request.</p> <h3>halt</h3>
<p>Flag the response object as 'halted'.</p>
<p>If called during request dispatch, immediately returns the response to the dispatcher and after hooks will not be run.</p> <h3>pass</h3>
<p>Flag the response object as 'passed'.</p>
<p>If called during request dispatch, immediately returns the response to the dispatcher.</p> <h3>forward</h3>
<p>Create a new request which is a clone of the current one, apart from the path location, which points instead to the new location. This is used internally to chain requests using the forward keyword.</p>
<p>This method takes 3 parameters: the url to forward to, followed by an optional hashref of parameters added to the current request parameters, followed by a hashref of options regarding the redirect, such as &quot;method&quot; to change the request method.</p>
<p>For example:</p>

<pre>    forward '/login', { login_failed =&gt; 1 }, { method =&gt; 'GET' });
</pre> <h3>app</h3>
<p>Returns itself. This is simply available as a shim to help transition from a previous version in which hooks were sent a context object (originally &quot;Dancer2::Core::Context&quot;) which has since been removed.</p>

<pre>    # before
    hook before =&gt; sub {
        my $ctx = shift;
        my $app = $ctx-&gt;app;
    };
    # after
    hook before =&gt; sub {
        my $app = shift;
    };
</pre>
<p>This meant that &quot;$app-&gt;app&quot; would fail, so this method has been provided to make it work.</p>

<pre>    # now
    hook before =&gt; sub {
        my $WannaBeCtx = shift;
        my $app        = $WannaBeContext-&gt;app; # works
    };
</pre> <h3>lexical_prefix</h3>
<p>Allow for setting a lexical prefix</p>

<pre>    $app-&gt;lexical_prefix('/blog', sub {
        ...
    });
</pre>
<p>All the route defined within the callback will have a prefix appended to the current one.</p> <h3>$SIG{__DIE__} Compatibility via $Dancer2::Core::App::EVAL_SHIM</h3>
<p>If an installation wishes to use  $SIG{__DIE__} hooks to enhance their error handling then it may be required to ensure that certain bookkeeping code is executed within every &quot;eval BLOCK&quot; that Dancer2 performs. This can be accomplished by overriding the global variable $Dancer2::Core::App::EVAL_SHIM with a subroutine which does whatever logic is required.</p>
<p>This routine must perform the equivalent of the following subroutine:</p>

<pre>    our $EVAL_SHIM = sub {
        my $code = shift;
        return $code-&gt;(@_);
    };
</pre>
<p>An example of overriding this sub might be as follows:</p>

<pre>    $Dancer2::Core::App::EVAL_SHIM = sub {
        my $code = shift;
        local $IGNORE_EVAL_COUNTER = $IGNORE_EVAL_COUNTER + 1;
        return $code-&gt;(@_);
    };
</pre>
<p><b>Note:</b> that this is a GLOBAL setting, which must be set up before any form of dispatch or use of Dancer2.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
