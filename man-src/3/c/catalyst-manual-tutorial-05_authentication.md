---
title: "Catalyst::Manual::Tutorial::05_Authentication(3)"
name: "catalyst-manual-tutorial-05_authentication"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-tutorial-05_authentication/"
description: "Catalyst::Manual::Tutorial::05_Authentication – Catalyst Tutorial - Chapter 5: Authentication"
---

<p>Catalyst::Manual::Tutorial::05_Authentication – Catalyst Tutorial - Chapter 5: Authentication</p> <h2>OVERVIEW</h2>
<p>This is <b>Chapter 5 of 10</b> for the Catalyst tutorial.</p>
<p>Tutorial Overview</p>
<dl> 
<dt>1.</dt> 
<dd>Introduction</dd> 
<dt>2.</dt> 
<dd>Catalyst Basics</dd> 
<dt>3.</dt> 
<dd>More Catalyst Basics</dd> 
<dt>4.</dt> 
<dd>Basic CRUD</dd> 
<dt>5.</dt> 
<dd><b>05_Authentication</b></dd> 
<dt>6.</dt> 
<dd>Authorization</dd> 
<dt>7.</dt> 
<dd>Debugging</dd> 
<dt>8.</dt> 
<dd>Testing</dd> 
<dt>9.</dt> 
<dd>Advanced CRUD</dd> 
<dt>10.</dt> 
<dd>Appendices</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Now that we finally have a simple yet functional application, we can focus on providing authentication (with authorization coming next in Chapter 6).</p>
<p>This chapter of the tutorial is divided into two main sections: 1) basic, cleartext authentication and 2) hash-based authentication.</p>
<p>Source code for the tutorial in included in the <i>/home/catalyst/Final</i> directory of the Tutorial Virtual machine (one subdirectory per chapter). There are also instructions for downloading the code in Catalyst::Manual::Tutorial::01_Intro.</p> <h2>BASIC AUTHENTICATION</h2>
<p>This section explores how to add authentication logic to a Catalyst application.</p> <h3>Add Users and Roles to the Database</h3>
<p>First, we add both user and role information to the database (we will add the role information here although it will not be used until the authorization section, Chapter 6). Create a new SQL script file by opening <i>myapp02.sql</i> in your editor and insert:</p>

<pre>    --
    -- Add users and role tables, along with a many-to-many join table
    --
    PRAGMA foreign_keys = ON;
    CREATE TABLE users (
        id            INTEGER PRIMARY KEY,
        username      TEXT,
        password      TEXT,
        email_address TEXT,
        first_name    TEXT,
        last_name     TEXT,
        active        INTEGER
    );
    CREATE TABLE role (
        id   INTEGER PRIMARY KEY,
        role TEXT
    );
    CREATE TABLE user_role (
        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE ON UPDATE CASCADE,
        role_id INTEGER REFERENCES role(id) ON DELETE CASCADE ON UPDATE CASCADE,
        PRIMARY KEY (user_id, role_id)
    );
    --
    -- Load up some initial test data
    --
    INSERT INTO users VALUES (1, 'test01', 'mypass', 't01@na.com', 'Joe',  'Blow', 1);
    INSERT INTO users VALUES (2, 'test02', 'mypass', 't02@na.com', 'Jane', 'Doe',  1);
    INSERT INTO users VALUES (3, 'test03', 'mypass', 't03@na.com', 'No',   'Go',   0);
    INSERT INTO role VALUES (1, 'user');
    INSERT INTO role VALUES (2, 'admin');
    INSERT INTO user_role VALUES (1, 1);
    INSERT INTO user_role VALUES (1, 2);
    INSERT INTO user_role VALUES (2, 1);
    INSERT INTO user_role VALUES (3, 1);
</pre>
<p>Then load this into the <i>myapp.db</i> database with the following command:</p>

<pre>    $ sqlite3 myapp.db &lt; myapp02.sql
</pre> <h3>Add User and Role Information to DBIC Schema</h3>
<p>Although we could manually edit the DBIC schema information to include the new tables added in the previous step, let's use the &quot;create=static&quot; option on the DBIC model helper to do most of the work for us:</p>

<pre>    $ script/myapp_create.pl model DB DBIC::Schema MyApp::Schema \
        create=static components=TimeStamp dbi:SQLite:myapp.db \
        on_connect_do=&quot;PRAGMA foreign_keys = ON&quot;
     exists &quot;/home/catalyst/dev/MyApp/script/../lib/MyApp/Model&quot;
     exists &quot;/home/catalyst/dev/MyApp/script/../t&quot;
    Dumping manual schema for MyApp::Schema to directory /home/catalyst/dev/MyApp/script/../lib ...
    Schema dump completed.
     exists &quot;/home/catalyst/dev/MyApp/script/../lib/MyApp/Model/DB.pm&quot;
    $
    $ ls lib/MyApp/Schema/Result
    Author.pm  BookAuthor.pm  Book.pm  Role.pm  User.pm  UserRole.pm
