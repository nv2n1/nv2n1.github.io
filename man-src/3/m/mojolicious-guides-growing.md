---
title: "Mojolicious::Guides::Growing(3)"
name: "mojolicious-guides-growing"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-guides-growing/"
description: "Mojolicious::Guides::Growing – Growing Mojolicious applications"
---

<p>Mojolicious::Guides::Growing – Growing Mojolicious applications</p> <h2>OVERVIEW</h2>
<p>This document explains the process of starting a Mojolicious::Lite prototype from scratch and growing it into a well-structured Mojolicious application. The final result of this guide is also available as an example application &lt;https://github.com/mojolicious/mojo/tree/main/examples/login&gt;.</p> <h2>CONCEPTS</h2>
<p>Essentials every Mojolicious developer should know.</p> <h3>Model View Controller</h3>
<p>MVC is a software architectural pattern for graphical user interface programming originating in Smalltalk-80, that separates application logic, presentation and input.</p>

<pre>           +------------+    +-------+    +------+
  Input -&gt; | Controller | -&gt; | Model | -&gt; | View | -&gt; Output
           +------------+    +-------+    +------+
</pre>
<p>A slightly modified version of the pattern moving some application logic into the <i>controller</i> is the foundation of pretty much every web framework these days, including Mojolicious.</p>

<pre>              +----------------+     +-------+
  Request  -&gt; |                | &lt;-&gt; | Model |
              |                |     +-------+
              |   Controller   |
              |                |     +-------+
  Response &lt;- |                | &lt;-&gt; | View  |
              +----------------+     +-------+
</pre>
<p>The <i>controller</i> receives a request from a user, passes incoming data to the <i>model</i> and retrieves data from it, which then gets turned into an actual response by the <i>view</i>. But note that this pattern is just a guideline that most of the time results in cleaner more maintainable code, not a rule that should be followed at all costs.</p> <h3>REpresentational State Transfer</h3>
<p>REST is a software architectural style for distributed hypermedia systems such as the web. While it can be applied to many protocols it is most commonly used with HTTP these days. In REST terms, when you are opening a URL like &quot;http://mojolicious.org/foo&quot; with your browser, you are basically asking the web server for the HTML <i>representation</i> of the &quot;http://mojolicious.org/foo&quot; <i>resource</i>.</p>

<pre>  +--------+                                  +--------+
  |        | -&gt; http://mojolicious.org/foo -&gt; |        |
  | Client |                                  | Server |
  |        | &lt;-  &lt;html&gt;Mojo rocks!&lt;/html&gt;  &lt;- |        |
  +--------+                                  +--------+
</pre>
<p>The fundamental idea here is that all resources are uniquely addressable with URLs and every resource can have different representations such as HTML, RSS or JSON. User interface concerns are separated from data storage concerns and all session state is kept client-side.</p>

<pre>  +---------+                        +------------+
  |         | -&gt;    PUT /foo      -&gt; |            |
  |         | -&gt;    Hello World!  -&gt; |            |
  |         |                        |            |
  |         | &lt;-    201 CREATED   &lt;- |            |
  |         |                        |            |
  |         | -&gt;    GET /foo      -&gt; |            |
  | Browser |                        | Web Server |
  |         | &lt;-    200 OK        &lt;- |            |
  |         | &lt;-    Hello World!  &lt;- |            |
  |         |                        |            |
  |         | -&gt;    DELETE /foo   -&gt; |            |
  |         |                        |            |
  |         | &lt;-    200 OK        &lt;- |            |
  +---------+                        +------------+
</pre>
<p>While HTTP methods such as &quot;PUT&quot;, &quot;GET&quot; and &quot;DELETE&quot; are not directly part of REST they go well with it and are commonly used to manipulate <i>resources</i>.</p> <h3>Sessions</h3>
<p>HTTP was designed as a stateless protocol, web servers don't know anything about previous requests, which makes user-friendly login systems tricky. Sessions solve this problem by allowing web applications to keep stateful information across several HTTP requests.</p>

