---
title: "Dancer2::Manual::Cookbook(3)"
name: "dancer2-manual-cookbook"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-manual-cookbook/"
description: "Dancer2::Manual::Cookbook – Example-driven quick-start to the Dancer2 web framework"
---

<p>Dancer2::Manual::Cookbook – Example-driven quick-start to the Dancer2 web framework</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>Description</h2>
<p>A quick-start guide with examples to get you up and running with the Dancer2 web framework. This document will be twice as useful if you finish reading the manual (Dancer2::Manual) first, but that is not required... :-)</p> <h2>Route Recipes</h2> <h3>The simplest Dancer2 web app</h3>
<p>Dancer2 has been designed to be easy to work with - it's trivial to write a simple web app, but still has the power to work with larger projects. To start with, let's make an incredibly simple &quot;Hello World&quot; example:</p>

<pre>    #!/usr/bin/env perl
    package MyApp;
    use Dancer2;
    get '/' =&gt; sub {
        return &quot;Hello, world!&quot;;
    };
    MyApp-&gt;to_app();
</pre>
<p>Yes - the above is a fully-functioning web app; running that script with &quot;plackup MyApp.psgi&quot; will launch a webserver listening on the default port (5000). Now you can make a request:</p>

<pre>    $ curl http://localhost:5000/
    Hello, world!
</pre>
<p>Note that you don't need to use the &quot;strict&quot; and &quot;warnings&quot; pragmas; they are already loaded by Dancer2.</p> <h3>Default Route</h3>
<p>You can set up a default route to help trap 404 errors in a consistent way, or to handle multiple routes in a consistent manner. A default route handler will handle any request that doesn't get served by any other route.</p>
<p>All you need to do is set up the following route as the <b>last</b> route:</p>

<pre>    any qr{.*} =&gt; sub {
        status 'not_found';
        template 'special_404', { path =&gt; request-&gt;path };
    };
</pre>
<p>Then you can set up the <i>special_404.tt</i> template like so:</p>

<pre>    You tried to reach [% path %], but it is unavailable at the moment.
    Please try again or contact us at &lt;contact@example.com&gt;.
</pre> <h3>Using the &quot;auto_page&quot; feature for automatic route creation</h3>
<p>For simple &quot;static&quot; pages you can simply enable the &quot;auto_page&quot; config setting; this means you don't need to declare a route handler for those pages; if a request is for &quot;/foo/bar&quot;, Dancer2 will check for a matching view (e.g. &quot;/foo/bar.tt&quot;) and render it with the default layout, if found. For full details, see the documentation for the auto_page setting.</p> <h3>Enabling and disabling routes with config and Module::Runtime</h3>
<p>For various reasons you may want to be able to turn routes on and off in your app without having to comment out sections of code. This is easily accomplished if you encapsulate each route handler (or group of related handlers) in a separate module, and load the wanted routes at runtime.</p>
<p>In &quot;MyApp::Route::Foo&quot;:</p>

<pre>    package MyApp::Route::Foo;
    use Dancer2 appname =&gt; 'MyApp';
    get '/foo' =&gt; sub { return &quot;bar&quot; };
</pre>
<p>In &quot;MyApp::Route::Baz&quot;:</p>

<pre>    package MyApp::Route::Baz;
    use Dancer2 appname =&gt; 'MyApp';
    get '/baz' =&gt; sub { return &quot;qux&quot; };
</pre>
<p>In your &quot;config.yaml&quot;:</p>

<pre>    route_modules :
        Foo : 1
        Baz : 0
</pre>
<p>In your main route controller:</p>

<pre>    use Dancer2;
    use Module::Runtime 'require_module';
    my $module_base = 'MyApp::Route::';
    my %modules = %{ config-&gt;{route_modules} };
    my @required_modules = grep { $modules{$_} } keys %modules;
    require_module( $module_base . $_ ) for @required_modules;
</pre>
<p>Now your app will expose &quot;/foo&quot; but requests to &quot;/baz&quot; will return a 404 response.</p> <h3>Using the prefix feature to split your application</h3>
<p>For better maintainability, you may want to separate some of your application components into different packages. Let's say we have a simple web app with an admin section and want to maintain this in a different package:</p>