</pre>
<p>Notice how the helper has added three new table-specific Result Source files to the <i>lib/MyApp/Schema/Result</i> directory. And, more importantly, even if there were changes to the existing result source files, those changes would have only been written above the &quot;# DO NOT MODIFY THIS OR ANYTHING ABOVE!&quot; comment and your hand-edited enhancements would have been preserved.</p>
<p>Speaking of &quot;hand-edited enhancements,&quot; we should now add the &quot;many_to_many&quot; relationship information to the User Result Source file. As with the Book, BookAuthor, and Author files in Chapter 3, DBIx::Class::Schema::Loader has automatically created the &quot;has_many&quot; and &quot;belongs_to&quot; relationships for the new User, UserRole, and Role tables. However, as a convenience for mapping Users to their assigned roles (see Chapter 6), we will also manually add a &quot;many_to_many&quot; relationship. Edit <i>lib/MyApp/Schema/Result/User.pm</i> add the following information between the &quot;# DO NOT MODIFY THIS OR ANYTHING ABOVE!&quot; comment and the closing &quot;1;&quot;:</p>

<pre>    # many_to_many():
    #   args:
    #     1) Name of relationship, DBIC will create accessor with this name
    #     2) Name of has_many() relationship this many_to_many() is shortcut for
    #     3) Name of belongs_to() relationship in model class of has_many() above
    #   You must already have the has_many() defined to use a many_to_many().
    __PACKAGE__-&gt;many_to_many(roles =&gt; 'user_roles', 'role');
</pre>
<p>The code for this update is obviously very similar to the edits we made to the &quot;Book&quot; and &quot;Author&quot; classes created in Chapter 3 with one exception: we only defined the &quot;many_to_many&quot; relationship in one direction. Whereas we felt that we would want to map Authors to Books <b>AND</b> Books to Authors, here we are only adding the convenience &quot;many_to_many&quot; in the Users to Roles direction.</p>
<p>Note that we do not need to make any change to the <i>lib/MyApp/Schema.pm</i> schema file. It simply tells DBIC to load all of the Result Class and ResultSet Class files it finds below the <i>lib/MyApp/Schema</i> directory, so it will automatically pick up our new table information.</p> <h3>Sanity-Check of the Development Server Reload</h3>
<p>We aren't ready to try out the authentication just yet; we only want to do a quick check to be sure our model loads correctly. Assuming that you are following along and using the &quot;-r&quot; option on <i>myapp_server.pl</i>, then the development server should automatically reload (if not, press &quot;Ctrl-C&quot; to break out of the server if it's running and then enter <i>script/myapp_server.pl</i> to start it). Look for the three new model objects in the startup debug output:</p>

<pre>    ...
    .-------------------------------------------------------------------+----------.
    | Class                                                             | Type     |
    +-------------------------------------------------------------------+----------+
    | MyApp::Controller::Books                                          | instance |
    | MyApp::Controller::Root                                           | instance |
    | MyApp::Model::DB                                                  | instance |
    | MyApp::Model::DB::Author                                          | class    |
    | MyApp::Model::DB::Book                                            | class    |
    | MyApp::Model::DB::BookAuthor                                      | class    |
    | MyApp::Model::DB::Role                                            | class    |
    | MyApp::Model::DB::User                                            | class    |
    | MyApp::Model::DB::UserRole                                        | class    |
    | MyApp::View::HTML                                                 | instance |
    '-------------------------------------------------------------------+----------'
    ...
</pre>
<p>Again, notice that your &quot;Result Class&quot; classes have been &quot;re-loaded&quot; by Catalyst under &quot;MyApp::Model&quot;.</p> <h3>Include Authentication and Session Plugins</h3>
<p>Edit <i>lib/MyApp.pm</i> and update it as follows (everything below &quot;StackTrace&quot; is new):</p>

<pre>    # Load plugins
    use Catalyst qw/
        -Debug
        ConfigLoader
        Static::Simple
        StackTrace
        Authentication
        Session
        Session::Store::File
        Session::State::Cookie
    /;
</pre>
<p><b>Note:</b> As discussed in Chapter 3, different versions of &quot;Catalyst::Devel&quot; have used a variety of methods to load the plugins, but we are going to use the current Catalyst 5.9 practice of putting them on the &quot;use Catalyst&quot; line.</p>
<p>The &quot;Authentication&quot; plugin supports Authentication while the &quot;Session&quot; plugins are required to maintain state across multiple HTTP requests.</p>
<p>Note that the only required Authentication class is the main one. This is a change that occurred in version 0.09999_01 of the Authentication plugin. You <b>do not need</b> to specify a particular Authentication::Store or &quot;Authentication::Credential&quot; you want to use. Instead, indicate the Store and Credential you want to use in your application configuration (see below).</p>
<p>Make sure you include the additional plugins as new dependencies in the Makefile.PL file something like this:</p>

<pre>    requires 'Catalyst::Plugin::Authentication';
    requires 'Catalyst::Plugin::Session';
    requires 'Catalyst::Plugin::Session::Store::File';
    requires 'Catalyst::Plugin::Session::State::Cookie';