<pre>  GET /login?user=sebastian&amp;pass=s3cret HTTP/1.1
  Host: mojolicious.org
  HTTP/1.1 200 OK
  Set-Cookie: sessionid=987654321
  Content-Length: 10
  Hello sebastian.
  GET /protected HTTP/1.1
  Host: mojolicious.org
  Cookie: sessionid=987654321
  HTTP/1.1 200 OK
  Set-Cookie: sessionid=987654321
  Content-Length: 16
  Hello again sebastian.
</pre>
<p>Traditionally all session data was stored on the server-side and only session IDs were exchanged between browser and web server in the form of cookies.</p>

<pre>  Set-Cookie: session=hmac-sha256(base64(json($session)))
</pre>
<p>In Mojolicious however we are taking this concept one step further by storing everything JSON serialized and Base64 encoded in HMAC-SHA256 signed, or ChaCha20-Poly1305 encrypted cookies, which is more compatible with the REST philosophy and reduces infrastructure requirements.</p> <h3>Test-Driven Development</h3>
<p>TDD is a software development process where the developer starts writing failing test cases that define the desired functionality and then moves on to producing code that passes these tests. There are many advantages such as always having good test coverage and code being designed for testability, which will in turn often prevent future changes from breaking old code. Much of Mojolicious was developed using TDD.</p> <h2>PROTOTYPE</h2>
<p>One of the main differences between Mojolicious and other web frameworks is that it also includes Mojolicious::Lite, a micro web framework optimized for rapid prototyping.</p> <h3>Differences</h3>
<p>You likely know the feeling, you've got a really cool idea and want to try it as quickly as possible, that's exactly why Mojolicious::Lite applications don't need more than a single file.</p>

<pre>  myapp.pl   # Templates and even static files can be inlined
</pre>
<p>Full Mojolicious applications on the other hand are much closer to a well organized CPAN distribution to maximize maintainability.</p>

