---
title: "Dancer::Plugin::Auth::Extensible(3)"
name: "dancer-plugin-auth-extensible"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-plugin-auth-extensible/"
description: "Dancer::Plugin::Auth::Extensible – extensible authentication framework for Dancer apps"
---

<p>Dancer::Plugin::Auth::Extensible – extensible authentication framework for Dancer apps</p> <h2>DESCRIPTION</h2>
<p>A user authentication and authorisation framework plugin for Dancer apps.</p>
<p>Makes it easy to require a user to be logged in to access certain routes, provides role-based access control, and supports various authentication methods/sources (config file, database, Unix system users, etc).</p>
<p>Designed to support multiple authentication realms and to be as extensible as possible, and to make secure password handling easy. The base class for auth providers makes handling &quot;RFC2307&quot;-style hashed passwords really simple, so you have no excuse for storing plain-text passwords. A simple script to generate RFC2307-style hashed passwords is included, or you can use Crypt::SaltedHash yourself to do so, or use the &quot;slappasswd&quot; utility if you have it installed.</p> <h2>SYNOPSIS</h2>
<p>Configure the plugin to use the authentication provider class you wish to use:</p><pre><code>  plugins:
        Auth::Extensible:
            realms:
                users:
                    provider: Example
                    ....</code></pre><p>The configuration you provide will depend on the authentication provider module in use. For a simple example, see Dancer::Plugin::Auth::Extensible::Provider::Config.</p><p>Define that a user must be logged in and have the proper permissions to access a route:</p><pre><code>    get '/secret' =&gt; require_role Confidant =&gt; sub { tell_secrets(); };</code></pre><p>Define that a user must be logged in to access a route - and find out who is logged in with the "logged_in_user" keyword:</p><pre><code>    get '/users' =&gt; require_login sub {
        my $user = logged_in_user;
        return "Hi there, $user-&gt;{username}";
    };</code></pre><h2>AUTHENTICATION PROVIDERS</h2>
<p>For flexibility, this authentication framework uses simple authentication provider classes, which implement a simple interface and do whatever is required to authenticate a user against the chosen source of authentication.</p>
<p>For an example of how simple provider classes are, so you can build your own if required or just try out this authentication framework plugin easily, see Dancer::Plugin::Auth::Extensible::Provider::Example.</p>
<p>This framework supplies the following providers out-of-the-box:</p>
<dl> 
<dt>Dancer::Plugin::Auth::Extensible::Provider::Unix</dt> 
<dd>Authenticates users using system accounts on Linux/Unix type boxes</dd> 
<dt>Dancer::Plugin::Auth::Extensible::Provider::Database</dt> 
<dd>Authenticates users stored in a database table</dd> 
<dt>Dancer::Plugin::Auth::Extensible::Provider::Config</dt> 
<dd>Authenticates users stored in the app's config</dd>
</dl>
<p>Need to write your own? Just subclass Dancer::Plugin::Auth::Extensible::Provider::Base and implement the required methods, and you're good to go!</p> <h2>CONTROLLING ACCESS TO ROUTES</h2>
<p>Keywords are provided to check if a user is logged in / has appropriate roles.</p>
<dl> 
<dt>require_login - require the user to be logged in</dt> 
<dd> <pre>    get '/dashboard' =&gt; require_login sub { .... };
    </pre> <p>If the user is not logged in, they will be redirected to the login page URL to log in. The default URL is &quot;/login&quot; - this may be changed with the &quot;login_page&quot; option.</p> </dd> 
<dt>require_role - require the user to have a specified role</dt> 
<dd> <pre>    get '/beer' =&gt; require_role BeerDrinker =&gt; sub { ... };
    </pre> <p>Requires that the user be logged in as a user who has the specified role. If the user is not logged in, they will be redirected to the login page URL. If they are logged in, but do not have the required role, they will be redirected to the access denied URL.</p> </dd> 
<dt>require_any_roles - require the user to have one of a list of roles</dt> 
<dd> <pre>    get '/drink' =&gt; require_any_role [qw(BeerDrinker VodaDrinker)] =&gt; sub {
        ...
    };
    </pre> <p>Requires that the user be logged in as a user who has any one (or more) of the roles listed. If the user is not logged in, they will be redirected to the login page URL. If they are logged in, but do not have any of the specified roles, they will be redirected to the access denied URL.</p> </dd> 
<dt>require_all_roles - require the user to have all roles listed</dt> 
<dd> <pre>    get '/foo' =&gt; require_all_roles [qw(Foo Bar)] =&gt; sub { ... };
    </pre> <p>Requires that the user be logged in as a user who has all of the roles listed. If the user is not logged in, they will be redirected to the login page URL. If they are logged in but do not have all of the specified roles, they will be redirected to the access denied URL.</p> </dd>
</dl> <h3>Replacing the Default &quot; /login &quot; and &quot; /login/denied &quot; Routes</h3>
<p>By default, the plugin adds a route to present a simple login form at that URL. If you would rather add your own, set the &quot;no_default_pages&quot; setting to a true value, and define your own route which responds to &quot;/login&quot; with a login page. Alternatively you can let DPAE add the routes and handle the status codes, etc. and simply define the setting &quot;login_page_handler&quot; and/or &quot;permission_denied_page_handler&quot; with the name of a subroutine to be called to handle the route. Note that it must be a fully qualified sub. E.g.</p>

<pre>    plugins:
      Auth::Extensible:
        login_page_handler: 'My::App:login_page_handler'
        permission_denied_page_handler: 'My::App:permission_denied_page_handler'
</pre>
<p>Then in your code you might simply use a template:</p>

<pre>    sub permission_denied_page_handler {
        template 'account/login';
    }
