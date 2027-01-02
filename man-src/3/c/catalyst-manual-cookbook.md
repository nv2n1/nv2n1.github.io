---
title: "Catalyst::Manual::Cookbook(3)"
name: "catalyst-manual-cookbook"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-cookbook/"
description: "Catalyst::Manual::Cookbook – Cooking with Catalyst"
---

<p>Catalyst::Manual::Cookbook – Cooking with Catalyst</p> <h2>DESCRIPTION</h2>
<p>Yummy code like your mum used to bake!</p>  <h2>Basics</h2>
<p>These recipes cover some basic stuff that is worth knowing for Catalyst developers.</p> <h3>Delivering a Custom Error Page</h3>
<p>By default, Catalyst will display its own error page whenever it encounters an error in your application. When running under &quot;-Debug&quot; mode, the error page is a useful screen including the error message and Data::Dump output of the relevant parts of the $c context object. When not in &quot;-Debug&quot;, users see a simple &quot;Please come back later&quot; screen.</p>
<p>To use a custom error page, use a special &quot;end&quot; method to short-circuit the error processing. The following is an example; you might want to adjust it further depending on the needs of your application (for example, any calls to &quot;fillform&quot; will probably need to go into this &quot;end&quot; method; see Catalyst::Plugin::FillInForm).</p>

<pre>    sub end : Private {
        my ( $self, $c ) = @_;
        if ( scalar @{ $c-&gt;error } ) {
            $c-&gt;stash-&gt;{errors}   = $c-&gt;error;
            for my $error ( @{ $c-&gt;error } ) {
                $c-&gt;log-&gt;error($error);
            }
            $c-&gt;stash-&gt;{template} = 'errors.tt';
            $c-&gt;forward('MyApp::View::TT');
            $c-&gt;clear_errors;
        }
        return 1 if $c-&gt;response-&gt;status =~ /^3\d\d$/;
        return 1 if $c-&gt;response-&gt;body;
        unless ( $c-&gt;response-&gt;content_type ) {
            $c-&gt;response-&gt;content_type('text/html; charset=utf-8');
        }
        $c-&gt;forward('MyApp::View::TT');
    }
</pre>
<p>You can manually set errors in your code to trigger this page by calling</p>

<pre>    $c-&gt;error( 'You broke me!' );
</pre> <h3>Disable statistics</h3>
<p>Just add this line to your application class if you don't want those nifty statistics in your debug messages.</p>

<pre>    sub Catalyst::Log::info { }
</pre> <h3>Enable debug status in the environment</h3>
<p>Normally you enable the debugging info by adding the &quot;-Debug&quot; flag to your &quot;use Catalyst&quot; statement . However, you can also enable it using environment variable, so you can (for example) get debug info without modifying your application scripts. Just set &quot;CATALYST_DEBUG&quot; or &quot;&lt;MYAPP&gt;_DEBUG&quot; to a true value.</p> <h3>Sessions</h3>
<p>When you have your users identified, you will want to somehow remember that fact, to save them from having to identify themselves for every single page. One way to do this is to send the username and password parameters in every single page, but that's ugly, and won't work for static pages.</p>
<p>Sessions are a method of saving data related to some transaction, and giving the whole collection a single ID. This ID is then given to the user to return to us on every page they visit while logged in. The usual way to do this is using a browser cookie.</p>
<p>Catalyst uses two types of plugins to represent sessions:</p>
<p><i>State</i></p>
<p>A State module is used to keep track of the state of the session between the users browser, and your application.</p>
<p>A common example is the Cookie state module, which sends the browser a cookie containing the session ID. It will use default value for the cookie name and domain, so will &quot;just work&quot; when used.</p>
<p><i>Store</i></p>
<p>A Store module is used to hold all the data relating to your session, for example the users ID, or the items for their shopping cart. You can store data in memory (FastMmap), in a file (File) or in a database (DBI).</p>
<p><i>Authentication magic</i></p>
<p>If you have included the session modules in your application, the Authentication modules will automagically use your session to save and retrieve the user data for you.</p>
<p><i>Using a session</i></p>
<p>Once the session modules are loaded, the session is available as &quot;$c-&gt;session&quot;, and can be written to and read from as a simple hash reference.</p>
<p><i>EXAMPLE</i></p>

<pre>    package MyApp;
    use Moose;
    use namespace::autoclean;
    use Catalyst  qw/
                        Session
                        Session::Store::FastMmap
                        Session::State::Cookie
                    /;
    extends 'Catalyst';
    __PACKAGE__-&gt;setup;
    package MyApp::Controller::Foo;
    use Moose;
    use namespace::autoclean;
    BEGIN { extends 'Catalyst::Controller' };
    ## Write data into the session
    sub add_item : Local {
        my ( $self, $c ) = @_;
        my $item_id = $c-&gt;req-&gt;params-&gt;{item};
        push @{ $c-&gt;session-&gt;{items} }, $item_id;
    }
    ## A page later we retrieve the data from the session:
    sub get_items : Local {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{items_to_display} = $c-&gt;session-&gt;{items};
    }
</pre>
<p><i>More information</i></p>
<p>Catalyst::Plugin::Session</p>
<p>Catalyst::Plugin::Session::State::Cookie</p>
<p>Catalyst::Plugin::Session::State::URI</p>
<p>Catalyst::Plugin::Session::Store::FastMmap</p>
<p>Catalyst::Plugin::Session::Store::File</p>
<p>Catalyst::Plugin::Session::Store::DBI</p> <h3>Configure your application</h3>
<p>You configure your application with the &quot;config&quot; method in your application class. This can be hard-coded, or brought in from a separate configuration file.</p>
<p><i>Using Config::General</i></p>
<p>Config::General is a method for creating flexible and readable configuration files. It's a great way to keep your Catalyst application configuration in one easy-to-understand location.</p>
<p>Now create <i>myapp.conf</i> in your application home:</p>

<pre>  name     MyApp
  # session; perldoc Catalyst::Plugin::Session::FastMmap
  &lt;Session&gt;
    expires 3600
    rewrite 0
    storage /tmp/myapp.session
  &lt;/Session&gt;
  # emails; perldoc Catalyst::Plugin::Email
  # this passes options as an array :(
  Mail SMTP
  Mail localhost
</pre>
<p>This is equivalent to:</p>