</pre>
<p>Note that there are several options for Session::Store. Session::Store::Memcached is generally a good choice if you are on Unix. If you are running on Windows Session::Store::File is fine. Consult Session::Store and its subclasses for additional information and options (for example to use a database-backed session store).</p> <h3>Configure Authentication</h3>
<p>There are a variety of ways to provide configuration information to Catalyst::Plugin::Authentication. Here we will use Catalyst::Authentication::Realm::SimpleDB because it automatically sets a reasonable set of defaults for us. (Note: the &quot;SimpleDB&quot; here has nothing to do with the SimpleDB offered in Amazon's web services offerings -- here we are only talking about a &quot;simple&quot; way to use your DB as an authentication backend.) Open <i>lib/MyApp.pm</i> and place the following text above the call to &quot;__PACKAGE__-&gt;setup();&quot;:</p>

<pre>    # Configure SimpleDB Authentication
    __PACKAGE__-&gt;config(
        'Plugin::Authentication' =&gt; {
            default =&gt; {
                class           =&gt; 'SimpleDB',
                user_model      =&gt; 'DB::User',
                password_type   =&gt; 'clear',
            },
        },
    );
</pre>
<p>We could have placed this configuration in <i>myapp.conf</i>, but placing it in <i>lib/MyApp.pm</i> is probably a better place since it's not likely something that users of your application will want to change during deployment (or you could use a mixture: leave &quot;class&quot; and &quot;user_model&quot; defined in <i>lib/MyApp.pm</i> as we show above, but place &quot;password_type&quot; in <i>myapp.conf</i> to allow the type of password to be easily modified during deployment). We will stick with putting all of the authentication-related configuration in <i>lib/MyApp.pm</i> for the tutorial, but if you wish to use <i>myapp.conf</i>, just convert to the following code:</p>

<pre>    &lt;Plugin::Authentication&gt;
        &lt;default&gt;
            password_type clear
            user_model    DB::User
            class         SimpleDB
        &lt;/default&gt;
    &lt;/Plugin::Authentication&gt;
</pre>
<p><b>TIP:</b> Here is a short script that will dump the contents of &quot;MyApp-&gt;config&quot; to Config::General format in <i>myapp.conf</i>:</p>

<pre>    $ CATALYST_DEBUG=0 perl -Ilib -e 'use MyApp; use Config::General;
        Config::General-&gt;new-&gt;save_file(&quot;myapp.conf&quot;, MyApp-&gt;config);'
</pre>
<p><b>HOWEVER</b>, if you try out the command above, be sure to delete the &quot;myapp.conf&quot; command. Otherwise, you will wind up with duplicate configurations.</p>
<p><b>NOTE:</b> Because we are using SimpleDB along with a database layout that complies with its default assumptions: we don't need to specify the names of the columns where our username and password information is stored (hence, the &quot;Simple&quot; part of &quot;SimpleDB&quot;). That being said, SimpleDB lets you specify that type of information if you need to. Take a look at &quot;Catalyst::Authentication::Realm::SimpleDB&quot; for details.</p> <h3>Add Login and Logout Controllers</h3>
<p>Use the Catalyst create script to create two stub controller files:</p>

<pre>    $ script/myapp_create.pl controller Login
    $ script/myapp_create.pl controller Logout
</pre>
<p>You could easily use a single controller here. For example, you could have a &quot;User&quot; controller with both &quot;login&quot; and &quot;logout&quot; actions. Remember, Catalyst is designed to be very flexible, and leaves such matters up to you, the designer and programmer.</p>
<p>Then open <i>lib/MyApp/Controller/Login.pm</i>, and update the definition of &quot;sub index&quot; to match:</p>

<pre>    =head2 index
    Login logic
    =cut
    sub index :Path :Args(0) {
        my ($self, $c) = @_;
        # Get the username and password from form
        my $username = $c-&gt;request-&gt;params-&gt;{username};
        my $password = $c-&gt;request-&gt;params-&gt;{password};
        # If the username and password values were found in form
        if ($username &amp;&amp; $password) {
            # Attempt to log the user in
            if ($c-&gt;authenticate({ username =&gt; $username,
                                   password =&gt; $password  } )) {
                # If successful, then let them use the application
                $c-&gt;response-&gt;redirect($c-&gt;uri_for(
                    $c-&gt;controller('Books')-&gt;action_for('list')));
                return;
            } else {
                # Set an error message
                $c-&gt;stash(error_msg =&gt; &quot;Bad username or password.&quot;);
            }
        } else {
            # Set an error message
            $c-&gt;stash(error_msg =&gt; &quot;Empty username or password.&quot;)
                unless ($c-&gt;user_exists);
        }
        # If either of above don't work out, send to the login page
        $c-&gt;stash(template =&gt; 'login.tt2');
    }
</pre>
<p>This controller fetches the &quot;username&quot; and &quot;password&quot; values from the login form and attempts to authenticate the user. If successful, it redirects the user to the book list page. If the login fails, the user will stay at the login page and receive an error message. If the &quot;username&quot; and &quot;password&quot; values are not present in the form, the user will be taken to the empty login form.</p>
<p>Note that we could have used something like &quot;&quot;sub default :Path&quot;&quot;, however, it is generally recommended (partly for historical reasons, and partly for code clarity) only to use &quot;default&quot; in &quot;MyApp::Controller::Root&quot;, and then mainly to generate the 404 not found page for the application.</p>
<p>Instead, we are using &quot;&quot;sub somename :Path :Args(0) {...}&quot;&quot; here to specifically match the URL &quot;/login&quot;. &quot;Path&quot; actions (aka, &quot;literal actions&quot;) create URI matches relative to the namespace of the controller where they are defined. Although &quot;Path&quot; supports arguments that allow relative and absolute paths to be defined, here we use an empty &quot;Path&quot; definition to match on just the name of the controller itself. The method name, &quot;index&quot;, is arbitrary. We make the match even more specific with the :Args(0) action modifier -- this forces the match on <i>only</i> &quot;/login&quot;, not &quot;/login/somethingelse&quot;.</p>
<p>Next, update the corresponding method in <i>lib/MyApp/Controller/Logout.pm</i> to match:</p>

<pre>    =head2 index
    Logout logic
    =cut
    sub index :Path :Args(0) {
        my ($self, $c) = @_;
        # Clear the user's state
        $c-&gt;logout;
        # Send the user to the starting point
        $c-&gt;response-&gt;redirect($c-&gt;uri_for('/'));
    }
</pre> <h3>Add a Login Form TT Template Page</h3>
<p>Create a login form by opening <i>root/src/login.tt2</i> and inserting:</p>

<pre>    [% META title = 'Login' %]
    &lt;!-- Login form --&gt;
    &lt;form method=&quot;post&quot; action=&quot;[% c.uri_for('/login') %]&quot;&gt;
        &lt;table&gt;
            &lt;tr&gt;
                &lt;td&gt;Username:&lt;/td&gt;
                &lt;td&gt;&lt;input type=&quot;text&quot; name=&quot;username&quot; size=&quot;40&quot; /&gt;&lt;/td&gt;
            &lt;/tr&gt;
            &lt;tr&gt;
                &lt;td&gt;Password:&lt;/td&gt;
                &lt;td&gt;&lt;input type=&quot;password&quot; name=&quot;password&quot; size=&quot;40&quot; /&gt;&lt;/td&gt;
            &lt;/tr&gt;
            &lt;tr&gt;
                &lt;td colspan=&quot;2&quot;&gt;&lt;input type=&quot;submit&quot; name=&quot;submit&quot; value=&quot;Submit&quot; /&gt;&lt;/td&gt;
            &lt;/tr&gt;
        &lt;/table&gt;
    &lt;/form&gt;
</pre> <h3>Add Valid User Check</h3>
<p>We need something that provides enforcement for the authentication mechanism -- a <i>global</i> mechanism that prevents users who have not passed authentication from reaching any pages except the login page. This is generally done via an &quot;auto&quot; action/method in <i>lib/MyApp/Controller/Root.pm</i>.</p>
<p>Edit the existing <i>lib/MyApp/Controller/Root.pm</i> class file and insert the following method:</p>

<pre>    =head2 auto
    Check if there is a user and, if not, forward to login page
    =cut
    # Note that 'auto' runs after 'begin' but before your actions and that
    # 'auto's &quot;chain&quot; (all from application path to most specific class are run)
    # See the 'Actions' section of 'Catalyst::Manual::Intro' for more info.
    sub auto :Private {
        my ($self, $c) = @_;
        # Allow unauthenticated users to reach the login page.  This
        # allows unauthenticated users to reach any action in the Login
        # controller.  To lock it down to a single action, we could use:
        #   if ($c-&gt;action eq $c-&gt;controller('Login')-&gt;action_for('index'))
        # to only allow unauthenticated access to the 'index' action we
        # added above.
        if ($c-&gt;controller eq $c-&gt;controller('Login')) {
            return 1;
        }
        # If a user doesn't exist, force login
        if (!$c-&gt;user_exists) {
            # Dump a log message to the development server debug output
            $c-&gt;log-&gt;debug('***Root::auto User not found, forwarding to /login');
            # Redirect the user to the login page
            $c-&gt;response-&gt;redirect($c-&gt;uri_for('/login'));
            # Return 0 to cancel 'post-auto' processing and prevent use of application
            return 0;
        }
        # User found, so return 1 to continue with processing after this 'auto'
        return 1;
    }
</pre>
<p>As discussed in &quot;CREATE A CATALYST CONTROLLER&quot; in Catalyst::Manual::Tutorial::03_MoreCatalystBasics, every &quot;auto&quot; method from the application/root controller down to the most specific controller will be called. By placing the authentication enforcement code inside the &quot;auto&quot; method of <i>lib/MyApp/Controller/Root.pm</i> (or <i>lib/MyApp.pm</i>), it will be called for <i>every</i> request that is received by the entire application.</p> <h3>Displaying Content Only to Authenticated Users</h3>
<p>Let's say you want to provide some information on the login page that changes depending on whether the user has authenticated yet. To do this, open <i>root/src/login.tt2</i> in your editor and add the following lines to the bottom of the file:</p>

<pre>    ...
    &lt;p&gt;
    [%
        # This code illustrates how certain parts of the TT
        # template will only be shown to users who have logged in
    %]
    [% IF c.user_exists %]
        Please Note: You are already logged in as '[% c.user.username %]'.
        You can &lt;a href=&quot;[% c.uri_for('/logout') %]&quot;&gt;logout&lt;/a&gt; here.
    [% ELSE %]
        You need to log in to use this application.
    [% END %]
    [%#
        Note that this whole block is a comment because the &quot;#&quot; appears
        immediate after the &quot;[%&quot; (with no spaces in between).  Although it
        can be a handy way to temporarily &quot;comment out&quot; a whole block of
        TT code, it's probably a little too subtle for use in &quot;normal&quot;
        comments.
    %]
    &lt;/p&gt;
</pre>
<p>Although most of the code is comments, the middle few lines provide a &quot;you are already logged in&quot; reminder if the user returns to the login page after they have already authenticated. For users who have not yet authenticated, a &quot;You need to log in...&quot; message is displayed (note the use of an IF-THEN-ELSE construct in TT).</p> <h3>Try Out Authentication</h3>
<p>The development server should have reloaded each time we edited one of the Controllers in the previous section. Now try going to &lt;http://localhost:3000/books/list&gt; and you should be redirected to the login page, hitting Shift+Reload or Ctrl+Reload if necessary (the &quot;You are already logged in&quot; message should <i>not</i> appear -- if it does, click the &quot;logout&quot; button and try again). Note the &quot;***Root::auto User not found...&quot; debug message in the development server output. Enter username &quot;test01&quot; and password &quot;mypass&quot;, and you should be taken to the Book List page.</p>
<p><b>IMPORTANT NOTE:</b> If you are having issues with authentication on Internet Explorer (or potentially other browsers), be sure to check the system clocks on both your server and client machines. Internet Explorer is very picky about timestamps for cookies. You can use the &quot;ntpq -p&quot; command on the Tutorial Virtual Machine to check time sync and/or use the following command to force a sync:</p>

<pre>    sudo ntpdate-debian
</pre>
<p>Or, depending on your firewall configuration, try it with &quot;-u&quot;:</p>

<pre>    sudo ntpdate-debian -u
</pre>
<p>Note: NTP can be a little more finicky about firewalls because it uses UDP vs. the more common TCP that you see with most Internet protocols. Worse case, you might have to manually set the time on your development box instead of using NTP.</p>
<p>Open <i>root/src/books/list.tt2</i> and add the following lines to the bottom (below the closing &lt;/table&gt; tag):</p>

<pre>    ...
    &lt;p&gt;
        &lt;a href=&quot;[% c.uri_for('/login') %]&quot;&gt;Login&lt;/a&gt;
        &lt;a href=&quot;[% c.uri_for(c.controller.action_for('form_create')) %]&quot;&gt;Create&lt;/a&gt;
    &lt;/p&gt;
</pre>
<p>Reload your browser and you should now see a &quot;Login&quot; and &quot;Create&quot; links at the bottom of the page (as mentioned earlier, you can update template files without a development server reload). Click the first link to return to the login page. This time you <i>should</i> see the &quot;You are already logged in&quot; message.</p>
<p>Finally, click the &quot;You can logout here&quot; link on the &quot;/login&quot; page. You should stay at the login page, but the message should change to &quot;You need to log in to use this application.&quot;</p> <h2>USING PASSWORD HASHES</h2>
<p>In this section we increase the security of our system by converting from cleartext passwords to SHA-1 password hashes that include a random &quot;salt&quot; value to make them extremely difficult to crack, even with dictionary and &quot;rainbow table&quot; attacks.</p>
<p><b>Note:</b> This section is optional. You can skip it and the rest of the tutorial will function normally.</p>
<p>Be aware that even with the techniques shown in this section, the browser still transmits the passwords in cleartext to your application. We are just avoiding the <i>storage</i> of cleartext passwords in the database by using a salted SHA-1 hash. If you are concerned about cleartext passwords between the browser and your application, consider using SSL/TLS, made easy with modules such as Catalyst::Plugin::RequireSSL and Catalyst::ActionRole::RequireSSL.</p> <h3>Re-Run the DBIC::Schema Model Helper to Include DBIx::Class::PassphraseColumn</h3>
<p>Let's re-run the model helper to have it include DBIx::Class::PassphraseColumn in all of the Result Classes it generates for us. Simply use the same command we saw in Chapters 3 and 4, but add &quot;,PassphraseColumn&quot; to the &quot;components&quot; argument:</p>

<pre>    $ script/myapp_create.pl model DB DBIC::Schema MyApp::Schema \
        create=static components=TimeStamp,PassphraseColumn dbi:SQLite:myapp.db \
        on_connect_do=&quot;PRAGMA foreign_keys = ON&quot;
</pre>
<p>If you then open one of the Result Classes, you will see that it includes PassphraseColumn in the &quot;load_components&quot; line. Take a look at <i>lib/MyApp/Schema/Result/User.pm</i> since that's the main class where we want to use hashed and salted passwords:</p>

<pre>    __PACKAGE__-&gt;load_components(&quot;InflateColumn::DateTime&quot;, &quot;TimeStamp&quot;, &quot;PassphraseColumn&quot;);
</pre> <h3>Modify the &quot;password&quot; Column to Use PassphraseColumn</h3>
<p>Open the file <i>lib/MyApp/Schema/Result/User.pm</i> and enter the following text below the &quot;# DO NOT MODIFY THIS OR ANYTHING ABOVE!&quot; line but above the closing &quot;1;&quot;:</p>

<pre>    # Have the 'password' column use a SHA-1 hash and 20-byte salt
    # with RFC 2307 encoding; Generate the 'check_password&quot; method
    __PACKAGE__-&gt;add_columns(
        'password' =&gt; {
            passphrase       =&gt; 'rfc2307',
            passphrase_class =&gt; 'SaltedDigest',
            passphrase_args  =&gt; {
                algorithm   =&gt; 'SHA-1',
                salt_random =&gt; 20,
            },
            passphrase_check_method =&gt; 'check_password',
        },
    );
</pre>
<p>This redefines the automatically generated definition for the password fields at the top of the Result Class file to now use PassphraseColumn logic, storing passwords in RFC 2307 format (&quot;passphrase&quot; is set to &quot;rfc2307&quot;). &quot;passphrase_class&quot; can be set to the name of any &quot;Authen::Passphrase::*&quot; class, such as &quot;SaltedDigest&quot; to use Authen::Passphrase::SaltedDigest, or &quot;BlowfishCrypt&quot; to use Authen::Passphrase::BlowfishCrypt. &quot;passphrase_args&quot; is then used to customize the passphrase class you selected. Here we specified the digest algorithm to use as &quot;SHA-1&quot; and the size of the salt to use, but we could have also specified any other option the selected passphrase class supports.</p> <h3>Load Hashed Passwords in the Database</h3>
<p>Next, let's create a quick script to load some hashed and salted passwords into the &quot;password&quot; column of our &quot;users&quot; table. Open the file <i>set_hashed_passwords.pl</i> in your editor and enter the following text:</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use MyApp::Schema;
    my $schema = MyApp::Schema-&gt;connect('dbi:SQLite:myapp.db');
    my @users = $schema-&gt;resultset('User')-&gt;all;
    foreach my $user (@users) {
        $user-&gt;password('mypass');
        $user-&gt;update;
    }
</pre>
<p>PassphraseColumn lets us simply call &quot;$user-&gt;check_password($password)&quot; to see if the user has supplied the correct password, or, as we show above, call &quot;$user-&gt;update($new_password)&quot; to update the hashed password stored for this user.</p>
<p>Then run the following command:</p>

<pre>    $ DBIC_TRACE=1 perl -Ilib set_hashed_passwords.pl
</pre>
<p>We had to use the &quot;-Ilib&quot; argument to tell Perl to look under the <i>lib</i> directory for our &quot;MyApp::Schema&quot; model.</p>
<p>The DBIC_TRACE output should show that the update worked:</p>

<pre>    $ DBIC_TRACE=1 perl -Ilib set_hashed_passwords.pl
    SELECT me.id, me.username, me.password, me.email_address,
    me.first_name, me.last_name, me.active FROM users me:
    UPDATE users SET password = ? WHERE ( id = ? ):
    '{SSHA}esgz64CpHMo8pMfgIIszP13ft23z/zio04aCwNdm0wc6MDeloMUH4g==', '1'
    UPDATE users SET password = ? WHERE ( id = ? ):
    '{SSHA}FpGhpCJus+Ea9ne4ww8404HH+hJKW/fW+bAv1v6FuRUy2G7I2aoTRQ==', '2'
    UPDATE users SET password = ? WHERE ( id = ? ):
    '{SSHA}ZyGlpiHls8qFBSbHr3r5t/iqcZE602XLMbkSVRRNl6rF8imv1abQVg==', '3'
</pre>
<p>But we can further confirm our actions by dumping the users table:</p>

<pre>    $ sqlite3 myapp.db &quot;select * from users&quot;
    1|test01|{SSHA}esgz64CpHMo8pMfgIIszP13ft23z/zio04aCwNdm0wc6MDeloMUH4g==|t01@na.com|Joe|Blow|1
    2|test02|{SSHA}FpGhpCJus+Ea9ne4ww8404HH+hJKW/fW+bAv1v6FuRUy2G7I2aoTRQ==|t02@na.com|Jane|Doe|1
    3|test03|{SSHA}ZyGlpiHls8qFBSbHr3r5t/iqcZE602XLMbkSVRRNl6rF8imv1abQVg==|t03@na.com|No|Go|0
</pre>
<p>As you can see, the passwords are much harder to steal from the database (not only are the hashes stored, but every hash is different even though the passwords are the same because of the added &quot;salt&quot; value). Also note that this demonstrates how to use a DBIx::Class model outside of your web application -- a very useful feature in many situations.</p> <h3>Enable Hashed and Salted Passwords</h3>
<p>Edit <i>lib/MyApp.pm</i> and update the <b>config()</b> section for &quot;Plugin::Authentication&quot; it to match the following text (the only change is to the &quot;password_type&quot; field):</p>

<pre>    # Configure SimpleDB Authentication
    __PACKAGE__-&gt;config(
        'Plugin::Authentication' =&gt; {
            default =&gt; {
                class           =&gt; 'SimpleDB',
                user_model      =&gt; 'DB::User',
                password_type   =&gt; 'self_check',
            },
        },
    );
</pre>
<p>The use of &quot;self_check&quot; will cause Catalyst::Plugin::Authentication::Store::DBIx::Class to call the &quot;check_password&quot; method we enabled on our &quot;password&quot; columns.</p> <h3>Try Out the Hashed Passwords</h3>
<p>The development server should restart as soon as your save the <i>lib/MyApp.pm</i> file in the previous section. You should now be able to go to &lt;http://localhost:3000/books/list&gt; and login as before. When done, click the &quot;logout&quot; link on the login page (or point your browser at &lt;http://localhost:3000/logout&gt;).</p> <h2>USING THE SESSION FOR FLASH</h2>
<p>As discussed in the previous chapter of the tutorial, &quot;flash&quot; allows you to set variables in a way that is very similar to &quot;stash&quot;, but it will remain set across multiple requests. Once the value is read, it is cleared (unless reset). Although &quot;flash&quot; has nothing to do with authentication, it does leverage the same session plugins. Now that those plugins are enabled, let's go back and update the &quot;delete and redirect with query parameters&quot; code seen at the end of the Basic CRUD chapter of the tutorial to take advantage of &quot;flash&quot;.</p>
<p>First, open <i>lib/MyApp/Controller/Books.pm</i> and modify &quot;sub delete&quot; to match the following (everything after the model search line of code has changed):</p>

<pre>    =head2 delete
    Delete a book
    =cut
    sub delete :Chained('object') :PathPart('delete') :Args(0) {
        my ($self, $c) = @_;
        # Use the book object saved by 'object' and delete it along
        # with related 'book_authors' entries
        $c-&gt;stash-&gt;{object}-&gt;delete;
        # Use 'flash' to save information across requests until it's read
        $c-&gt;flash-&gt;{status_msg} = &quot;Book deleted&quot;;
        # Redirect the user back to the list page
        $c-&gt;response-&gt;redirect($c-&gt;uri_for($self-&gt;action_for('list')));
    }
</pre>
<p>Next, open <i>root/src/wrapper.tt2</i> and update the TT code to pull from flash vs. the &quot;status_msg&quot; query parameter:</p>

<pre>    ...
    &lt;div id=&quot;content&quot;&gt;
        [%# Status and error messages %]
        &lt;span class=&quot;message&quot;&gt;[% status_msg || c.flash.status_msg %]&lt;/span&gt;
        &lt;span class=&quot;error&quot;&gt;[% error_msg %]&lt;/span&gt;
        [%# This is where TT will stick all of your template's contents. -%]
        [% content %]
    &lt;/div&gt;&lt;!-- end content --&gt;
    ...
</pre>
<p>Although the sample above only shows the &quot;content&quot; div, leave the rest of the file intact -- the only change we made to replace &quot;&quot;|| c.request.params.status_msg&quot;&quot; with &quot;&quot;c.flash.status_msg&quot;&quot; in the &quot;&lt;span class=&quot;message&quot;&gt;&quot; line.</p> <h3>Try Out Flash</h3>
<p>Authenticate using the login screen and then point your browser to &lt;http://localhost:3000/books/url_create/Test/1/4&gt; to create an extra several books. Click the &quot;Return to list&quot; link and delete one of the &quot;Test&quot; books you just added. The &quot;flash&quot; mechanism should retain our &quot;Book deleted&quot; status message across the redirect.</p>
<p><b>NOTE:</b> While &quot;flash&quot; will save information across multiple requests, <i>it does get cleared the first time it is read</i>. In general, this is exactly what you want -- the &quot;flash&quot; message will get displayed on the next screen where it's appropriate, but it won't &quot;keep showing up&quot; after that first time (unless you reset it). Please refer to Catalyst::Plugin::Session for additional information.</p>
<p><b>Note:</b> There is also a &quot;flash-to-stash&quot; feature that will automatically load the contents the contents of flash into stash, allowing us to use the more typical &quot;c.flash.status_msg&quot; in our TT template in lieu of the more verbose &quot;status_msg || c.flash.status_msg&quot; we used above. Consult Catalyst::Plugin::Session for additional information.</p> <h3>Switch To Catalyst::Plugin::StatusMessages</h3>
<p>Although the query parameter technique we used in Chapter 4 and the &quot;flash&quot; approach we used above will work in most cases, they both have their drawbacks. The query parameters can leave the status message on the screen longer than it should (for example, if the user hits refresh). And &quot;flash&quot; can display the wrong message on the wrong screen (flash just shows the message on the next page for that user... if the user has multiple windows or tabs open, then the wrong one can get the status message).</p>
<p>Catalyst::Plugin::StatusMessage is designed to address these shortcomings. It stores the messages in the user's session (so they are available across multiple requests), but ties each status message to a random token. By passing this token across the redirect, we are no longer relying on a potentially ambiguous &quot;next request&quot; like we do with flash. And, because the message is deleted the first time it's displayed, the user can hit refresh and still only see the message a single time (even though the URL may continue to reference the token, it's only displayed the first time). The use of &quot;StatusMessage&quot; or a similar mechanism is recommended for all Catalyst applications.</p>
<p>To enable &quot;StatusMessage&quot;, first edit <i>lib/MyApp.pm</i> and add &quot;StatusMessage&quot; to the list of plugins:</p>

<pre>    use Catalyst qw/
        -Debug
        ConfigLoader
        Static::Simple
        StackTrace
        Authentication
        Session
        Session::Store::File
        Session::State::Cookie
        StatusMessage
    /;
</pre>
<p>Then edit <i>lib/MyApp/Controller/Books.pm</i> and modify the &quot;delete&quot; action to match the following:</p>

<pre>    sub delete :Chained('object') :PathPart('delete') :Args(0) {
        my ($self, $c) = @_;
        # Saved the PK id for status_msg below
        my $id = $c-&gt;stash-&gt;{object}-&gt;id;
        # Use the book object saved by 'object' and delete it along
        # with related 'book_authors' entries
        $c-&gt;stash-&gt;{object}-&gt;delete;
        # Redirect the user back to the list page
        $c-&gt;response-&gt;redirect($c-&gt;uri_for($self-&gt;action_for('list'),
            {mid =&gt; $c-&gt;set_status_msg(&quot;Deleted book $id&quot;)}));
    }
</pre>
<p>This uses the &quot;set_status_msg&quot; that the plugin added to $c to save the message under a random token. (If we wanted to save an error message, we could have used &quot;set_error_msg&quot;.) Because &quot;set_status_msg&quot; and &quot;set_error_msg&quot; both return the random token, we can assign that value to the &quot;&quot;mid&quot;&quot; query parameter via &quot;uri_for&quot; as shown above.</p>
<p>Next, we need to make sure that the list page will load display the message. The easiest way to do this is to take advantage of the chained dispatch we implemented in Chapter 4. Edit <i>lib/MyApp/Controller/Books.pm</i> again and update the &quot;base&quot; action to match:</p>

<pre>    sub base :Chained('/') :PathPart('books') :CaptureArgs(0) {
        my ($self, $c) = @_;
        # Store the ResultSet in stash so it's available for other methods
        $c-&gt;stash(resultset =&gt; $c-&gt;model('DB::Book'));
        # Print a message to the debug log
        $c-&gt;log-&gt;debug('*** INSIDE BASE METHOD ***');
        # Load status messages
        $c-&gt;load_status_msgs;
    }
</pre>
<p>That way, anything that chains off &quot;base&quot; will automatically get any status or error messages loaded into the stash. Let's convert the &quot;list&quot; action to take advantage of this. Modify the method signature for &quot;list&quot; from:</p>

<pre>    sub list :Local {
</pre>
<p>to:</p>

<pre>    sub list :Chained('base') :PathPart('list') :Args(0) {
</pre>
<p>Finally, let's clean up the status/error message code in our wrapper template. Edit <i>root/src/wrapper.tt2</i> and change the &quot;content&quot; div to match the following:</p>

<pre>    &lt;div id=&quot;content&quot;&gt;
        [%# Status and error messages %]
        &lt;span class=&quot;message&quot;&gt;[% status_msg %]&lt;/span&gt;
        &lt;span class=&quot;error&quot;&gt;[% error_msg %]&lt;/span&gt;
        [%# This is where TT will stick all of your template's contents. -%]
        [% content %]
    &lt;/div&gt;&lt;!-- end content --&gt;
</pre>
<p>Now go to &lt;http://localhost:3000/books/list&gt; in your browser. Delete another of the &quot;Test&quot; books you added in the previous step. You should get redirection from the &quot;delete&quot; action back to the &quot;list&quot; action, but with a &quot;mid=########&quot; message ID query parameter. The screen should say &quot;Deleted book #&quot; (where # is the PK id of the book you removed). However, if you hit refresh in your browser, the status message is no longer displayed (even though the URL does still contain the message ID token, it is ignored -- thereby keeping the state of our status/error messages in sync with the users actions).</p>
<p>You can jump to the next chapter of the tutorial here: Authorization</p> <h2>AUTHOR</h2>
<p>Kennedy Clark, &quot;hkclark@gmail.com&quot;</p>
<p>Feel free to contact the author for any errors or suggestions, but the best way to report issues is via the CPAN RT Bug system at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Manual&gt;.</p>
<p>Copyright 2006-2011, Kennedy Clark, under the Creative Commons Attribution Share-Alike License Version 3.0 (&lt;https://creativecommons.org/licenses/by-sa/3.0/us/&gt;).</p>