</pre>
<p>If the user is logged in, but tries to access a route which requires a specific role they don't have, they will be redirected to the &quot;permission denied&quot; page URL, which defaults to &quot;/login/denied&quot; but may be changed using the &quot;denied_page&quot; option.</p>
<p>Again, by default a route is added to respond to that URL with a default page; again, you can disable this by setting &quot;no_default_pages&quot; and creating your own.</p>
<p>This would still leave the routes &quot;post '/login'&quot; and &quot;any '/logout'&quot; routes in place. To disable them too, set the option &quot;no_login_handler&quot; to a true value. In this case, these routes should be defined by the user, and should do at least the following:</p>

<pre>    post '/login' =&gt; sub {
        my ($success, $realm) = authenticate_user(
            params-&gt;{username}, params-&gt;{password}
        );
        if ($success) {
            session logged_in_user =&gt; params-&gt;{username};
            session logged_in_user_realm =&gt; $realm;
            # other code here
        } else {
            # authentication failed
        }
    };
    
    any '/logout' =&gt; sub {
        session-&gt;destroy;
    };
</pre>
<p>If you want to use the default &quot;post '/login'&quot; and &quot;any '/logout'&quot; routes you can configure them. See below.</p> <h3>Keywords</h3>
<dl> 
<dt>require_login</dt> 
<dd>Used to wrap a route which requires a user to be logged in order to access it.  <pre>    get '/secret' =&gt; require_login sub { .... };
    </pre> </dd> 
<dt>require_role</dt> 
<dd>Used to wrap a route which requires a user to be logged in as a user with the specified role in order to access it.  <pre>    get '/beer' =&gt; require_role BeerDrinker =&gt; sub { ... };
    </pre> <p>You can also provide a regular expression, if you need to match the role using a regex - for example:</p>  <pre>    get '/beer' =&gt; require_role qr/Drinker$/ =&gt; sub { ... };
    </pre> </dd> 
<dt>require_any_role</dt> 
<dd>Used to wrap a route which requires a user to be logged in as a user with any one (or more) of the specified roles in order to access it.  <pre>    get '/foo' =&gt; require_any_role [qw(Foo Bar)] =&gt; sub { ... };
    </pre> </dd> 
<dt>require_all_roles</dt> 
<dd>Used to wrap a route which requires a user to be logged in as a user with all of the roles listed in order to access it.  <pre>    get '/foo' =&gt; require_all_roles [qw(Foo Bar)] =&gt; sub { ... };
    </pre> </dd> 
<dt>logged_in_user</dt> 
<dd>Returns a hashref of details of the currently logged-in user, if there is one. <p>The details you get back will depend upon the authentication provider in use.</p> </dd> 
<dt>user_has_role</dt> 
<dd>Check if a user has the role named. <p>By default, the currently-logged-in user will be checked, so you need only name the role you're looking for:</p>  <pre>    if (user_has_role('BeerDrinker')) { pour_beer(); }
    </pre> <p>You can also provide the username to check;</p>  <pre>    if (user_has_role($user, $role)) { .... }
    </pre> </dd> 
<dt>user_roles</dt> 
<dd>Returns a list of the roles of a user. <p>By default, roles for the currently-logged-in user will be checked; alternatively, you may supply a username to check.</p> <p>Returns a list or arrayref depending on context.</p> </dd> 
<dt>authenticate_user</dt> 
<dd>Usually you'll want to let the built-in login handling code deal with authenticating users, but in case you need to do it yourself, this keyword accepts a username and password, and optionally a specific realm, and checks whether the username and password are valid. <p>For example:</p>  <pre>    if (authenticate_user($username, $password)) {
        ...
    }
    </pre> <p>If you are using multiple authentication realms, by default each realm will be consulted in turn. If you only wish to check one of them (for instance, you're authenticating an admin user, and there's only one realm which applies to them), you can supply the realm as an optional third parameter.</p> <p>In boolean context, returns simply true or false; in list context, returns &quot;($success, $realm)&quot;.</p> </dd>
</dl> <h3>SAMPLE CONFIGURATION</h3>
<p>In your application's configuration file:</p>

<pre>    session: simple
    plugins:
        Auth::Extensible:
            # Set to 1 if you want to disable the use of roles (0 is default)
            disable_roles: 0
            # After /login: If no return_url is given: land here ('/' is default)
            user_home_page: '/user'
            # After /logout: If no return_url is given: land here (no default)
            exit_page: '/'
            
            # List each authentication realm, with the provider to use and the
            # provider-specific settings (see the documentation for the provider
            # you wish to use)
            realms:
                realm_one:
                    provider: Database
                        db_connection_name: 'foo'
</pre>
<p><b>Please note</b> that you <b>must</b> have a session provider configured. The authentication framework requires sessions in order to track information about the currently logged in user. Please see Dancer::Session for information on how to configure session management within your application.</p> <h2>AUTHOR</h2>
<p>David Precious, &quot;&lt;davidp at preshweb.co.uk&gt;&quot;</p> <h2>BUGS / FEATURE REQUESTS</h2>
<p>This is an early version; there may still be bugs present or features missing.</p>
<p>This is developed on GitHub - please feel free to raise issues or pull requests against the repo at: &lt;https://github.com/bigpresh/Dancer-Plugin-Auth-Extensible&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Valuable feedback on the early design of this module came from many people, including Matt S Trout (mst), David Golden (xdg), Damien Krotkine (dams), Daniel Perrett, and others.</p>
<p>Configurable login/logout URLs added by Rene (hertell)</p>
<p>Regex support for require_role by chenryn</p>
<p>Support for user_roles looking in other realms by Colin Ewen (casao)</p>
<p>Config options for default login/logout handlers by Henk van Oers (hvoers)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012-16 David Precious.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
