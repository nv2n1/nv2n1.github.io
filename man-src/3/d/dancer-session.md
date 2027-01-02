---
title: "Dancer::Session(3)"
name: "dancer-session"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-session/"
description: "Dancer::Session – session engine for the Dancer framework"
---

<p>Dancer::Session – session engine for the Dancer framework</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This module provides support for server-side sessions for the Dancer web framework. The session is accessible to the user via an abstraction layer implemented by the Dancer::Session class.</p> <h2>USAGE</h2> <h3>Configuration</h3>
<p>The session engine must be first enabled in the environment settings, this can be done like the following:</p>
<p>In the application code:</p>

<pre>    # enabling the YAML-file-based session engine
    set session =&gt; 'YAML';
</pre>
<p>Or in config.yml or environments/$env.yml</p>

<pre>    session: &quot;YAML&quot;
</pre>
<p>By default sessions are disabled, you must enable them before using it. If the session engine is disabled, any Dancer::Session call will throw an exception.</p>
<p>See &quot;Configuration&quot; in Dancer::Session::Abstract for more configuration options.</p> <h3>Route Handlers</h3>
<p>When enabled, the session engine can be used in a route handler with the keyword <b>session</b>. This keyword allows you to store/retrieve values from the session by name.</p>
<p>Storing a value into the session:</p>

<pre>    session foo =&gt; 'bar';
</pre>
<p>Retrieving that value later:</p>

<pre>    my $foo = session 'foo';
</pre>
<p>You can either look for an existing item in the session storage or modify one. Here is a simple example of two route handlers that implement basic &quot;/login&quot; and &quot;/home&quot; actions using the session engine.</p>

<pre>    post '/login' =&gt; sub {
        # look for params and authenticate the user
        # ...
        if ($user) {
            session user_id =&gt; $user-&gt;id;
        }
    };
    get '/home' =&gt; sub {
        # if a user is present in the session, let him go, otherwise redirect to
        # /login
        if (not session('user_id')) {
            redirect '/login';
        }
    };
</pre>
<p>Of course, you probably don't want to have to duplicate the code to check whether the user is logged in for each route handler; there's an example in the Dancer::Cookbook showing how to use a before filter to check whether the user is logged in before all requests, and redirect to a login page if not.</p> <h2>SUPPORTED ENGINES</h2>
<p>Dancer has a modular session engine that makes implementing new session backends pretty easy. If you'd like to write your own, feel free to take a look at Dancer::Session::Abstract.</p>
<p>The following engines are supported out-of-the-box (shipped with the core Dancer distribution):</p>
<dl> 
<dt>Dancer::Session::YAML</dt> 
<dd>A YAML file-based session backend, pretty convenient for development purposes, but maybe not the best for production needs.</dd> 
<dt>Dancer::Session::Simple</dt> 
<dd>A very simple session backend, holding all session data in memory. This means that sessions are volatile, and no longer exist when the process exits. This module is likely to be most useful for testing purposes, and of little use for production.</dd>
</dl>
<p>Additionally, many more session engines are available from CPAN, including:</p>
<dl> 
<dt>Dancer::Session::Memcached</dt> 
<dd>Session are stored in Memcached servers. This is good for production matters and is a good way to use a fast, distributed session storage. If you may be scaling up to add additional servers later, this will be a good choice.</dd> 
<dt>Dancer::Session::Cookie</dt> 
<dd>This module implements a session engine for sessions stored entirely inside encrypted cookies (this engine doesn't use a server-side storage).</dd> 
<dt>Dancer::Session::Storable</dt> 
<dd>This backend stores sessions on disc using Storable, which offers solid performance and reliable serialization of various data structures.</dd> 
<dt>Dancer::Session::MongoDB</dt> 
<dd>A backend to store sessions using MongoDB</dd> 
<dt>Dancer::Session::KiokuDB</dt> 
<dd>A backend to store sessions using KiokuDB</dd> 
<dt>Dancer::Session::PSGI</dt> 
<dd>Let Plack::Middleware::Session handle sessions; may be useful to share sessions between a Dancer app and other Plack-based apps.</dd>
</dl> <h2>DEPENDENCY</h2>
<p>Dancer::Session may depend on third-party modules, depending on the session engine used. See the session engine module for details.</p> <h2>AUTHORS</h2>
<p>This module has been written by Alexis Sukrieh. See the AUTHORS file that comes with this distribution for details.</p> <h2>LICENSE</h2>
<p>This module is free software and is released under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>See Dancer for details about the complete framework.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