<pre>    package myapp;
    use Dancer2;
    use myapp::admin;
    prefix undef;
    get '/' =&gt; sub {...};
    1;
    package myapp::admin;
    use Dancer2 appname =&gt; 'myapp';
    prefix '/admin';
    get '/' =&gt; sub {...};
    1;
</pre>
<p>The following routes will be generated for us:</p>

<pre>    - get /
    - get /admin/
    - head /
    - head /admin/
</pre>
<p>By default, a separate application is created for every package that uses Dancer2. The &quot;appname&quot; tag is used to collect routes and hooks into a single Dancer2 application. In the above example, &quot;appname =&gt; 'myapp'&quot; adds the routes from &quot;myapp::admin&quot; to the routes of the app &quot;myapp&quot;.</p>
<p>When using multiple applications please ensure that your path definitions do not overlap. For example, if using a default route as described above, once a request is matched to the default route then no further routes (or applications) will be reached.</p> <h2>Template Recipes</h2> <h3>UsingTemplate Toolkit's WRAPPER directive in Dancer2</h3>
<p>Dancer2 already provides a WRAPPER-like ability, which we call a &quot;layout&quot;. The reason we don't use Template Toolkit's WRAPPER (which also makes us incompatible with it) is because not all template systems support it. In fact, most don't.</p>
<p>However, you might want to use it to be able to define &quot;META&quot; and regular Template::Toolkit variables.</p>
<p>These few steps will get you there:</p>
<ul> <li>Disable the layout in Dancer2 <p>You can do this by simply commenting (or removing) the &quot;layout&quot; configuration in the config file.</p> </li> <li>Use the Template Toolkit template engine <p>Change the configuration of the template to Template Toolkit:</p>  <pre>    # in config.yml
    template: &quot;template_toolkit&quot;
    </pre> </li> <li>Tell the Template Toolkit engine which wrapper to use  <pre>    # in config.yml
    # ...
    engines:
        template:
            template_toolkit:
                WRAPPER: layouts/main.tt
    </pre> </li>
</ul>
<p>Done! Everything will work fine out of the box, including variables and &quot;META&quot; variables.</p>
<p>Please note that disabling the internal layout it will also disable the hooks &quot;before_layout_render&quot; and &quot;after_layout_render&quot;.</p> <h3>Customizing Template Toolkit in Dancer2</h3>
<p>Please see Dancer2::Template::TemplateToolkit for more details.</p> <h2>Error Recipes</h2> <h3>Delivering custom error pages</h3>
<p><i>At the Core</i></p>
<p>In Dancer2, creating new errors is done by creating a new Dancer2::Core::Error</p>

<pre>     my $oopsie = Dancer2::Core::Error-&gt;new(
         status  =&gt; 418,
         message =&gt; &quot;This is the Holidays. Tea not acceptable. We want eggnog.&quot;,
         app     =&gt; $app,
     )
</pre>
<p>If not given, the status code defaults to a 500, there is no need for a message if we feel taciturn, and while the $app (which is a <i>Dancer2::Core::App</i> object holding all the pieces of information related to the current request) is needed if we want to take advantage of the templates, we can also do without.</p>
<p>However, to be seen by the end user, we have to populate the Dancer2::Core::Response object with the error's data. This is done via:</p>

<pre>     $oopsie-&gt;throw($response);
</pre>
<p>Or, if we want to use the response object already present in the $app (which is usually the case):</p>

<pre>     $oopsie-&gt;throw;
</pre>
<p>This populates the status code of the response, sets its content, and throws a <b><i>halt()</i></b><i></i> in the dispatch process.</p>
<p><i>What it will look like?</i></p>
<p>The error object has quite a few ways to generate its content.</p>
<p>First, it can be explicitly given</p>

<pre>     my $oopsie = Dancer2::Core::Error-&gt;new(
         content =&gt; '&lt;html&gt;&lt;body&gt;&lt;h1&gt;OMG&lt;/h1&gt;&lt;/body&gt;&lt;/html&gt;',
     );