<pre>  # configure base package
  __PACKAGE__-&gt;config( name =&gt; MyApp );
  # configure authentication
  __PACKAGE__-&gt;config(
        'Plugin::Authentication' =&gt; {
            user_class =&gt; 'MyApp::Model::MyDB::Customer',
            ...
        },
  _;
  # configure sessions
  __PACKAGE__-&gt;config(
    session =&gt; {
        expires =&gt; 3600,
        ...
    },
  );
  # configure email sending
  __PACKAGE__-&gt;config( email =&gt; [qw/SMTP localhost/] );
</pre>
<p>Catalyst explains precedence of multiple sources for configuration values, how to access the values in your components, and many 'base' config variables used internally.</p>
<p>See also Config::General.</p> <h2>Skipping your VCS's directories</h2>
<p>Catalyst uses Module::Pluggable to load Models, Views, and Controllers. Module::Pluggable will scan through all directories and load modules it finds. Sometimes you might want to skip some of these directories, for example when your version control system makes a subdirectory with meta-information in every version-controlled directory. While Catalyst skips subversion and CVS directories already, there are other source control systems. Here is the configuration you need to add their directories to the list to skip.</p>
<p>You can make Catalyst skip these directories using the Catalyst config:</p>

<pre>  # Configure the application
  __PACKAGE__-&gt;config(
      name =&gt; 'MyApp',
      setup_components =&gt; { except =&gt; qr/SCCS/ },
  );
</pre>
<p>See the Module::Pluggable manual page for more information on <b>except</b> and other options.</p> <h2>Users and Access Control</h2>
<p>Most multiuser, and some single-user web applications require that users identify themselves, and the application is often required to define those roles. The recipes below describe some ways of doing this.</p> <h3>Authentication (logging in)</h3>
<p>This is extensively covered in other documentation; see in particular Catalyst::Plugin::Authentication and the Authentication chapter of the Tutorial at Catalyst::Manual::Tutorial::06_Authorization.</p> <h3>Pass-through login (and other actions)</h3>
<p>An easy way of having assorted actions that occur during the processing of a request that are orthogonal to its actual purpose - logins, silent commands etc. Provide actions for these, but when they're required for something else fill e.g. a form variable __login and have a sub begin like so:</p>

<pre>    sub begin : Private {
      my ($self, $c) = @_;
      foreach my $action (qw/login docommand foo bar whatever/) {
        if ($c-&gt;req-&gt;params-&gt;{&quot;__${action}&quot;}) {
          $c-&gt;forward($action);
        }
      }
    }
</pre> <h3>Authentication/Authorization</h3>
<p>This is done in several steps:</p>
<dl> 
<dt>Verification</dt> 
<dd>Getting the user to identify themselves, by giving you some piece of information known only to you and the user. Then you can assume that the user is who they say they are. This is called <b>credential</b> <b>verification</b>.</dd> 
<dt>Authorization</dt> 
<dd>Making sure the user only accesses functions you want them to access. This is done by checking the verified user's data against your internal list of groups, or allowed persons for the current page.</dd>
</dl>
<p><i>Modules</i></p>
<p>The Catalyst Authentication system is made up of many interacting modules, to give you the most flexibility possible.</p>
<p>Credential verifiers</p>
<p>A Credential module tables the user input, and passes it to a Store, or some other system, for verification. Typically, a user object is created by either this module or the Store and made accessible by a &quot;$c-&gt;user&quot; call.</p>
<p>Examples:</p>

<pre>    Password - Simple username/password checking.
    HTTPD    - Checks using basic HTTP auth.
    TypeKey  - Check using the typekey system.
</pre>
<p><i>Storage backends</i></p>
<p>A Storage backend contains the actual data representing the users. It is queried by the credential verifiers. Updating the store is not done within this system; you will need to do it yourself.</p>
<p>Examples:</p>

<pre>    DBIC     - Storage using a database via DBIx::Class.
    Minimal  - Storage using a simple hash (for testing).
</pre>
<p><i>User objects</i></p>
<p>A User object is created by either the storage backend or the credential verifier, and is filled with the retrieved user information.</p>
<p>Examples:</p>

<pre>    Hash     - A simple hash of keys and values.
</pre>
<p><i>ACL authorization</i></p>
<p>ACL stands for Access Control List. The ACL plugin allows you to regulate access on a path-by-path basis, by listing which users, or roles, have access to which paths.</p>
<p><i>Roles authorization</i></p>
<p>Authorization by roles is for assigning users to groups, which can then be assigned to ACLs, or just checked when needed.</p>
<p><i>Logging in</i></p>
<p>When you have chosen your modules, all you need to do is call the &quot;$c-&gt;authenticate&quot; method. If called with no parameters, it will try to find suitable parameters, such as <b>username</b> and <b>password</b>, or you can pass it these values.</p>
<p><i>Checking roles</i></p>
<p>Role checking is done by using the &quot;$c-&gt;check_user_roles&quot; method. This will check using the currently logged-in user (via &quot;$c-&gt;user&quot;). You pass it the name of a role to check, and it returns true if the user is a member.</p>
<p><i>EXAMPLE</i></p>

<pre>    package MyApp;
    use Moose;
    use namespace::autoclean;
    extends qw/Catalyst/;
    use Catalyst qw/
        Authentication
        Authorization::Roles
    /;
    __PACKAGE__-&gt;config(
        authentication =&gt; {
            default_realm =&gt; 'test',
            realms =&gt; {
                test =&gt; {
                    credential =&gt; {
                        class          =&gt; 'Password',
                        password_field =&gt; 'password',
                        password_type  =&gt; 'self_check',
                    },
                    store =&gt; {
                        class =&gt; 'Htpasswd',
                        file =&gt; 'htpasswd',
                    },
                },
            },
        },
    );
    package MyApp::Controller::Root;
    use Moose;
    use namespace::autoclean;
    BEGIN { extends 'Catalyst::Controller' }
    __PACKAGE__-&gt;config(namespace =&gt; '');
    sub login : Local {
        my ($self, $c) = @_;
        if ( my $user = $c-&gt;req-&gt;params-&gt;{user}
            and my $password = $c-&gt;req-&gt;param-&gt;{password} )
        {
            if ( $c-&gt;authenticate( username =&gt; $user, password =&gt; $password ) ) {
                $c-&gt;res-&gt;body( &quot;hello &quot; . $c-&gt;user-&gt;name );
            } else {
                # login incorrect
            }
        }
        else {
            # invalid form input
        }
    }
    sub restricted : Local {
        my ( $self, $c ) = @_;
        $c-&gt;detach(&quot;unauthorized&quot;)
            unless $c-&gt;check_user_roles( &quot;admin&quot; );
        # do something restricted here
    }
</pre>
<p><i>Using authentication in a testing environment</i></p>
<p>Ideally, to write tests for authentication/authorization code one would first set up a test database with known data, then use Test::WWW::Mechanize::Catalyst to simulate a user logging in. Unfortunately this can be rather awkward, which is why it's a good thing that the authentication framework is so flexible.</p>
<p>Instead of using a test database, one can simply change the authentication store to something a bit easier to deal with in a testing environment. Additionally, this has the advantage of not modifying one's database, which can be problematic if one forgets to use the testing instead of production database.</p>
<p>Alternatively, if you want to authenticate real users, but not have to worry about their passwords, you can use Catalyst::Authentication::Credential::Testing to force all users to authenticate with a global password.</p>
<p><i>More information</i></p>
<p>Catalyst::Plugin::Authentication has a longer explanation.</p> <h3>Authorization</h3>
<p><i>Introduction</i></p>
<p>Authorization is the step that comes after authentication. Authentication establishes that the user agent is really representing the user we think it's representing, and then authorization determines what this user is allowed to do.</p>
<p><i>Role Based Access Control</i></p>
<p>Under role based access control each user is allowed to perform any number of roles. For example, at a zoo no one but specially trained personnel can enter the moose cage (Mynd you, møøse bites kan be pretty nasti!). For example:</p>

<pre>    package Zoo::Controller::MooseCage;
    sub feed_moose : Local {
        my ( $self, $c ) = @_;
        $c-&gt;model( &quot;Moose&quot; )-&gt;eat( $c-&gt;req-&gt;params-&gt;{food} );
    }
</pre>
<p>With this action, anyone can just come into the moose cage and feed the moose, which is a very dangerous thing. We need to restrict this action, so that only a qualified moose feeder can perform that action.</p>
<p>The Authorization::Roles plugin lets us perform role based access control checks. Let's load it:</p>

<pre>    use parent qw/Catalyst/;
    use Catalyst qw/
                    Authentication
                    Authorization::Roles
                  /;
</pre>
<p>And now our action should look like this:</p>

<pre>    sub feed_moose : Local {
        my ( $self, $c ) = @_;
        if ( $c-&gt;check_roles( &quot;moose_feeder&quot; ) ) {
            $c-&gt;model( &quot;Moose&quot; )-&gt;eat( $c-&gt;req-&gt;params-&gt;{food} );
        } else {
            $c-&gt;stash-&gt;{error} = &quot;unauthorized&quot;;
        }
    }
</pre>
<p>This checks &quot;$c-&gt;user&quot;, and only if the user has <b>all</b> the roles in the list, a true value is returned.</p>
<p>&quot;check_roles&quot; has a sister method, &quot;assert_roles&quot;, which throws an exception if any roles are missing.</p>
<p>Some roles that might actually make sense in, say, a forum application:</p>
<ul> <li>administrator</li> <li>moderator</li>
</ul>
<p>each with a distinct task (system administration versus content administration).</p>
<p><i>Access Control Lists</i></p>
<p>Checking for roles all the time can be tedious and error prone.</p>
<p>The Authorization::ACL plugin lets us declare where we'd like checks to be done automatically for us.</p>
<p>For example, we may want to completely block out anyone who isn't a &quot;moose_feeder&quot; from the entire &quot;MooseCage&quot; controller:</p>

<pre>    Zoo-&gt;deny_access_unless( &quot;/moose_cage&quot;, [qw/moose_feeder/] );
</pre>
<p>The role list behaves in the same way as &quot;check_roles&quot;. However, the ACL plugin isn't limited to just interacting with the Roles plugin. We can use a code reference instead. For example, to allow either moose trainers or moose feeders into the moose cage, we can create a more complex check:</p>

<pre>    Zoo-&gt;deny_access_unless( &quot;/moose_cage&quot;, sub {
        my $c = shift;
        $c-&gt;check_roles( &quot;moose_trainer&quot; ) || $c-&gt;check_roles( &quot;moose_feeder&quot; );
    });
</pre>
<p>The more specific a role, the earlier it will be checked. Let's say moose feeders are now restricted to only the &quot;feed_moose&quot; action, while moose trainers get access everywhere:</p>

<pre>    Zoo-&gt;deny_access_unless( &quot;/moose_cage&quot;, [qw/moose_trainer/] );
    Zoo-&gt;allow_access_if( &quot;/moose_cage/feed_moose&quot;, [qw/moose_feeder/]);
</pre>
<p>When the &quot;feed_moose&quot; action is accessed the second check will be made. If the user is a &quot;moose_feeder&quot;, then access will be immediately granted. Otherwise, the next rule in line will be tested - the one checking for a &quot;moose_trainer&quot;. If this rule is not satisfied, access will be immediately denied.</p>
<p>Rules applied to the same path will be checked in the order they were added.</p>
<p>Lastly, handling access denial events is done by creating an &quot;access_denied&quot; private action:</p>

<pre>    sub access_denied : Private {
        my ( $self, $c, $action ) = @_;
    }
</pre>
<p>This action works much like auto, in that it is inherited across namespaces (not like object oriented code). This means that the &quot;access_denied&quot; action which is <b>nearest</b> to the action which was blocked will be triggered.</p>
<p>If this action does not exist, an error will be thrown, which you can clean up in your &quot;end&quot; private action instead.</p>
<p>Also, it's important to note that if you restrict access to &quot;/&quot; then &quot;end&quot;, &quot;default&quot;, etc. will also be restricted.</p>

<pre>    MyApp-&gt;acl_allow_root_internals;
</pre>
<p>will create rules that permit access to &quot;end&quot;, &quot;begin&quot;, and &quot;auto&quot; in the root of your app (but not in any other controller).</p> <h2>Models</h2>
<p>Models are where application data belongs. Catalyst is extremely flexible with the kind of models that it can use. The recipes here are just the start.</p> <h3>Using existing DBIC (etc.) classes with Catalyst</h3>
<p>Many people have existing Model classes that they would like to use with Catalyst (or, conversely, they want to write Catalyst models that can be used outside of Catalyst, e.g. in a cron job). It's trivial to write a simple component in Catalyst that slurps in an outside Model:</p>

<pre>    package MyApp::Model::DB;
    use base qw/Catalyst::Model::DBIC::Schema/;
    __PACKAGE__-&gt;config(
        schema_class =&gt; 'Some::DBIC::Schema',
        connect_info =&gt; ['dbi:SQLite:foo.db', '', '', {AutoCommit=&gt;1}],
    );
    1;
</pre>
<p>and that's it! Now &quot;Some::DBIC::Schema&quot; is part of your Cat app as &quot;MyApp::Model::DB&quot;.</p> <h3>DBIx::Class as a Catalyst Model</h3>
<p>See Catalyst::Model::DBIC::Schema.</p> <h3>Create accessors to preload static data once per server instance</h3>
<p>When you have data that you want to load just once from the model at startup, instead of for each request, use mk_group_accessors to create accessors and tie them to resultsets in your package that inherits from DBIx::Class::Schema:</p>

<pre>    package My::Schema;
    use base qw/DBIx::Class::Schema/;
    __PACKAGE__-&gt;register_class('RESULTSOURCEMONIKER',
                                'My::Schema::RESULTSOURCE');
    __PACKAGE__-&gt;mk_group_accessors('simple' =&gt;
                                qw(ACCESSORNAME1 ACCESSORNAME2 ACCESSORNAMEn));
    sub connection {
        my ($self, @rest) = @_;
        $self-&gt;next::method(@rest);
        # $self is now a live My::Schema object, complete with DB connection
        $self-&gt;ACCESSORNAME1([ $self-&gt;resultset('RESULTSOURCEMONIKER')-&gt;all ]);
        $self-&gt;ACCESSORNAME2([ $self-&gt;resultset('RESULTSOURCEMONIKER')-&gt;search({ COLUMN =&gt; { '&lt;' =&gt; '30' } })-&gt;all ]);
        $self-&gt;ACCESSORNAMEn([ $self-&gt;resultset('RESULTSOURCEMONIKER')-&gt;find(1) ]);
    }
    1;
</pre>
<p>and now in the controller, you can now access any of these without a per-request fetch:</p>

<pre>    $c-&gt;stash-&gt;{something} = $c-&gt;model('My::Schema')-&gt;schema-&gt;ACCESSORNAME;
</pre> <h3>XMLRPC</h3>
<p>Unlike SOAP, XMLRPC is a very simple (and elegant) web-services protocol, exchanging small XML messages like these:</p>
<p>Request:</p>

<pre>    POST /api HTTP/1.1
    TE: deflate,gzip;q=0.3
    Connection: TE, close
    Accept: text/xml
    Accept: multipart/*
    Host: 127.0.0.1:3000
    User-Agent: SOAP::Lite/Perl/0.60
    Content-Length: 192
    Content-Type: text/xml
    &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
    &lt;methodCall&gt;
        &lt;methodName&gt;add&lt;/methodName&gt;
        &lt;params&gt;
            &lt;param&gt;&lt;value&gt;&lt;int&gt;1&lt;/int&gt;&lt;/value&gt;&lt;/param&gt;
            &lt;param&gt;&lt;value&gt;&lt;int&gt;2&lt;/int&gt;&lt;/value&gt;&lt;/param&gt;
        &lt;/params&gt;
    &lt;/methodCall&gt;
</pre>
<p>Response:</p>

<pre>    Connection: close
    Date: Tue, 20 Dec 2005 07:45:55 GMT
    Content-Length: 133
    Content-Type: text/xml
    Status: 200
    X-Catalyst: 5.70
    &lt;?xml version=&quot;1.0&quot; encoding=&quot;us-ascii&quot;?&gt;
    &lt;methodResponse&gt;
        &lt;params&gt;
            &lt;param&gt;&lt;value&gt;&lt;int&gt;3&lt;/int&gt;&lt;/value&gt;&lt;/param&gt;
        &lt;/params&gt;
    &lt;/methodResponse&gt;
</pre>
<p>Now follow these few steps to implement the application:</p>
<dl> 
<dt>1.</dt> 
<dd>Install Catalyst (5.61 or later), Catalyst::Plugin::XMLRPC (0.06 or later) and SOAP::Lite (for <i>XMLRPCsh.pl</i>).</dd> 
<dt>2.</dt> 
<dd>Create an application framework:  <pre>    % catalyst.pl MyApp
    ...
    % cd MyApp
    </pre> </dd> 
<dt>3.</dt> 
<dd>Add the XMLRPC plugin to MyApp.pm  <pre>    use Catalyst qw/-Debug Static::Simple XMLRPC/;
    </pre> </dd> 
<dt>4.</dt> 
<dd>Add an API controller  <pre>    % ./script/myapp_create.pl controller API
    </pre> </dd> 
<dt>5.</dt> 
<dd>Add a XMLRPC redispatch method and an add method with Remote attribute to <i>lib/MyApp/Controller/API.pm</i>  <pre>    sub default :Path {
        my ( $self, $c ) = @_;
        $c-&gt;xmlrpc;
    }
    sub add : Remote {
        my ( $self, $c, $a, $b ) = @_;
        return $a + $b;
    }
    </pre> <p>The default action is the entry point for each XMLRPC request. It will redispatch every request to methods with Remote attribute in the same class.</p> <p>The &quot;add&quot; method is not a traditional action; it has no private or public path. Only the XMLRPC dispatcher knows it exists.</p> </dd> 
<dt>6.</dt> 
<dd>That's it! You have built your first web service. Let's test it with <i>XMLRPCsh.pl</i> (part of SOAP::Lite):  <pre>    % ./script/myapp_server.pl
    ...
    % XMLRPCsh.pl http://127.0.0.1:3000/api
    Usage: method[(parameters)]
    &gt; add( 1, 2 )
    --- XMLRPC RESULT ---
    '3'
    </pre> </dd>
</dl>
<p><i>Tip</i></p>
<p>Your return data type is usually auto-detected, but you can easily enforce a specific one.</p>

<pre>    sub add : Remote {
        my ( $self, $c, $a, $b ) = @_;
        return RPC::XML::int-&gt;new( $a + $b );
    }
</pre> <h2>Views</h2>
<p>Views pertain to the display of your application. As with models, Catalyst is uncommonly flexible. The recipes below are just a start.</p> <h3>Catalyst::View::TT</h3>
<p>One of the first things you probably want to do when starting a new Catalyst application is set up your View. Catalyst doesn't care how you display your data; you can choose to generate HTML, PDF files, or plain text if you wanted.</p>
<p>Most Catalyst applications use a template system to generate their HTML, and though there are several template systems available, Template Toolkit is probably the most popular.</p>
<p>Once again, the Catalyst developers have done all the hard work, and made things easy for the rest of us. Catalyst::View::TT provides the interface to Template Toolkit, and provides Helpers which let us set it up that much more easily.</p>
<p><i>Creating your View</i></p>
<p>Catalyst::View::TT provides two different helpers for us to use: TT and TTSite.</p>
<p>TT</p>
<p>Create a basic Template Toolkit View using the provided helper script:</p>

<pre>    script/myapp_create.pl view TT TT
</pre>
<p>This will create <i>lib/MyApp/View/MyView.pm</i>, which is going to be pretty empty to start. However, it sets everything up that you need to get started. You can now define which template you want and forward to your view. For instance:</p>

<pre>    sub hello : Local {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{template} = 'hello.tt';
        $c-&gt;forward( $c-&gt;view('TT') );
    }
</pre>
<p>In practice you wouldn't do the forwarding manually, but would use Catalyst::Action::RenderView.</p>
<p>TTSite</p>
<p>Although the TT helper does create a functional, working view, you may find yourself having to create the same template files and changing the same options every time you create a new application. The TTSite helper saves us even more time by creating the basic templates and setting some common options for us.</p>
<p>Once again, you can use the helper script:</p>

<pre>    script/myapp_create.pl view TT TTSite
</pre>
<p>This time, the helper sets several options for us in the generated View.</p>

<pre>    __PACKAGE__-&gt;config({
        CATALYST_VAR =&gt; 'Catalyst',
        INCLUDE_PATH =&gt; [
            MyApp-&gt;path_to( 'root', 'src' ),
            MyApp-&gt;path_to( 'root', 'lib' )
        ],
        PRE_PROCESS  =&gt; 'config/main',
        WRAPPER      =&gt; 'site/wrapper',
        ERROR        =&gt; 'error.tt2',
        TIMER        =&gt; 0
    });
</pre>
<ul> <li>&quot;INCLUDE_PATH&quot; defines the directories that Template Toolkit should search for the template files.</li> <li>&quot;PRE_PROCESS&quot; is used to process configuration options which are common to every template file.</li> <li>&quot;WRAPPER&quot; is a file which is processed with each template, usually used to easily provide a common header and footer for every page.</li>
</ul>
<p>In addition to setting these options, the TTSite helper also created the template and config files for us! In the 'root' directory, you'll notice two new directories: src and lib.</p>
<p>Several configuration files in <i>root/lib/config</i> are called by &quot;PRE_PROCESS&quot;.</p>
<p>The files in <i>root/lib/site</i> are the site-wide templates, called by &quot;WRAPPER&quot;, and display the html framework, control the layout, and provide the templates for the header and footer of your page. Using the template organization provided makes it much easier to standardize pages and make changes when they are (inevitably) needed.</p>
<p>The template files that you will create for your application will go into root/src, and you don't need to worry about putting the &quot;&lt;html&gt;&quot; or &quot;&lt;head&gt;&quot; sections; just put in the content. The &quot;WRAPPER&quot; will the rest of the page around your template for you.</p>
<p><i>&quot;$c-&gt;stash&quot;</i><i></i></p>
<p>Of course, having the template system include the header and footer for you isn't all that we want our templates to do. We need to be able to put data into our templates, and have it appear where and how we want it, right? That's where the stash comes in.</p>
<p>In our controllers, we can add data to the stash, and then access it from the template. For instance:</p>

<pre>    sub hello : Local {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{name} = 'Adam';
        $c-&gt;stash-&gt;{template} = 'hello.tt';
        $c-&gt;forward( $c-&gt;view('TT') );
    }
</pre>
<p>Then, in <i>hello.tt</i>:</p>

<pre>    &lt;strong&gt;Hello, [% name %]!&lt;/strong&gt;
</pre>
<p>When you view this page, it will display &quot;Hello, Adam!&quot;</p>
<p>All of the information in your stash is available, by its name/key, in your templates. And your data don't have to be plain, old, boring scalars. You can pass array references and hash references, too.</p>
<p>In your controller:</p>

<pre>    sub hello : Local {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{names} = [ 'Adam', 'Dave', 'John' ];
        $c-&gt;stash-&gt;{template} = 'hello.tt';
        $c-&gt;forward( $c-&gt;view('TT') );
    }
</pre>
<p>In hello.tt:</p>

<pre>    [% FOREACH name IN names %]
        &lt;strong&gt;Hello, [% name %]!&lt;/strong&gt;&lt;br /&gt;
    [% END %]
</pre>
<p>This allowed us to loop through each item in the arrayref, and display a line for each name that we have.</p>
<p>This is the most basic usage, but Template Toolkit is quite powerful, and allows you to truly keep your presentation logic separate from the rest of your application.</p>
<p><i>&quot;$c-&gt;uri_for()&quot;</i><i></i></p>
<p>One of my favorite things about Catalyst is the ability to move an application around without having to worry that everything is going to break. One of the areas that used to be a problem was with the http links in your template files. For example, suppose you have an application installed at &quot;http://www.domain.com/Calendar&quot;. The links point to &quot;&quot;/Calendar&quot;&quot;, &quot;&quot;/Calendar/2005&quot;&quot;, &quot;&quot;/Calendar/2005/10&quot;&quot;, etc. If you move the application to be at &quot;http://www.mydomain.com/Tools/Calendar&quot;, then all of those links will suddenly break.</p>
<p>That's where &quot;$c-&gt;uri_for()&quot; comes in. This function will merge its parameters with either the base location for the app, or its current namespace. Let's take a look at a couple of examples.</p>
<p>In your template, you can use the following:</p>

<pre>    &lt;a href=&quot;[% c.uri_for('/login') %]&quot;&gt;Login Here&lt;/a&gt;
</pre>
<p>Although the parameter starts with a forward slash, this is relative to the application root, not the webserver root. This is important to remember. So, if your application is installed at &quot;http://www.domain.com/Calendar&quot;, then the link would be &quot;http://www.mydomain.com/Calendar/Login&quot;. If you move your application to a different domain or path, then that link will still be correct.</p>
<p>Likewise,</p>

<pre>    &lt;a href=&quot;[% c.uri_for('2005','10', '24') %]&quot;&gt;October, 24 2005&lt;/a&gt;
</pre>
<p>The first parameter does NOT have a forward slash, and so it will be relative to the current namespace. If the application is installed at &quot;http://www.domain.com/Calendar&quot;. and if the template is called from &quot;MyApp::Controller::Display&quot;, then the link would become &quot;http://www.domain.com/Calendar/Display/2005/10/24&quot;.</p>
<p>If you want to link to a parent uri of your current namespace you can prefix the arguments with multiple '&quot;../&quot;':</p>

<pre>    &lt;a href=&quot;[% c.uri_for('../../view', stashed_object.id) %]&quot;&gt;User view&lt;/a&gt;
</pre>
<p>Once again, this allows you to move your application around without having to worry about broken links. But there's something else, as well. Since the links are generated by &quot;uri_for&quot;, you can use the same template file by several different controllers, and each controller will get the links that its supposed to. Since we believe in Don't Repeat Yourself, this is particularly helpful if you have common elements in your site that you want to keep in one file.</p>
<p>Further Reading:</p>
<p>Catalyst</p>
<p>Catalyst::View::TT</p>
<p>Template</p> <h3>Adding RSS feeds</h3>
<p>Adding RSS feeds to your Catalyst applications is simple. We'll see two different approaches here, but the basic premise is that you forward to the normal view action first to get the objects, then handle the output differently.</p>
<p><i>Using XML::Feed</i></p>
<p>Assuming we have a &quot;view&quot; action that populates 'entries' with some DBIx::Class iterator, the code would look something like this:</p>

<pre>    sub rss : Local {
        my ($self,$c) = @_;
        $c-&gt;forward('view'); # get the entries
        my $feed = XML::Feed-&gt;new('RSS');
        $feed-&gt;title( $c-&gt;config-&gt;{name} . ' RSS Feed' );
        $feed-&gt;link( $c-&gt;req-&gt;base ); # link to the site.
        $feed-&gt;description('Catalyst advent calendar'); Some description
        # Process the entries
        while( my $entry = $c-&gt;stash-&gt;{entries}-&gt;next ) {
            my $feed_entry = XML::Feed::Entry-&gt;new('RSS');
            $feed_entry-&gt;title($entry-&gt;title);
            $feed_entry-&gt;link( $c-&gt;uri_for($entry-&gt;link) );
            $feed_entry-&gt;issued( DateTime-&gt;from_epoch(epoch =&gt; $entry-&gt;created) );
            $feed-&gt;add_entry($feed_entry);
        }
        $c-&gt;res-&gt;body( $feed-&gt;as_xml );
   }
</pre>
<p>With this approach you're pretty sure to get something that validates.</p>
<p>Note that for both of the above approaches, you'll need to set the content type like this:</p>

<pre>    $c-&gt;res-&gt;content_type('application/rss+xml');
</pre>
<p><i>Final words</i></p>
<p>You could generalize the second variant easily by replacing 'RSS' with a variable, so you can generate Atom feeds with the same code.</p>
<p>Now, go ahead and make RSS feeds for all your stuff. The world *needs* updates on your goldfish!</p> <h3>Forcing the browser to download content</h3>
<p>Sometimes you need your application to send content for download. For example, you can generate a comma-separated values (CSV) file for your users to download and import into their spreadsheet program.</p>
<p>Let's say you have an &quot;Orders&quot; controller which generates a CSV file in the &quot;export&quot; action (i.e., &quot;http://localhost:3000/orders/export&quot;):</p>

<pre>    sub export : Local Args(0) {
        my ( $self, $c ) = @_;
        # In a real application, you'd generate this from the database
        my $csv = &quot;1,5.99\n2,29.99\n3,3.99\n&quot;;
        $c-&gt;res-&gt;content_type('text/comma-separated-values');
        $c-&gt;res-&gt;body($csv);
    }
</pre>
<p>Normally the browser uses the last part of the URI to generate a filename for data it cannot display. In this case your browser would likely ask you to save a file named &quot;export&quot;.</p>
<p>Luckily you can have the browser download the content with a specific filename by setting the &quot;Content-Disposition&quot; header:</p>

<pre>    my $filename = 'Important Orders.csv';
    $c-&gt;res-&gt;header('Content-Disposition', qq[attachment; filename=&quot;$filename&quot;]);
</pre>
<p>Note the use of quotes around the filename; this ensures that any spaces in the filename are handled by the browser.</p>
<p>Put this right before calling &quot;$c-&gt;res-&gt;body&quot; and your browser will download a file named <i>Important Orders.csv</i> instead of &quot;export&quot;.</p>
<p>You can also use this to have the browser download content which it normally displays, such as JPEG images or even HTML. Just be sure to set the appropriate content type and disposition.</p> <h2>Controllers</h2>
<p>Controllers are the main point of communication between the web server and your application. Here we explore some aspects of how they work.</p> <h3>Action Types</h3>
<p><i>Introduction</i></p>
<p>A Catalyst application is driven by one or more Controller modules. There are a number of ways that Catalyst can decide which of the methods in your controller modules it should call. Controller methods are also called actions, because they determine how your catalyst application should (re-)act to any given URL. When the application is started up, catalyst looks at all your actions, and decides which URLs they map to.</p>
<p><i>Type attributes</i></p>
<p>Each action is a normal method in your controller, except that it has an attribute attached. These can be one of several types.</p>
<p>Assume our Controller module starts with the following package declaration:</p>

<pre>    package MyApp::Controller::Buckets;
</pre>
<p>and we are running our application on localhost, port 3000 (the test server default).</p>
<dl> 
<dt>Path</dt> 
<dd>A Path attribute also takes an argument, this can be either a relative or an absolute path. A relative path will be relative to the controller namespace, an absolute path will represent an exact matching URL.  <pre>    sub my_handles : Path('handles') { .. }
    </pre> <p>becomes</p>  <pre>    http://localhost:3000/buckets/handles
    </pre> <p>and</p>  <pre>    sub my_handles : Path('/handles') { .. }
    </pre> <p>becomes</p>  <pre>    http://localhost:3000/handles
    </pre> <p>See also: Catalyst::DispatchType::Path</p> </dd> 
<dt>Local</dt> 
<dd>When using a Local attribute, no parameters are needed, instead, the name of the action is matched in the URL. The namespaces created by the name of the controller package is always part of the URL.  <pre>    sub my_handles : Local { .. }
    </pre> <p>becomes</p>  <pre>    http://localhost:3000/buckets/my_handles
    </pre> </dd> 
<dt>Global</dt> 
<dd>A Global attribute is similar to a Local attribute, except that the namespace of the controller is ignored, and matching starts at root.  <pre>    sub my_handles : Global { .. }
    </pre> <p>becomes</p>  <pre>    http://localhost:3000/my_handles
    </pre> </dd> 
<dt>Regex</dt> 
<dd>By now you should have figured that a Regex attribute is just what it sounds like. This one takes a regular expression, and matches starting from root. These differ from the rest as they can match multiple URLs.  <pre>    sub my_handles : Regex('^handles') { .. }
    </pre> <p>matches</p>  <pre>    http://localhost:3000/handles
    </pre> <p>and</p>  <pre>    http://localhost:3000/handles_and_other_parts
    </pre> <p>etc.</p> <p>See also: Catalyst::DispatchType::Regex</p> </dd> 
<dt>LocalRegex</dt> 
<dd>A LocalRegex is similar to a Regex, except it only matches below the current controller namespace.  <pre>    sub my_handles : LocalRegex(^handles') { .. }
    </pre> <p>matches</p>  <pre>    http://localhost:3000/buckets/handles
    </pre> <p>and</p>  <pre>    http://localhost:3000/buckets/handles_and_other_parts
    </pre> <p>etc.</p> </dd> 
<dt>Chained</dt> 
<dd>See Catalyst::DispatchType::Chained for a description of how the chained dispatch type works.</dd> 
<dt>Private</dt> 
<dd>Last but not least, there is the Private attribute, which allows you to create your own internal actions, which can be forwarded to, but won't be matched as URLs.  <pre>    sub my_handles : Private { .. }
    </pre> <p>becomes nothing at all..</p> <p>Catalyst also predefines some special Private actions, which you can override, these are:</p> </dd>
</dl> <dl> 
<dt>default</dt> 
<dd>The default action will be called, if no other matching action is found. If you don't have one of these in your namespace, or any sub part of your namespace, you'll get an error page instead. If you want to find out where it was the user was trying to go, you can look in the request object using &quot;$c-&gt;req-&gt;path&quot;.  <pre>    sub default :Path { .. }
    </pre> <p>works for all unknown URLs, in this controller namespace, or every one if put directly into MyApp.pm.</p> </dd> 
<dt>index</dt> 
<dd>The index action is called when someone tries to visit the exact namespace of your controller. If index, default and matching Path actions are defined, then index will be used instead of default and Path.  <pre>    sub index :Path :Args(0) { .. }
    </pre> <p>becomes</p>  <pre>    http://localhost:3000/buckets
    </pre> </dd> 
<dt>begin</dt> 
<dd>The begin action is called at the beginning of every request involving this namespace directly, before other matching actions are called. It can be used to set up variables/data for this particular part of your app. A single begin action is called, its always the one most relevant to the current namespace.  <pre>    sub begin : Private { .. }
    </pre> <p>is called once when</p>  <pre>    http://localhost:3000/bucket/(anything)?
    </pre> <p>is visited.</p> </dd> 
<dt>end</dt> 
<dd>Like begin, this action is always called for the namespace it is in, after every other action has finished. It is commonly used to forward processing to the View component. A single end action is called, its always the one most relevant to the current namespace.  <pre>    sub end : Private { .. }
    </pre> <p>is called once after any actions when</p>  <pre>    http://localhost:3000/bucket/(anything)?
    </pre> <p>is visited.</p> </dd> 
<dt>auto</dt> 
<dd>Lastly, the auto action is magic in that <b>every</b> auto action in the chain of paths up to and including the ending namespace, will be called. (In contrast, only one of the begin/end/default actions will be called, the relevant one).  <pre>    package MyApp::Controller::Root;
    sub auto : Private { .. }
    </pre> <p>and</p>  <pre> sub auto : Private { .. }
    </pre> <p>will both be called when visiting</p>  <pre>    http://localhost:3000/bucket/(anything)?
    </pre> </dd>
</dl> 
<p><i>A word of warning</i></p>
<p>You can put root actions in your main <i>MyApp.pm</i> file, but this is deprecated, please put your actions into your Root controller.</p>
<p><i>Flowchart</i></p>
<p>A graphical flowchart of how the dispatcher works can be found on the wiki at &lt;https://web.archive.org/web/20190919010727/http://dev.catalystframework.org/attachment/wiki/WikiStart/catalyst-flow.png&gt;.</p> <h3>DRY Controllers with Chained actions</h3>
<p>Imagine that you would like the following paths in your application:</p>
<dl> 
<dt><b>/cd/&lt;ID&gt;/track/&lt;ID&gt;</b></dt> 
<dd>Displays info on a particular track. <p>In the case of a multi-volume CD, this is the track sequence.</p> </dd> 
<dt><b>/cd/&lt;ID&gt;/volume/&lt;ID&gt;/track/&lt;ID&gt;</b></dt> 
<dd>Displays info on a track on a specific volume.</dd>
</dl>
<p>Here is some example code, showing how to do this with chained controllers:</p>

<pre>    package CD::Controller;
    use base qw/Catalyst::Controller/;
    sub root : Chained('/') PathPart('/cd') CaptureArgs(1) {
        my ($self, $c, $cd_id) = @_;
        $c-&gt;stash-&gt;{cd_id} = $cd_id;
        $c-&gt;stash-&gt;{cd} = $self-&gt;model('CD')-&gt;find_by_id($cd_id);
    }
    sub trackinfo : Chained('track') PathPart('') Args(0) RenderView {
        my ($self, $c) = @_;
    }
    package CD::Controller::ByTrackSeq;
    use base qw/CD::Controller/;
    sub track : Chained('root') PathPart('track') CaptureArgs(1) {
        my ($self, $c, $track_seq) = @_;
        $c-&gt;stash-&gt;{track} = $self-&gt;stash-&gt;{cd}-&gt;find_track_by_seq($track_seq);
    }
    package CD::Controller::ByTrackVolNo;
    use base qw/CD::Controller/;
    sub volume : Chained('root') PathPart('volume') CaptureArgs(1) {
        my ($self, $c, $volume) = @_;
        $c-&gt;stash-&gt;{volume} = $volume;
    }
    sub track : Chained('volume') PathPart('track') CaptureArgs(1) {
        my ($self, $c, $track_no) = @_;
        $c-&gt;stash-&gt;{track} = $self-&gt;stash-&gt;{cd}-&gt;find_track_by_vol_and_track_no(
            $c-&gt;stash-&gt;{volume}, $track_no
        );
    }
</pre>
<p>Note that adding other actions (i.e. chain endpoints) which operate on a track is simply a matter of adding a new sub to CD::Controller - no code is duplicated, even though there are two different methods of looking up a track.</p>
<p>This technique can be expanded as needed to fulfil your requirements - for example, if you inherit the first action of a chain from a base class, then mixing in a different base class can be used to duplicate an entire URL hierarchy at a different point within your application.</p> <h3>Component-based Subrequests</h3>
<p>See Catalyst::Plugin::SubRequest.</p> <h3>File uploads</h3>
<p><i>Single file upload with Catalyst</i></p>
<p>To implement uploads in Catalyst, you need to have a HTML form similar to this:</p>

<pre>    &lt;form action=&quot;/upload&quot; method=&quot;post&quot; enctype=&quot;multipart/form-data&quot;&gt;
        &lt;input type=&quot;hidden&quot; name=&quot;form_submit&quot; value=&quot;yes&quot;&gt;
        &lt;input type=&quot;file&quot; name=&quot;my_file&quot;&gt;
        &lt;input type=&quot;submit&quot; value=&quot;Send&quot;&gt;
    &lt;/form&gt;
</pre>
<p>It's very important not to forget &quot;enctype=&quot;multipart/form-data&quot;&quot; in the form.</p>
<p>Catalyst Controller module 'upload' action:</p>

<pre>    sub upload : Global {
        my ($self, $c) = @_;
        if ( $c-&gt;request-&gt;parameters-&gt;{form_submit} eq 'yes' ) {
            if ( my $upload = $c-&gt;request-&gt;upload('my_file') ) {
                my $filename = $upload-&gt;filename;
                my $target   = &quot;/tmp/upload/$filename&quot;;
                unless ( $upload-&gt;link_to($target) || $upload-&gt;copy_to($target) ) {
                    die( &quot;Failed to copy '$filename' to '$target': $!&quot; );
                }
            }
        }
        $c-&gt;stash-&gt;{template} = 'file_upload.html';
    }
</pre>
<p><i>Multiple file upload with Catalyst</i></p>
<p>Code for uploading multiple files from one form needs a few changes:</p>
<p>The form should have this basic structure:</p>

<pre>    &lt;form action=&quot;/upload&quot; method=&quot;post&quot; enctype=&quot;multipart/form-data&quot;&gt;
        &lt;input type=&quot;hidden&quot; name=&quot;form_submit&quot; value=&quot;yes&quot;&gt;
        &lt;input type=&quot;file&quot; name=&quot;file1&quot; size=&quot;50&quot;&gt;&lt;br&gt;
        &lt;input type=&quot;file&quot; name=&quot;file2&quot; size=&quot;50&quot;&gt;&lt;br&gt;
        &lt;input type=&quot;file&quot; name=&quot;file3&quot; size=&quot;50&quot;&gt;&lt;br&gt;
        &lt;input type=&quot;submit&quot; value=&quot;Send&quot;&gt;
    &lt;/form&gt;
</pre>
<p>And in the controller:</p>

<pre>    sub upload : Local {
        my ($self, $c) = @_;
        if ( $c-&gt;request-&gt;parameters-&gt;{form_submit} eq 'yes' ) {
            for my $field ( $c-&gt;req-&gt;upload ) {
                my $upload   = $c-&gt;req-&gt;upload($field);
                my $filename = $upload-&gt;filename;
                my $target   = &quot;/tmp/upload/$filename&quot;;
                unless ( $upload-&gt;link_to($target) || $upload-&gt;copy_to($target) ) {
                    die( &quot;Failed to copy '$filename' to '$target': $!&quot; );
                }
            }
        }
        $c-&gt;stash-&gt;{template} = 'file_upload.html';
    }
</pre>
<p>&quot;for my $field ($c-&gt;req-&gt;upload)&quot; loops automatically over all file input fields and gets input names. After that is basic file saving code, just like in single file upload.</p>
<p>Notice: &quot;die&quot;ing might not be what you want to do, when an error occurs, but it works as an example. A better idea would be to store error $! in &quot;$c-&gt;stash-&gt;{error}&quot; and show a custom error template displaying this message.</p>
<p>For more information about uploads and usable methods look at Catalyst::Request::Upload and Catalyst::Request.</p> <h3>Forwarding with arguments</h3>
<p>Sometimes you want to pass along arguments when forwarding to another action. As of version 5.30, arguments can be passed in the call to &quot;forward&quot;; in earlier versions, you can manually set the arguments in the Catalyst Request object:</p>

<pre>    # version 5.30 and later:
    $c-&gt;forward('/wherever', [qw/arg1 arg2 arg3/]);
    # pre-5.30
    $c-&gt;req-&gt;args([qw/arg1 arg2 arg3/]);
    $c-&gt;forward('/wherever');
</pre>
<p>(See the Catalyst::Manual::Intro Flow_Control section for more information on passing arguments via &quot;forward&quot;.)</p> <h3>Chained dispatch using base classes, and inner packages.</h3>
<pre>    package MyApp::Controller::Base;
    use base qw/Catalyst::Controller/;
    sub key1 : Chained('/')
</pre> <h3>Extending RenderView (formerly DefaultEnd)</h3>
<p>The recommended approach for an &quot;end&quot; action is to use Catalyst::Action::RenderView (taking the place of Catalyst::Plugin::DefaultEnd), which does what you usually need. However there are times when you need to add a bit to it, but don't want to write your own &quot;end&quot; action.</p>
<p>You can extend it like this:</p>
<p>To add something to an &quot;end&quot; action that is called before rendering (this is likely to be what you want), simply place it in the &quot;end&quot; method:</p>

<pre>    sub end : ActionClass('RenderView') {
        my ( $self, $c ) = @_;
        # do stuff here; the RenderView action is called afterwards
    }
</pre>
<p>To add things to an &quot;end&quot; action that are called <i>after</i> rendering, you can set it up like this:</p>

<pre>    sub render : ActionClass('RenderView') { }
    sub end : Private {
        my ( $self, $c ) = @_;
        $c-&gt;forward('render');
        # do stuff here
    }
</pre> <h3>Serving static content</h3>
<p>Serving static content in Catalyst used to be somewhat tricky; the use of Catalyst::Plugin::Static::Simple makes everything much easier. This plugin will automatically serve your static content during development, but allows you to easily switch to Apache (or other server) in a production environment.</p>
<p><i>Introduction to Static::Simple</i></p>
<p>Static::Simple is a plugin that will help to serve static content for your application. By default, it will serve most types of files, excluding some standard Template Toolkit extensions, out of your <b>root</b> file directory. All files are served by path, so if <i>images/me.jpg</i> is requested, then <i>root/images/me.jpg</i> is found and served.</p>
<p><i>Usage</i></p>
<p>Using the plugin is as simple as setting your use line in MyApp.pm to include:</p>

<pre>    use Catalyst qw/Static::Simple/;
</pre>
<p>and already files will be served.</p>
<p><i>Configuring</i></p>
<p>Static content is best served from a single directory within your root directory. Having many different directories such as <i>root/css</i> and <i>root/images</i> requires more code to manage, because you must separately identify each static directory--if you decide to add a <i>root/js</i> directory, you'll need to change your code to account for it. In contrast, keeping all static directories as subdirectories of a main <i>root/static</i> directory makes things much easier to manage. Here's an example of a typical root directory structure:</p>

<pre>    root/
    root/content.tt
    root/controller/stuff.tt
    root/header.tt
    root/static/
    root/static/css/main.css
    root/static/images/logo.jpg
    root/static/js/code.js
</pre>
<p>All static content lives under <i>root/static</i>, with everything else being Template Toolkit files.</p>
<dl> 
<dt>Include Path</dt> 
<dd>You may of course want to change the default locations, and make Static::Simple look somewhere else, this is as easy as:  <pre>    MyApp-&gt;config(
        static =&gt; {
            include_path =&gt; [
                MyApp-&gt;path_to('/'),
                '/path/to/my/files',
            ],
        },
    );
    </pre> <p>When you override include_path, it will not automatically append the normal root path, so you need to add it yourself if you still want it. These will be searched in order given, and the first matching file served.</p> </dd> 
<dt>Static directories</dt> 
<dd>If you want to force some directories to be only static, you can set them using paths relative to the root dir, or regular expressions:  <pre>    MyApp-&gt;config(
        static =&gt; {
            dirs =&gt; [
                'static',
                qr/^(images|css)/,
            ],
        },
    );
    </pre> </dd> 
<dt>File extensions</dt> 
<dd>By default, the following extensions are not served (that is, they will be processed by Catalyst): <b>tmpl, tt, tt2, html, xhtml</b>. This list can be replaced easily:  <pre>    MyApp-&gt;config(
        static =&gt; {
            ignore_extensions =&gt; [
                qw/tmpl tt tt2 html xhtml/
            ],
        },
    );
    </pre> </dd> 
<dt>Ignoring directories</dt> 
<dd>Entire directories can be ignored. If used with include_path, directories relative to the include_path dirs will also be ignored:  <pre>    MyApp-&gt;config( static =&gt; {
        ignore_dirs =&gt; [ qw/tmpl css/ ],
    });
    </pre> </dd>
</dl>
<p><i>More information</i></p>
<p>Catalyst::Plugin::Static::Simple</p>
<p><i>Serving manually with the Static plugin with HTTP::Daemon (myapp_server.pl)</i></p>
<p>In some situations you might want to control things more directly, using Catalyst::Plugin::Static.</p>
<p>In your main application class (MyApp.pm), load the plugin:</p>

<pre>    use Catalyst qw/-Debug FormValidator Static OtherPlugin/;
</pre>
<p>You will also need to make sure your end method does <i>not</i> forward static content to the view, perhaps like this:</p>

<pre>    sub end : Private {
        my ( $self, $c ) = @_;
        $c-&gt;forward( 'MyApp::View::TT' )
            unless ( $c-&gt;res-&gt;body || !$c-&gt;stash-&gt;{template} );
    }
</pre>
<p>This code will only forward to the view if a template has been previously defined by a controller and if there is not already data in &quot;$c-&gt;res-&gt;body&quot;.</p>
<p>Next, create a controller to handle requests for the /static path. Use the Helper to save time. This command will create a stub controller as <i>lib/MyApp/Controller/Static.pm</i>.</p>

<pre>    $ script/myapp_create.pl controller Static
</pre>
<p>Edit the file and add the following methods:</p>

<pre>    # serve all files under /static as static files
    sub default : Path('/static') {
        my ( $self, $c ) = @_;
        # Optional, allow the browser to cache the content
        $c-&gt;res-&gt;headers-&gt;header( 'Cache-Control' =&gt; 'max-age=86400' );
        $c-&gt;serve_static; # from Catalyst::Plugin::Static
    }
    # also handle requests for /favicon.ico
    sub favicon : Path('/favicon.ico') {
        my ( $self, $c ) = @_;
        $c-&gt;serve_static;
    }
</pre>
<p>You can also define a different icon for the browser to use instead of favicon.ico by using this in your HTML header:</p>

<pre>    &lt;link rel=&quot;icon&quot; href=&quot;/static/myapp.ico&quot; type=&quot;image/x-icon&quot; /&gt;
</pre>
<p><i>Common problems with the Static plugin</i></p>
<p>The Static plugin makes use of the &quot;shared-mime-info&quot; package to automatically determine MIME types. This package is notoriously difficult to install, especially on win32 and OS X. For OS X the easiest path might be to install Fink, then use &quot;apt-get install shared-mime-info&quot;. Restart the server, and everything should be fine.</p>
<p>Make sure you are using the latest version (&gt;= 0.16) for best results. If you are having errors serving CSS files, or if they get served as text/plain instead of text/css, you may have an outdated shared-mime-info version. You may also wish to simply use the following code in your Static controller:</p>

<pre>    if ($c-&gt;req-&gt;path =~ /css$/i) {
        $c-&gt;serve_static( &quot;text/css&quot; );
    } else {
        $c-&gt;serve_static;
    }
</pre>
<p><i>Serving Static Files with Apache</i></p>
<p>When using Apache, you can bypass Catalyst and any Static plugins/controllers controller by intercepting requests for the <i>root/static</i> path at the server level. All that is required is to define a DocumentRoot and add a separate Location block for your static content. Here is a complete config for this application under mod_perl 1.x:</p>

<pre>    &lt;Perl&gt;
        use lib qw(/var/www/MyApp/lib);
    &lt;/Perl&gt;
    PerlModule MyApp
    &lt;VirtualHost *&gt;
        ServerName myapp.example.com
        DocumentRoot /var/www/MyApp/root
        &lt;Location /&gt;
            SetHandler perl-script
            PerlHandler MyApp
        &lt;/Location&gt;
        &lt;LocationMatch &quot;/(static|favicon.ico)&quot;&gt;
            SetHandler default-handler
        &lt;/LocationMatch&gt;
    &lt;/VirtualHost&gt;
</pre>
<p>And here's a simpler example that'll get you started:</p>

<pre>    Alias /static/ &quot;/my/static/files/&quot;
    &lt;Location &quot;/static&quot;&gt;
        SetHandler none
    &lt;/Location&gt;
</pre> <h3>Caching</h3>
<p>Catalyst makes it easy to employ several different types of caching to speed up your applications.</p>
<p><i>Cache Plugins</i></p>
<p>There are three wrapper plugins around common CPAN cache modules: Cache::FastMmap, Cache::FileCache, and Cache::Memcached. These can be used to cache the result of slow operations.</p>
<p>The Catalyst Advent Calendar uses the FileCache plugin to cache the rendered XHTML version of the source POD document. This is an ideal application for a cache because the source document changes infrequently but may be viewed many times.</p>

<pre>    use Catalyst qw/Cache::FileCache/;
    ...
    use File::stat;
    sub render_pod : Local {
        my ( self, $c ) = @_;
        # the cache is keyed on the filename and the modification time
        # to check for updates to the file.
        my $file  = $c-&gt;path_to( 'root', '2005', '11.pod' );
        my $mtime = ( stat $file )-&gt;mtime;
        my $cached_pod = $c-&gt;cache-&gt;get(&quot;$file $mtime&quot;);
        if ( !$cached_pod ) {
            $cached_pod = do_slow_pod_rendering();
            # cache the result for 12 hours
            $c-&gt;cache-&gt;set( &quot;$file $mtime&quot;, $cached_pod, '12h' );
        }
        $c-&gt;stash-&gt;{pod} = $cached_pod;
    }
</pre>
<p>We could actually cache the result forever, but using a value such as 12 hours allows old entries to be automatically expired when they are no longer needed.</p>
<p><i>Page Caching</i></p>
<p>Another method of caching is to cache the entire HTML page. While this is traditionally handled by a frontend proxy server like Squid, the Catalyst PageCache plugin makes it trivial to cache the entire output from frequently-used or slow actions.</p>
<p>Many sites have a busy content-filled front page that might look something like this. It probably takes a while to process, and will do the exact same thing for every single user who views the page.</p>

<pre>    sub front_page : Path('/') {
        my ( $self, $c ) = @_;
        $c-&gt;forward( 'get_news_articles' );
        $c-&gt;forward( 'build_lots_of_boxes' );
        $c-&gt;forward( 'more_slow_stuff' );
        $c-&gt;stash-&gt;{template} = 'index.tt';
    }
</pre>
<p>We can add the PageCache plugin to speed things up.</p>

<pre>    use Catalyst qw/Cache::FileCache PageCache/;
    sub front_page : Path ('/') {
        my ( $self, $c ) = @_;
        $c-&gt;cache_page( 300 );
        # same processing as above
    }
</pre>
<p>Now the entire output of the front page, from &lt;html&gt; to &lt;/html&gt;, will be cached for 5 minutes. After 5 minutes, the next request will rebuild the page and it will be re-cached.</p>
<p>Note that the page cache is keyed on the page URI plus all parameters, so requests for / and /?foo=bar will result in different cache items. Also, only GET requests will be cached by the plugin.</p>
<p>You can even get that frontend Squid proxy to help out by enabling HTTP headers for the cached page.</p>

<pre>    MyApp-&gt;config(
        page_cache =&gt; {
            set_http_headers =&gt; 1,
        },
    );
</pre>
<p>This would now set the following headers so proxies and browsers may cache the content themselves.</p>

<pre>    Cache-Control: max-age=($expire_time - time)
    Expires: $expire_time
    Last-Modified: $cache_created_time
</pre>
<p><i>Template Caching</i></p>
<p>Template Toolkit provides support for caching compiled versions of your templates. To enable this in Catalyst, use the following configuration. TT will cache compiled templates keyed on the file mtime, so changes will still be automatically detected.</p>

<pre>    package MyApp::View::TT;
    use strict;
    use warnings;
    use base 'Catalyst::View::TT';
    __PACKAGE__-&gt;config(
        COMPILE_DIR =&gt; '/tmp/template_cache',
    );
    1;
</pre>
<p><i>More Info</i></p>
<p>See the documentation for each cache plugin for more details and other available configuration options.</p>
<p>Catalyst::Plugin::Cache::FastMmap Catalyst::Plugin::Cache::FileCache Catalyst::Plugin::Cache::Memcached Catalyst::Plugin::PageCache &quot;Caching and Compiling Options&quot; in Template::Manual::Config</p> <h2>Testing</h2>
<p>Testing is an integral part of the web application development process. Tests make multi developer teams easier to coordinate, and they help ensure that there are no nasty surprises after upgrades or alterations.</p> <h3>Testing</h3>
<p>Catalyst provides a convenient way of testing your application during development and before deployment in a real environment.</p>
<p>Catalyst::Test makes it possible to run the same tests both locally (without an external daemon) and against a remote server via HTTP.</p>
<p><i>Tests</i></p>
<p>Let's examine a skeleton application's <i>t/</i> directory:</p>

<pre>    mundus:~/MyApp chansen$ ls -l t/
    total 24
    -rw-r--r--  1 chansen  chansen   95 18 Dec 20:50 01app.t
    -rw-r--r--  1 chansen  chansen  190 18 Dec 20:50 02pod.t
    -rw-r--r--  1 chansen  chansen  213 18 Dec 20:50 03podcoverage.t
</pre>
<dl> 
<dt><i>01app.t</i></dt> 
<dd>Verifies that the application loads, compiles, and returns a successful response.</dd> 
<dt><i>02pod.t</i></dt> 
<dd>Verifies that all POD is free from errors. Only executed if the &quot;TEST_POD&quot; environment variable is true.</dd> 
<dt><i>03podcoverage.t</i></dt> 
<dd>Verifies that all methods/functions have POD coverage. Only executed if the &quot;TEST_POD&quot; environment variable is true.</dd>
</dl>
<p><i>Creating tests</i></p>

<pre>    mundus:~/MyApp chansen$ cat t/01app.t | perl -ne 'printf( &quot;%2d  %s&quot;, $., $_ )'
    1  use Test::More tests =&gt; 2;
    2  BEGIN { use_ok( Catalyst::Test, 'MyApp' ) }
    3
    4  ok( request('/')-&gt;is_success );
</pre>
<p>The first line declares how many tests we are going to run, in this case two. The second line tests and loads our application in test mode. The fourth line verifies that our application returns a successful response.</p>
<p>Catalyst::Test exports two functions, &quot;request&quot; and &quot;get&quot;. Each can take three different arguments:</p>
<dl> 
<dt>A string which is a relative or absolute URI.</dt> 
<dd> <pre>    request('/my/path');
    request('http://www.host.com/my/path');
    </pre> </dd> 
<dt>An instance of URI.</dt> 
<dd> <pre>    request( URI-&gt;new('http://www.host.com/my/path') );
    </pre> </dd> 
<dt>An instance of HTTP::Request.</dt> 
<dd> <pre>    request( HTTP::Request-&gt;new( GET =&gt; 'http://www.host.com/my/path') );
    </pre> </dd>
</dl>
<p>&quot;request&quot; returns an instance of HTTP::Response and &quot;get&quot; returns the content (body) of the response.</p>
<p><i>Running tests locally</i></p>

<pre>    mundus:~/MyApp chansen$ CATALYST_DEBUG=0 TEST_POD=1 prove --lib lib/ t/
    t/01app............ok
    t/02pod............ok
    t/03podcoverage....ok
    All tests successful.
    Files=3, Tests=4,  2 wallclock secs ( 1.60 cusr +  0.36 csys =  1.96 CPU)
</pre>
<p>&quot;CATALYST_DEBUG=0&quot; ensures that debugging is off; if it's enabled you will see debug logs between tests.</p>
<p>&quot;TEST_POD=1&quot; enables POD checking and coverage.</p>
<p>&quot;prove&quot; A command-line tool that makes it easy to run tests. You can find out more about it from the links below.</p>
<p><i>Running tests remotely</i></p>

<pre>    mundus:~/MyApp chansen$ CATALYST_SERVER=http://localhost:3000/ prove --lib lib/ t/01app.t
    t/01app....ok
    All tests successful.
    Files=1, Tests=2,  0 wallclock secs ( 0.40 cusr +  0.01 csys =  0.41 CPU)
</pre>
<p>&quot;CATALYST_SERVER=http://localhost:3000/&quot; is the absolute deployment URI of your application. In &quot;CGI&quot; or &quot;FastCGI&quot; it should be the host and path to the script.</p>
<p><i>Test::WWW::Mechanize and Catalyst</i></p>
<p>Be sure to check out Test::WWW::Mechanize::Catalyst. It makes it easy to test HTML, forms and links. A short example of usage:</p>

<pre>    use Test::More tests =&gt; 6;
    BEGIN { use_ok( Test::WWW::Mechanize::Catalyst, 'MyApp' ) }
    my $mech = Test::WWW::Mechanize::Catalyst-&gt;new;
    $mech-&gt;get_ok(&quot;http://localhost/&quot;, 'Got index page');
    $mech-&gt;title_like( qr/^MyApp on Catalyst/, 'Got right index title' );
    ok( $mech-&gt;find_link( text_regex =&gt; qr/^Wiki/i ), 'Found link to Wiki' );
    ok( $mech-&gt;find_link( text_regex =&gt; qr/^Mailing-List/i ), 'Found link to Mailing-List' );
    ok( $mech-&gt;find_link( text_regex =&gt; qr/^IRC channel/i ), 'Found link to IRC channel' );
</pre>
<p><i>Further Reading</i></p>
<ul> <li>Catalyst::Test</li> <li>Test::WWW::Mechanize::Catalyst</li> <li>Test::WWW::Mechanize</li> <li>WWW::Mechanize</li> <li>LWP::UserAgent</li> <li>HTML::Form</li> <li>HTTP::Message</li> <li>HTTP::Request</li> <li>HTTP::Request::Common</li> <li>HTTP::Response</li> <li>HTTP::Status</li> <li>URI</li> <li>Test::More</li> <li>Test::Pod</li> <li>Test::Pod::Coverage</li> <li>prove (Test::Harness)</li>
</ul>
<p><i>More Information</i></p>
<ul> <li>Catalyst::Plugin::Authorization::Roles</li> <li>Catalyst::Plugin::Authorization::ACL</li>
</ul> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