<pre>  myapp                            # Application directory
  |- script                        # Script directory
  |  +- my_app                     # Application script
  |- lib                           # Library directory
  |  |- MyApp.pm                   # Application class
  |  +- MyApp                      # Application namespace
  |     +- Controller              # Controller namespace
  |        +- Example.pm           # Controller class
  |- my_app.yml                    # Configuration file
  |- t                             # Test directory
  |  +- basic.t                    # Random test
  |- log                           # Log directory
  |  +- development.log            # Development mode log file
  |- public                        # Static file directory (served automatically)
  |   |-- assets                   # Static assets created by bundlers
  |   |   `-- *generated assets*
  |   +- index.html                # Static HTML file
  +- templates                     # Template directory
     |- layouts                    # Template directory for layouts
     |  +- default.html.ep         # Layout template
     +- example                    # Template directory for &quot;Example&quot; controller
        +- welcome.html.ep         # Template for &quot;welcome&quot; action
</pre>
<p>Both application skeletons can be automatically generated with the commands Mojolicious::Command::Author::generate::lite_app and Mojolicious::Command::Author::generate::app.</p>

<pre>  $ mojo generate lite-app myapp.pl
  $ mojo generate app MyApp
</pre>
<p>Feature-wise both are almost equal, the only real differences are organizational, so each one can be gradually transformed into the other.</p> <h3>Foundation</h3>
<p>We start our new application with a single executable Perl script.</p>

<pre>  $ mkdir myapp
  $ cd myapp
  $ touch myapp.pl
  $ chmod 744 myapp.pl
</pre>
<p>This will be the foundation for our login manager example application.</p>

<pre>  #!/usr/bin/env perl
  use Mojolicious::Lite -signatures;
  get '/' =&gt; sub ($c) {
    $c-&gt;render(text =&gt; 'Hello World!');
  };
  app-&gt;start;
</pre>
<p>The built-in development web server makes working on your application a lot of fun thanks to automatic reloading.</p>

<pre>  $ morbo ./myapp.pl
  Web application available at http://127.0.0.1:3000
</pre>
<p>Just save your changes and they will be automatically in effect the next time you refresh your browser.</p> <h3>A bird's-eye view</h3>
<p>It all starts with an HTTP request like this, sent by your browser.</p>

<pre>  GET / HTTP/1.1
  Host: localhost:3000
</pre>
<p>Once the request has been received by the web server through the event loop, it will be passed on to Mojolicious, where it will be handled in a few simple steps.</p>
<dl> 
<dt>1.</dt> 
<dd>Check if a static file exists that would meet the requirements.</dd> 
<dt>2.</dt> 
<dd>Try to find a route that would meet the requirements.</dd> 
<dt>3.</dt> 
<dd>Dispatch the request to this route, usually reaching one or more actions.</dd> 
<dt>4.</dt> 
<dd>Process the request, maybe generating a response with the renderer.</dd> 
<dt>5.</dt> 
<dd>Return control to the web server, and if no response has been generated yet, wait for a non-blocking operation to do so through the event loop.</dd>
</dl>
<p>With our application the router would have found an action in step 2, and rendered some text in step 4, resulting in an HTTP response like this being sent back to the browser.</p>

<pre>  HTTP/1.1 200 OK
  Content-Length: 12
  Hello World!
</pre> <h3>Model</h3>
<p>In Mojolicious we consider web applications simple frontends for existing business logic. That means Mojolicious is by design entirely <i>model</i> layer agnostic, and you just use whatever Perl modules you like most.</p>

<pre>  $ mkdir -p lib/MyApp/Model
  $ touch lib/MyApp/Model/Users.pm
  $ chmod 644 lib/MyApp/Model/Users.pm
</pre>
<p>Our login manager will use a plain old Perl module abstracting away all logic related to matching usernames and passwords. The name &quot;MyApp::Model::Users&quot; is an arbitrary choice, and is simply used to make the separation of concerns more visible.</p>

<pre>  package MyApp::Model::Users;
  use strict;
  use warnings;
  use experimental qw(signatures);
  use Mojo::Util qw(secure_compare);
  my $USERS = {
    joel      =&gt; 'las3rs',
    marcus    =&gt; 'lulz',
    sebastian =&gt; 'secr3t'
  };
  sub new ($class) { bless {}, $class }
  sub check ($self, $user, $pass) {
    # Success
    return 1 if $USERS-&gt;{$user} &amp;&amp; secure_compare $USERS-&gt;{$user}, $pass;
    # Fail
    return undef;
  }
  1;
</pre>
<p>A simple helper can be registered with the function &quot;helper&quot; in Mojolicious::Lite to make our model available to all actions and templates.</p>

<pre>  #!/usr/bin/env perl
  use Mojolicious::Lite -signatures;
  use lib qw(lib);
  use MyApp::Model::Users;
  # Helper to lazy initialize and store our model object
  helper users =&gt; sub { state $users = MyApp::Model::Users-&gt;new };
  # /?user=sebastian&amp;pass=secr3t
  any '/' =&gt; sub ($c) {
    # Query parameters
    my $user = $c-&gt;param('user') || '';
    my $pass = $c-&gt;param('pass') || '';
    # Check password
    return $c-&gt;render(text =&gt; &quot;Welcome $user.&quot;) if $c-&gt;users-&gt;check($user, $pass);
    # Failed
    $c-&gt;render(text =&gt; 'Wrong username or password.');
  };
  app-&gt;start;
</pre>
<p>The method &quot;param&quot; in Mojolicious::Controller is used to access query parameters, &quot;POST&quot; parameters, file uploads and route placeholders, all at once.</p> <h3>Testing</h3>
<p>In Mojolicious we take testing very seriously and try to make it a pleasant experience.</p>

<pre>  $ mkdir t
  $ touch t/login.t
  $ chmod 644 t/login.t
</pre>
<p>Test::Mojo is a scriptable HTTP user agent designed specifically for testing, with many fun state-of-the-art features such as CSS selectors based on Mojo::DOM.</p>

<pre>  use Test::More;
  use Test::Mojo;
  # Include application
  use Mojo::File qw(curfile);
  require(curfile-&gt;dirname-&gt;sibling('myapp.pl'));
  # Allow 302 redirect responses
  my $t = Test::Mojo-&gt;new;
  $t-&gt;ua-&gt;max_redirects(1);
  # Test if the HTML login form exists
  $t-&gt;get_ok('/')
    -&gt;status_is(200)
    -&gt;element_exists('form input[name=&quot;user&quot;]')
    -&gt;element_exists('form input[name=&quot;pass&quot;]')
    -&gt;element_exists('form input[type=&quot;submit&quot;]');
  # Test login with valid credentials
  $t-&gt;post_ok('/' =&gt; form =&gt; {user =&gt; 'sebastian', pass =&gt; 'secr3t'})
    -&gt;status_is(200)
    -&gt;text_like('html body' =&gt; qr/Welcome sebastian/);
  # Test accessing a protected page
  $t-&gt;get_ok('/protected')-&gt;status_is(200)-&gt;text_like('a' =&gt; qr/Logout/);
  # Test if HTML login form shows up again after logout
  $t-&gt;get_ok('/logout')
    -&gt;status_is(200)
    -&gt;element_exists('form input[name=&quot;user&quot;]')
    -&gt;element_exists('form input[name=&quot;pass&quot;]')
    -&gt;element_exists('form input[type=&quot;submit&quot;]');
  done_testing();
</pre>
<p>Your application won't pass these tests, but from now on you can use them to check your progress.</p>

<pre>  $ prove -l
  $ prove -l t/login.t
  $ prove -l -v t/login.t
</pre>
<p>Or perform quick requests right from the command line with Mojolicious::Command::get.</p>

<pre>  $ ./myapp.pl get /
  Wrong username or password.
  $ ./myapp.pl get -v '/?user=sebastian&amp;pass=secr3t'
  GET /?user=sebastian&amp;pass=secr3t HTTP/1.1
  User-Agent: Mojolicious (Perl)
  Accept-Encoding: gzip
  Content-Length: 0
  Host: localhost:59472
  HTTP/1.1 200 OK
  Date: Sun, 18 Jul 2010 13:09:58 GMT
  Server: Mojolicious (Perl)
  Content-Length: 12
  Content-Type: text/plain
  Welcome sebastian.
</pre> <h3>State keeping</h3>
<p>Sessions in Mojolicious pretty much just work out of the box once you start using the method &quot;session&quot; in Mojolicious::Controller, there is no setup required, but we suggest setting a more secure passphrase with &quot;secrets&quot; in Mojolicious.</p>

<pre>  app-&gt;secrets(['Mojolicious rocks']);
</pre>
<p>This passphrase is used by the HMAC-SHA256 algorithm to make signed cookies tamper resistant and can be changed at any time to invalidate all existing sessions.</p>

<pre>  $c-&gt;session(user =&gt; 'sebastian');
  my $user = $c-&gt;session('user');
</pre>
<p>By default all sessions expire after one hour, for more control you can use the &quot;expiration&quot; session value to set an expiration date in seconds from now.</p>

<pre>  $c-&gt;session(expiration =&gt; 3600);
</pre>
<p>And the whole session can be deleted by using the &quot;expires&quot; session value to set an absolute expiration date in the past.</p>

<pre>  $c-&gt;session(expires =&gt; 1);
</pre>
<p>For data that should only be visible on the next request, like a confirmation message after a 302 redirect performed with &quot;redirect_to&quot; in Mojolicious::Plugin::DefaultHelpers, you can use the flash, accessible through &quot;flash&quot; in Mojolicious::Plugin::DefaultHelpers.</p>

<pre>  $c-&gt;flash(message =&gt; 'Everything is fine.');
  $c-&gt;redirect_to('goodbye');
</pre>
<p>Just remember that all session data gets serialized with Mojo::JSON and stored in HMAC-SHA256 signed cookies, which usually have a 4096 byte (4KiB) limit, depending on browser.</p> <h3>Final prototype</h3>
<p>A final &quot;myapp.pl&quot; prototype passing all of the tests above could look like this.</p>

<pre>  #!/usr/bin/env perl
  use Mojolicious::Lite -signatures;
  use lib qw(lib);
  use MyApp::Model::Users;
  # Make signed cookies tamper resistant
  app-&gt;secrets(['Mojolicious rocks']);
  helper users =&gt; sub { state $users = MyApp::Model::Users-&gt;new };
  # Main login action
  any '/' =&gt; sub ($c) {
    # Query or POST parameters
    my $user = $c-&gt;param('user') || '';
    my $pass = $c-&gt;param('pass') || '';
    # Check password and render &quot;index.html.ep&quot; if necessary
    return $c-&gt;render unless $c-&gt;users-&gt;check($user, $pass);
    # Store username in session
    $c-&gt;session(user =&gt; $user);
    # Store a friendly message for the next page in flash
    $c-&gt;flash(message =&gt; 'Thanks for logging in.');
    # Redirect to protected page with a 302 response
    $c-&gt;redirect_to('protected');
  } =&gt; 'index';
  # Make sure user is logged in for actions in this group
  group {
    under sub ($c) {
      # Redirect to main page with a 302 response if user is not logged in
      return 1 if $c-&gt;session('user');
      $c-&gt;redirect_to('index');
      return undef;
    };
    # A protected page auto rendering &quot;protected.html.ep&quot;
    get '/protected';
  };
  # Logout action
  get '/logout' =&gt; sub ($c) {
    # Expire and in turn clear session automatically
    $c-&gt;session(expires =&gt; 1);
    # Redirect to main page with a 302 response
    $c-&gt;redirect_to('index');
  };
  app-&gt;start;
  __DATA__
  @@ index.html.ep
  % layout 'default';
  %= form_for index =&gt; begin
    % if (param 'user') {
      &lt;b&gt;Wrong name or password, please try again.&lt;/b&gt;&lt;br&gt;
    % }
    Name:&lt;br&gt;
    %= text_field 'user'
    &lt;br&gt;Password:&lt;br&gt;
    %= password_field 'pass'
    &lt;br&gt;
    %= submit_button 'Login'
  % end
  @@ protected.html.ep
  % layout 'default';
  % if (my $msg = flash 'message') {
    &lt;b&gt;&lt;%= $msg %&gt;&lt;/b&gt;&lt;br&gt;
  % }
  Welcome &lt;%= session 'user' %&gt;.&lt;br&gt;
  %= link_to Logout =&gt; 'logout'
  @@ layouts/default.html.ep
  &lt;!DOCTYPE html&gt;
  &lt;html&gt;
    &lt;head&gt;&lt;title&gt;Login Manager&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;&lt;%= content %&gt;&lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>And the directory structure should be looking like this now.</p>

<pre>  myapp
  |- myapp.pl
  |- lib
  |  +- MyApp
  |     +- Model
  |        +- Users.pm
  +- t
     +- login.t
</pre>
<p>Our templates are using quite a few features of the renderer, Mojolicious::Guides::Rendering explains them all in great detail.</p> <h2>WELL-STRUCTURED APPLICATION</h2>
<p>Due to the flexibility of Mojolicious there are many variations of the actual growing process, but this should give you a good overview of the possibilities.</p> <h3>Inflating templates</h3>
<p>All templates and static files inlined in the &quot;DATA&quot; section can be automatically turned into separate files in the &quot;templates&quot; and &quot;public&quot; directories with the command Mojolicious::Command::Author::inflate.</p>

<pre>  $ ./myapp.pl inflate
</pre>
<p>Those directories have a higher precedence, so inflating can also be a great way to allow your users to customize their applications.</p> <h3>Simplified application class</h3>
<p>This is the heart of every full Mojolicious application and always gets instantiated during server startup.</p>

<pre>  $ touch lib/MyApp.pm
  $ chmod 644 lib/MyApp.pm
</pre>
<p>We will start by extracting all actions from &quot;myapp.pl&quot; and turn them into simplified hybrid routes in the Mojolicious::Routes router, none of the actual action code needs to be changed.</p>

<pre>  package MyApp;
  use Mojo::Base 'Mojolicious', -signatures;
  use MyApp::Model::Users;
  sub startup ($self) {
    $self-&gt;secrets(['Mojolicious rocks']);
    $self-&gt;helper(users =&gt; sub { state $users = MyApp::Model::Users-&gt;new });
    my $r = $self-&gt;routes;
    $r-&gt;any('/' =&gt; sub ($c) {
      my $user = $c-&gt;param('user') || '';
      my $pass = $c-&gt;param('pass') || '';
      return $c-&gt;render unless $c-&gt;users-&gt;check($user, $pass);
      $c-&gt;session(user =&gt; $user);
      $c-&gt;flash(message =&gt; 'Thanks for logging in.');
      $c-&gt;redirect_to('protected');
    } =&gt; 'index');
    my $logged_in = $r-&gt;under(sub ($c) {
      return 1 if $c-&gt;session('user');
      $c-&gt;redirect_to('index');
      return undef;
    });
    $logged_in-&gt;get('/protected');
    $r-&gt;get('/logout' =&gt; sub ($c) {
      $c-&gt;session(expires =&gt; 1);
      $c-&gt;redirect_to('index');
    });
  }
  1;
</pre>
<p>The &quot;startup&quot; method gets called right after instantiation and is the place where the whole application gets set up. Since full Mojolicious applications can use nested routes they have no need for &quot;group&quot; blocks.</p> <h3>Simplified application script</h3>
<p>&quot;myapp.pl&quot; itself can now be turned into a simplified application script to allow running tests again.</p>

<pre>  #!/usr/bin/env perl
  use Mojo::Base -strict;
  use lib qw(lib);
  use Mojolicious::Commands;
  # Start command line interface for application
  Mojolicious::Commands-&gt;start_app('MyApp');
</pre>
<p>And the directory structure of our hybrid application should be looking like this.</p>

<pre>  myapp
  |- myapp.pl
  |- lib
  |  |- MyApp.pm
  |  +- MyApp
  |     +- Model
  |        +- Users.pm
  |- t
  |  +- login.t
  +- templates
     |- layouts
     |  +- default.html.ep
     |- index.html.ep
     +- protected.html.ep
</pre> <h3>Controller class</h3>
<p>Hybrid routes are a nice intermediate step, but to maximize maintainability it makes sense to split our action code from its routing information.</p>

<pre>  $ mkdir lib/MyApp/Controller
  $ touch lib/MyApp/Controller/Login.pm
  $ chmod 644 lib/MyApp/Controller/Login.pm
</pre>
<p>Once again the actual action code does not need to change, we just rename $c to $self since the controller is now the invocant.</p>

<pre>  package MyApp::Controller::Login;
  use Mojo::Base 'Mojolicious::Controller', -signatures;
  sub index ($self) {
    my $user = $self-&gt;param('user') || '';
    my $pass = $self-&gt;param('pass') || '';
    return $self-&gt;render unless $self-&gt;users-&gt;check($user, $pass);
    $self-&gt;session(user =&gt; $user);
    $self-&gt;flash(message =&gt; 'Thanks for logging in.');
    $self-&gt;redirect_to('protected');
  }
  sub logged_in ($self) {
    return 1 if $self-&gt;session('user');
    $self-&gt;redirect_to('index');
    return undef;
  }
  sub logout ($self) {
    $self-&gt;session(expires =&gt; 1);
    $self-&gt;redirect_to('index');
  }
  1;
</pre>
<p>All Mojolicious::Controller controllers are plain old Perl classes and get instantiated on demand.</p> <h3>Application class</h3>
<p>The application class &quot;lib/MyApp.pm&quot; can now be reduced to model and routing information.</p>

<pre>  package MyApp;
  use Mojo::Base 'Mojolicious', -signatures;
  use MyApp::Model::Users;
  sub startup ($self) {
    $self-&gt;secrets(['Mojolicious rocks']);
    $self-&gt;helper(users =&gt; sub { state $users = MyApp::Model::Users-&gt;new });
    my $r = $self-&gt;routes;
    $r-&gt;any('/')-&gt;to('login#index')-&gt;name('index');
    my $logged_in = $r-&gt;under('/')-&gt;to('login#logged_in');
    $logged_in-&gt;get('/protected')-&gt;to('login#protected');
    $r-&gt;get('/logout')-&gt;to('login#logout');
  }
  1;
</pre>
<p>The router allows many different route variations, Mojolicious::Guides::Routing explains them all in great detail.</p> <h3>Templates</h3>
<p>Templates are our views, and usually bound to controllers, so they need to be moved into the appropriate directories.</p>

<pre>  $ mkdir templates/login
  $ mv templates/index.html.ep templates/login/index.html.ep
  $ mv templates/protected.html.ep templates/login/protected.html.ep
</pre> <h3>Script</h3>
<p>Finally &quot;myapp.pl&quot; can be moved into a &quot;script&quot; directory and renamed to &quot;my_app&quot; to follow the CPAN standard.</p>

<pre>  $ mkdir script
  $ mv myapp.pl script/my_app
</pre>
<p>Just a few small details change, instead of a relative path to lib we now use Mojo::File to get an absolute path, allowing us to start the application from outside its home directory.</p>

<pre>  #!/usr/bin/env perl
  use strict;
  use warnings;
  use Mojo::File qw(curfile);
  use lib curfile-&gt;dirname-&gt;sibling('lib')-&gt;to_string;
  use Mojolicious::Commands;
  # Start command line interface for application
  Mojolicious::Commands-&gt;start_app('MyApp');
</pre> <h3>Simplified tests</h3>
<p>Full Mojolicious applications are a little easier to test, so &quot;t/login.t&quot; can be simplified.</p>

<pre>  use Mojo::Base -strict;
  use Test::More;
  use Test::Mojo;
  my $t = Test::Mojo-&gt;new('MyApp');
  $t-&gt;ua-&gt;max_redirects(1);
  subtest 'Test login workflow' =&gt; sub {
    $t-&gt;get_ok('/')
      -&gt;status_is(200)
      -&gt;element_exists('form input[name=&quot;user&quot;]')
      -&gt;element_exists('form input[name=&quot;pass&quot;]')
      -&gt;element_exists('form input[type=&quot;submit&quot;]');
    $t-&gt;post_ok('/' =&gt; form =&gt; {user =&gt; 'sebastian', pass =&gt; 'secr3t'})
      -&gt;status_is(200)
      -&gt;text_like('html body' =&gt; qr/Welcome sebastian/);
    $t-&gt;get_ok('/protected')-&gt;status_is(200)-&gt;text_like('a' =&gt; qr/Logout/);
    $t-&gt;get_ok('/logout')
      -&gt;status_is(200)
      -&gt;element_exists('form input[name=&quot;user&quot;]')
      -&gt;element_exists('form input[name=&quot;pass&quot;]')
      -&gt;element_exists('form input[type=&quot;submit&quot;]');
  };
  done_testing();
</pre>
<p>And our final directory structure should be looking like this.</p>

<pre>  myapp
  |- script
  |  +- my_app
  |- lib
  |  |- MyApp.pm
  |  +- MyApp
  |     |- Controller
  |     |  +- Login.pm
  |     +- Model
  |        +- Users.pm
  |- t
  |  +- login.t
  +- templates
     |- layouts
     |  +- default.html.ep
     +- login
        |- index.html.ep
        +- protected.html.ep
</pre>
<p>Test-driven development takes a little getting used to, but can be a very powerful tool.</p> <h2>MORE</h2>
<p>You can continue with Mojolicious::Guides now or take a look at the Mojolicious wiki &lt;https://github.com/mojolicious/mojo/wiki&gt;, which contains a lot more documentation and examples by many different authors.</p> <h2>SUPPORT</h2>
<p>If you have any questions the documentation might not yet answer, don't hesitate to ask in the Forum &lt;https://forum.mojolicious.org&gt;, or on IRC &lt;https://web.libera.chat/#mojo&gt;.</p>