</pre>
<p>If the $content was not given, the error will check if there is a template by the name of the status code (so, say you're using Template Toolkit, <i>418.tt</i>) and will use it to generate the content, passing it the error's $message, $status code and $title (which, if not specified, will be the standard HTTP error definition for the status code).</p>
<p>If there is no template, the error will then look for a static page (to continue with our example, <i>418.html</i>) in the <i>public/</i> directory.</p>
<p>And finally, if all of that failed, the error object will fall back on an internal template.</p>
<p><i>Errors in Routes</i></p>
<p>The simplest way to use errors in routes is:</p>

<pre>     get '/xmas/gift/:gift' =&gt; sub {
         die &quot;sorry, we're all out of ponies\n&quot;
             if route_parameters-&gt;get('gift') eq 'pony';
     };
</pre>
<p>The die will be intercepted by Dancer, converted into an error (status code 500, message set to the dying words) and passed to the response.</p>
<p>In the cases where more control is required, send_error() is the way to go:</p>

<pre>     get '/glass/eggnog' =&gt; sub {
         send_error &quot;Sorry, no eggnog here&quot;, 418;
     };
</pre>
<p>And if total control is needed:</p>

<pre>     get '/xmas/wishlist' =&gt; sub {
         Dancer2::Core::Error-&gt;new(
             response =&gt; response(),
             status   =&gt; 406,
             message  =&gt; &quot;nothing but coal for you, I'm afraid&quot;,
             template =&gt; 'naughty/index',
         )-&gt;throw unless user_was_nice();
         ...;
     };
</pre> <h2>Configuration Recipes</h2> <h3>Accessing configuration information from a separate script</h3>
<p>You may want to access your webapp's configuration from outside your webapp. You could, of course, use the YAML module of your choice and load your webapps's <i>config.yml</i>, but chances are that this is not convenient.</p>
<p>Use Dancer2 instead. You can simply use the values from <i>config.yml</i> and some additional default values:</p>

<pre>    # bin/show_app_config.pl
    use Dancer2;
    printf &quot;template: %s\n&quot;, config-&gt;{'template'}; # simple
    printf &quot;log: %s\n&quot;,      config-&gt;{'log'};      # undef
</pre>
<p>Note that &quot;config-&gt;{log}&quot; should result in an uninitialized warning on a default scaffold since the environment isn't loaded and log is defined in the environment but not in <i>config.yml</i>. Hence &quot;undef&quot;.</p>
<p>Dancer2 will load your <i>config.yml</i> configuration file along with the correct environment file located in your <i>environments/</i> directory.</p>
<p>The environment is determined by two environment variables in the following order:</p>
<ul> <li>DANCER_ENVIRONMENT</li> <li>PLACK_ENV</li>
</ul>
<p>If neither of those is set, it will default to loading the development environment (typically &quot;$webapp/environment/development.yml&quot;).</p>
<p>If you wish to load a different environment, you need to override these variables.</p>
<p>You can call your script with the environment changed:</p>

<pre>    $ PLACK_ENV=production perl bin/show_app_config.pl
</pre>
<p>Or you can override them directly in the script (less recommended):</p>

<pre>    BEGIN { $ENV{'DANCER_ENVIRONMENT'} = 'production' }
    use Dancer2;
    ...
</pre> <h2>Database Recipes</h2> <h3>Using DBIx::Class</h3>
<p>DBIx::Class, also known as DBIC, is one of the many Perl ORM (<i>Object Relational Mapper</i>) frameworks. It is easy to use DBIC in Dancer2 using Dancer2::Plugin::DBIx::Class.</p>
<p>This example demonstrates a simple Dancer2 application that allows one to search for authors or books. The application is connected to a database that contains authors and their books. The website will have a single page with a form that allows one to query books or authors and display the results.</p>
<p><i>Creating the application</i></p>

<pre>    $ dancer2 gen -a bookstore
</pre>
<p>To use the Template Toolkit as the template engine, specify it in the configuration file:</p>

<pre>    # add in bookstore/config.yml
    template: template_toolkit
</pre>
<p><i>Creating the view</i></p>
<p>We need a view to display the search form and the results, if any. The results will be fed by the route to the view as an arrayref of results. Each result is a hashref, with a author key containing the name of the author, and a books key containing an arrayref of strings: the books' names.</p>

<pre>    # example of a list of results
    [ { author =&gt; 'author 1',
        books =&gt; [ 'book 1', 'book 2' ],
      },
      { author =&gt; 'author 2',
        books =&gt; [ 'book 3', 'book 4' ],
      }
    ]
    # bookstore/views/search.tt
    &lt;p&gt;
    &lt;form action=&quot;/search&quot;&gt;
    Search query: &lt;input type=&quot;text&quot; name=&quot;query&quot; /&gt;
    &lt;/form&gt;
    &lt;/p&gt;
    &lt;br&gt;
</pre>
<p>An example of the view displaying the search form and results, if any:</p>

<pre>    &lt;% IF query.length %&gt;
      &lt;p&gt;Search query was : &lt;% query %&gt;.&lt;/p&gt;
      &lt;% IF results.size %&gt;
        Results:
        &lt;ul&gt;
        &lt;% FOREACH result IN results %&gt;
          &lt;li&gt;Author: &lt;% result.author.replace(&quot;((?i)$query)&quot;, '&lt;b&gt;$1&lt;/b&gt;') %&gt;
          &lt;ul&gt;
          &lt;% FOREACH book IN result.books %&gt;
            &lt;li&gt;&lt;% book.replace(&quot;((?i)$query)&quot;, '&lt;b&gt;$1&lt;/b&gt;') %&gt;
          &lt;% END %&gt;
          &lt;/ul&gt;
        &lt;% END %&gt;
      &lt;% ELSE %&gt;
        No result
      &lt;% END %&gt;
    &lt;% END %&gt;
</pre>
<p><i>Creating a Route</i></p>
<p>A simple route, to be added in the &quot;Bookstore.pm&quot; module:</p>

<pre>    # add in bookstore/lib/Bookstore.pm
    get '/search' =&gt; sub {
        my $query   = query_parameters-&gt;get('query');
        my @results = ();
        if ( length $query ) {
            @results = _perform_search($query);
        }
        template search =&gt; {
            query   =&gt; $query,
            results =&gt; \@results,
        };
    };
</pre>
<p><i>Creating a database</i></p>
<p>We create a SQLite file database:</p>

<pre>    $ sqlite3 bookstore.db
    CREATE TABLE author(
        id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
        firstname text default '' not null,
        lastname text not null
    );
    CREATE TABLE book(
        id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
        author INTEGER REFERENCES author (id),
        title text default '' not null
    );
</pre>
<p>Now, to populate the database with some data, we use DBIx::Class:</p>

<pre>    # populate_database.pl
    package My::Bookstore::Schema;
    use base qw(DBIx::Class::Schema::Loader);
    package main;
    my $schema = My::Bookstore::Schema-&gt;connect('dbi:SQLite:dbname=bookstore.db');
    $schema-&gt;populate('Author', [
        [ 'firstname', 'lastname'],
        [ 'Ian M.',    'Banks'   ],
        [ 'Richard',   'Matheson'],
        [ 'Frank',     'Herbert' ],
    ]);
    my @books_list = (
        [ 'Consider Phlebas',    'Banks'    ],
        [ 'The Player of Games', 'Banks'    ],
        [ 'Use of Weapons',      'Banks'    ],
        [ 'Dune',                'Herbert'  ],
        [ 'Dune Messiah',        'Herbert'  ],
        [ 'Children of Dune',    'Herbert'  ],
        [ 'The Night Stalker',   'Matheson' ],
        [ 'The Night Strangler', 'Matheson' ],
    );
    # transform author names into ids
    $_-&gt;[1] = $schema-&gt;resultset('Author')-&gt;find({ lastname =&gt; $_-&gt;[1] })-&gt;id
        foreach (@books_list);
    $schema-&gt;populate('Book', [
        [ 'title', 'author' ],
        @books_list,
    ]);
</pre>
<p>Then run it in the directory where <i>bookstore.db</i> sits:</p>

<pre>    perl populate_database.db
</pre>
<p><i>Using Dancer2::Plugin::DBIx::Class</i></p>
<p>There are 2 ways of configuring DBIC to understand how the data is organized in your database:</p>
<ul> <li>Use auto-detection <p>The configuration file needs to be updated to indicate the use of the Dancer2::Plugin::DBIx::Class plugin, define a new DBIC schema called &quot;Bookstore&quot; and to indicate that this schema is connected to the SQLite database we created.</p>  <pre>    # add in bookstore/config.yml
    plugins:
      DBIC:
        Bookstore:
          dsn:  &quot;dbi:SQLite:dbname=bookstore.db&quot;
    </pre> <p>Now, &quot;_perform_search&quot; can be implemented using Dancer2::Plugin::DBIx::Class. The plugin gives you access to an additional keyword called <b>schema</b>, which you give the name of schema you want to retrieve. It returns a &quot;DBIx::Class::Schema::Loader&quot; which can be used to get a resultset and perform searches, as per standard usage of DBIX::Class.</p>  <pre>    # add in bookstore/lib/Bookstore.pm
    sub _perform_search {
        my ($query) = @_;
        my $bookstore_schema = schema 'Bookstore';
        my @results;
        # search in authors
        my @authors = $bookstore_schema-&gt;resultset('Author')-&gt;search({
            -or =&gt; [
                firstname =&gt; { like =&gt; &quot;%$query%&quot; },
                lastname  =&gt; { like =&gt; &quot;%$query%&quot; },
          ]
        });
        push @results, map {
            { author =&gt; join(' ', $_-&gt;firstname, $_-&gt;lastname),
                books =&gt; [],
            }
        } @authors;
        my %book_results;
        # search in books
        my @books = $bookstore_schema-&gt;resultset('Book')-&gt;search({
            title =&gt; { like =&gt; &quot;%$query%&quot; },
        });
        foreach my $book (@books) {
            my $author_name = join(' ', $book-&gt;author-&gt;firstname, $book-&gt;author-&gt;lastname);
            push @{$book_results{$author_name}}, $book-&gt;title;
        }
        push @results, map {
            { author =&gt; $_,
              books =&gt; $book_results{$_},
            }
        } keys %book_results;
        return @results;
    }
    </pre> </li> <li>Use home made schema classes <p>The DBIx::Class::MooseColumns lets you write the DBIC schema classes using Moose. The schema classes should be put in a place that Dancer2 will find. A good place is in <i>bookstore/lib/</i>.</p> <p>Once your schema classes are in place, all you need to do is modify <i>config.yml</i> to specify that you want to use them, instead of the default auto-detection method:</p>  <pre>    # change in bookstore/config.yml
    plugins:
      DBIC:
        bookstore:
          schema_class: My::Bookstore::Schema
          dsn: &quot;dbi:SQLite:dbname=bookstore.db&quot;
    </pre> </li>
</ul>
<p>Our bookstore lookup application can now be started using the built-in server:</p>

<pre>    # start the web application
    plackup bin/app.psgi
</pre> <h2>Authentication Recipes</h2>
<p>Writing a form for authentication is simple: we check the user credentials on a request and decide whether to continue or redirect them to a form. The form allows them to submit their username and password; we save that and create a session for them so when they try the original request, we recognize the user and allow them in.</p> <h3>Basic Application</h3>
<p>The application is fairly simple. We have a route that needs authentication, we have a route for showing the login page, and we have a route for posting login information and creating a session.</p>

<pre>     package MyApp;
     use Dancer2;
     get '/' =&gt; sub {
         session('user')
             or redirect('/login');
         template index =&gt; {};
     };
     get '/login' =&gt; sub {
         template login =&gt; {};
     };
     post '/login' =&gt; sub {
         my $username  = query_parameters-&gt;get('username');
         my $password  = query_parameters-&gt;get('password');
         my $redir_url = query_parameters-&gt;get('redirect_url') || '/login';
         $username eq 'john' &amp;&amp; $password eq 'correcthorsebatterystaple'
             or redirect $redir_url;
         session user =&gt; $username;
         redirect $redir_url;
     };
</pre> <h3>Tiny Authentication Helper</h3>
<p>Dancer2::Plugin::Auth::Tiny allows you to abstract away not only the part that checks whether the session exists, but to also generate a redirect with the right path and return URL.</p>
<p>We simply have to define what routes needs a login using Auth::Tiny's &quot;needs&quot; keyword.</p>

<pre>     get '/' =&gt; needs login =&gt; sub {
         template index =&gt; {};
     };
</pre>
<p>It creates a proper return URL using &quot;uri_for&quot; and the address from which the user arrived.</p>
<p>We can thus decorate all of our private routes to require authentication in this manner. If a user does not have a session, it will automatically forward it to <i>/login</i>, in which we would render a form for the user to send a login request.</p>
<p>Auth::Tiny even provides a new parameter, &quot;return_url&quot;, which can be used to send the user back to their original requested path.</p> <h3>Password Hashing</h3>
<p>Dancer2::Plugin::Passphrase provides a simple passwords-as-objects interface with sane defaults for hashed passwords which you can use in your web application. It uses <b>bcrypt</b> as the default but supports anything the Digest interface does.</p>
<p>Assuming we have the original user-creation form submitting a username and password:</p>

<pre>     package MyApp;
     use Dancer2;
     use Dancer2::Plugin::Passphrase;
     post '/register' =&gt; sub {
         my $username = query_parameters-&gt;get('username');
         my $password = passphrase(
             query_parameters-&gt;get('password')
         )-&gt;generate;
         # $password is now a hashed password object
         save_user_in_db( $username, $password-&gt;rfc2307 );
         template registered =&gt; { success =&gt; 1 };
     };
</pre>
<p>We can now add the <b>POST</b> method for verifying that username and password:</p>

<pre>     post '/login' =&gt; sub {
         my $username   = query_parameters-&gt;get('username');
         my $password   = query_parameters-&gt;get('password');
         my $saved_pass = fetch_password_from_db($username);
         if ( passphrase($password)-&gt;matches($saved_pass) ) {
             session user =&gt; $username;
             redirect query_parameters-&gt;get('return_url') || '/';
         }
         # let's render instead of redirect...
         template login =&gt; { error =&gt; 'Invalid username or password' };
     };
</pre> <h2>JSON/Serialization/API Recipes</h2> <h3>Writing a REST application</h3>
<p>With Dancer2, it's easy to write REST applications. Dancer2 provides helpers to serialize and deserialize for the following data formats:</p>
<dl> 
<dt>JSON</dt> 
 
<dt>YAML</dt> 
 
<dt>XML</dt> 
 
<dt>Data::Dumper</dt> 

</dl>
<p>To activate this feature, you only have to set the &quot;serializer&quot; setting to the format you require, for instance in your config file:</p>

<pre>   serializer: JSON
</pre>
<p>Or directly in your code:</p>

<pre>   set serializer =&gt; 'JSON';
</pre>
<p>From now, all hashrefs or arrayrefs returned by a route will be serialized to the format you chose, and all data received from <b>POST</b> or <b>PUT</b> requests will be automatically deserialized.</p>

<pre>    get '/hello/:name' =&gt; sub {
        # this structure will be returned to the client as
        # {&quot;name&quot;:&quot;$name&quot;}
        return { name =&gt; query_parameters-&gt;get('name') };
    };
</pre>
<p>It's possible to let the client choose which serializer to use. For this, use Dancer2::Serializer::Mutable, and an appropriate serializer will be chosen from the &quot;Content-Type&quot; header.</p>
<p>It's also possible to return a custom error using the send_error keyword. When you don't use a serializer, the &quot;send_error&quot; function will take a string as first parameter (the message), and an optional HTTP code. When using a serializer, the message can be a string, an arrayref or a hashref:</p>

<pre>    get '/hello/:name' =&gt; sub {
        if (...) {
           send_error(&quot;you can't do that&quot;);
           # or
           send_error({reason =&gt; 'access denied', message =&gt; &quot;no&quot;});
        }
    };
</pre>
<p>The content of the error will be serialized using the appropriate serializer.</p> <h3>Using the serializer</h3>
<p>Serializers essentially do two things:</p>
<ul> <li>Deserialize incoming requests <p>When a user makes a request with serialized input, the serializer automatically deserializes it into actual input parameters.</p> </li> <li>Serialize outgoing responses <p>When you return a data structure from a route, it will automatically serialize it for you before returning it to the user.</p> </li>
</ul>
<p><i>Configuring</i></p>
<p>In order to configure a serializer, you just need to pick which format you want for encoding/decoding (e.g. JSON) and set it up using the &quot;serializer&quot; configuration keyword.</p>
<p>It is recommended to explicitly add it in the actual code instead of the configuration file so it doesn't apply automatically to every app that reads the configuration file (unless that's what you want):</p>

<pre>     package MyApp;
     use Dancer2;
     set serializer =&gt; 'JSON'; # Dancer2::Serializer::JSON
     ...
</pre>
<p><i>Using</i></p>
<p>Now that we have a serializer set up, we can just return data structures:</p>

<pre>     get '/' =&gt; sub {
         return { resources =&gt; \%resources };
     };
</pre>
<p>When we return this data structure, it will automatically be serialized into JSON. No other code is necessary.</p>
<p>We also now receive requests in JSON:</p>

<pre>     post '/:entity/:id' =&gt; sub {
         my $entity = route_parameters-&gt;get('entity');
         my $id     = route_parameters-&gt;get('id');
         # input which was sent serialized
         my $user = body_parameters-&gt;get('user');
         ...
     };
</pre>
<p>We can now make a serialized request:</p>

<pre>     $ curl -X POST http://ourdomain/person/16 -d '{&quot;user&quot;:&quot;sawyer_x&quot;}'
</pre>
<p><i>Supporting both serialized and non-serialized routes</i></p>
<p>Serializers are engines. They affect a Dancer Application, which means that once you've set a serializer, <b>all</b> routes within that package will be serialized and deserialized. This is how the feature works.</p>
<p>As suggested above, if you would like to have both, you need to create another application which will not be serialized.</p>
<p>A common usage for this is an API providing serialized endpoints (and receiving serialized requests) and providing rendered pages.</p>

<pre>     # MyApp.pm
     package MyApp;
     use Dancer2;
     # another useful feature:
     set auto_page =&gt; 1;
     get '/' =&gt; sub { template 'index' =&gt; {...} };
     # MyApp/API.pm
     package MyApp::API;
     use Dancer2;
     set serializer =&gt; 'JSON'; # or any other serializer
     get '/' =&gt; sub { +{ resources =&gt; \%resources, ... } };
     # user-specific routes, for example
     prefix '/users' =&gt; sub {
         get '/view'     =&gt; sub {...};
         get '/view/:id' =&gt; sub {...};
         put '/add'      =&gt; sub {...}; # automatically deserialized params
     };
     ...
</pre>
<p>Then those will be mounted together for a single app:</p>

<pre>     # handler: app.pl:
     use MyApp;
     use MyApp::API;
     use Plack::Builder;
     builder {
         mount '/'    =&gt; MyApp-&gt;to_app;
         mount '/api' =&gt; MyApp::API-&gt;to_app;
     };
</pre>
<p>If you want use redirect from a mounted package to the application's root URI, Dancer2::Plugin::RootURIFor makes this possible:</p>

<pre>    package OurWiki;
    use Dancer;
    use Dancer2::Plugin::RootURIFor;
    get '/:some_path' =&gt; sub {
        redirect root_uri_for('/');
    }
</pre>
<p><i>An example: Writing API interfaces</i></p>
<p>This example demonstrates an app that makes a request to a weather API and then displays it dynamically in a web page.</p>
<p>Other than Dancer2 for defining routes, we will use HTTP::Tiny to make the weather API request, JSON to decode it from JSON format, and finally Path::Tiny to provide a fully-qualified path to our template engine.</p>

<pre>     use JSON;
     use Dancer2;
     use HTTP::Tiny;
     use Path::Tiny;
</pre>
<p>Configuration</p>
<p>We use the Template::Toolkit template system for this app. Dancer searches for our templates in our views directory, which defaults to <i>views</i> directory in our current directory. Since we want to put our template in our current directory, we will configure that. However, <i>Template::Toolkit</i> does not want us to provide a relative path without configuring it to allow it. This is a security issue. So, we're using Path::Tiny to create a full path to where we are.</p>
<p>We also unset the default layout, so Dancer won't try to wrap our template with another one. This is a feature in Dancer to allow you to wrap your templates with a layout when your templating system doesn't support it. Since we're not using a layout here, we don't need it.</p>

<pre>     set template =&gt; 'template_toolkit';        # set template engine
     set layout   =&gt; undef;                     # disable layout
     set views    =&gt; Path::Tiny-&gt;cwd-&gt;absolute; # full path to views
</pre>
<p>Now, we define our URL:</p>

<pre>     my $url = 'http://api.openweathermap.org/data/2.5/weather?id=5110629&amp;units=imperial';
</pre>
<p>Route</p>
<p>We will define a main route which, upon a request, will fetch the information from the weather API, decode it, and then display it to the user.</p>
<p>Route definition:</p>

<pre>     get '/' =&gt; sub {
         ...
     };
</pre>
<p>Editing the stub of route dispatching code, we start by making the request and decoding it:</p>

<pre>     # fetch data
     my $res = HTTP::Tiny-&gt;new-&gt;get($url);
     # decode request
     my $data = decode_json $res-&gt;{'content'};
</pre>
<p>The data is not just a flat hash. It's a deep structure. In this example, we will filter it for only the simple keys in the retrieved data:</p>

<pre>     my $metrics = { map +(
         ref $data-&gt;{$_} ? () : ( $_ =&gt; $data-&gt;{$_} )
     ), keys %{$data} };
</pre>
<p>All that is left now is to render it:</p>

<pre>     template index =&gt; { metrics =&gt; $metrics };
</pre>
<p><i>Example: Feeding graph data through AJAX</i></p>
<p>Let us assume we are building an application that uses a plotting library to generate a graph and expects to get its data, which is in the form of word count from an AJAX call.</p>
<p>For the graph, we need the url &quot;/data&quot; to return a JSON representation of the word count data. Dancer in fact has a encode_json() function that takes care of the JSON encapsulation.</p>

<pre>     get '/data' =&gt; sub {
         open my $fh, '&lt;', $count_file;
         my %contestant;
         while (&lt;$fh&gt;) {
             chomp;
             my ( $date, $who, $count ) = split '\s*,\s*';
             my $epoch = DateTime::Format::Flexible-&gt;parse_datetime($date)-&gt;epoch;
             my $time = 1000 * $epoch;
             $contestant{$who}{$time} = $count;
         }
         my @json;  # data structure that is going to be JSONified
         while ( my ( $peep, $data ) = each %contestant ) {
             push @json, {
                 label     =&gt; $peep,
                 hoverable =&gt; \1,    # so that it becomes JavaScript's 'true'
                 data =&gt; [ map  { [ $_, $data-&gt;{$_} ] }
                         sort { $a &lt;=&gt; $b }
                         keys %$data ],
             };
         }
         my $beginning = DateTime::Format::Flexible-&gt;parse_datetime( &quot;2010-11-01&quot;)-&gt;epoch;
         my $end       = DateTime::Format::Flexible-&gt;parse_datetime( &quot;2010-12-01&quot;)-&gt;epoch;
         push @json, {
             label =&gt; 'de par',
             data =&gt; [
                 [$beginning * 1000, 0],
                 [   DateTime-&gt;now-&gt;epoch * 1_000,
                     50_000
                       * (DateTime-&gt;now-&gt;epoch - $beginning)
                       / ($end - $beginning)
                 ]
               ],
         };
         send_as JSON =&gt; \@json ;
     };
</pre> <h2>Dessert Recipes</h2>
<p>(these are tasty tips and tricks that don't fit anywhere else)</p> <h3>Turning off warnings</h3>
<p>The &quot;warnings&quot; pragma is already used when one loads Dancer2. However, if you <i>really</i> do not want the &quot;warnings&quot; pragma (for example, due to an undesired warning about use of undef values), add a &quot;no warnings&quot; pragma to the appropriate block in your module or psgi file.</p> <h3>Troubleshooting hooks</h3>
<p>You can make troubleshooting hook entries easier by ensuring their coderefs are named, either by using Sub::Util or using the refs of regular functions.</p>

<pre>        package MyApp;
        use Dancer2;
        use Sub::Util qw/ set_subname /;
        hook 'before_request' =&gt; 
            set_subname my_before =&gt; sub { ... };
        sub my_after { $::hook_counter++ } 
        hook 'after_request' =&gt; \&amp;my_after;
        ...
</pre>
<p>If you do so, they will appear as part of the core logs:</p>

<pre>    [MyApp] core @2025-06-15 15:02:36&gt; Entering hook core.app.before_request in (eval 274) l. 1
    [MyApp] core @2025-06-15 15:02:36&gt; running hook entry App::HookEntries::my_before in (eval 274) l. 1
    [MyApp] core @2025-06-15 15:02:36&gt; Entering hook core.app.after_request in (eval 274) l. 1
    [MyApp] core @2025-06-15 15:02:36&gt; running hook entry Dancer2::Core::App::__ANON__ in (eval 274) l. 1
    [MyApp] core @2025-06-15 15:02:36&gt; running hook entry App::HookEntries::my_after in (eval 274) l. 1
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
