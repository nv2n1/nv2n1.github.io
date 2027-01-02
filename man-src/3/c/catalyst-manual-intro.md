---
title: "Catalyst::Manual::Intro(3)"
name: "catalyst-manual-intro"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-intro/"
description: "Catalyst::Manual::Intro – Introduction to Catalyst"
---

<p>Catalyst::Manual::Intro – Introduction to Catalyst</p> <h2>DESCRIPTION</h2>
<p>This is a brief introduction to Catalyst. It explains the most important features of how Catalyst works and shows how to get a simple application up and running quickly. For an introduction (without code) to Catalyst itself, and why you should be using it, see Catalyst::Manual::About. For a systematic step-by-step introduction to writing an application with Catalyst, see Catalyst::Manual::Tutorial.</p> <h3>What is Catalyst?</h3>
<p>Catalyst is an elegant web application framework, extremely flexible yet extremely simple. It's similar to Ruby on Rails, Spring (Java), and Maypole, upon which it was originally based. Its most important design philosophy is to provide easy access to all the tools you need to develop web applications, with few restrictions on how you need to use these tools. However, this does mean that it is always possible to do things in a different way. Other web frameworks are <i>initially</i> simpler to use, but achieve this by locking the programmer into a single set of tools. Catalyst's emphasis on flexibility means that you have to think more to use it. We view this as a feature. For example, this leads to Catalyst being better suited to system integration tasks than other web frameworks.</p>
<p><i>MVC</i></p>
<p>Catalyst follows the Model-View-Controller (MVC) design pattern, allowing you to easily separate concerns, like content, presentation, and flow control, into separate modules. This separation allows you to modify code that handles one concern without affecting code that handles the others. Catalyst promotes the re-use of existing Perl modules that already handle common web application concerns well.</p>
<p>Here's how the Model, View, and Controller map to those concerns, with examples of well-known Perl modules you may want to use for each.</p>
<ul> <li><b>Model</b> <p>Access and modify content (data). DBIx::Class, Class::DBI, Xapian, Net::LDAP...</p> </li> <li><b>View</b> <p>Present content to the user. Template Toolkit, Mason, HTML::Template...</p> </li> <li><b>Controller</b> <p>Control the whole request phase, check parameters, dispatch actions, flow control. This is the meat of where Catalyst works.</p> </li>
</ul>
<p>If you're unfamiliar with MVC and design patterns, you may want to check out the original book on the subject, <i>Design Patterns</i>, by Gamma, Helm, Johnson, and Vlissides, also known as the Gang of Four (GoF). Many, many web application frameworks are based on MVC, which is becoming a popular design paradigm for the world wide web.</p>
<p><i>Flexibility</i></p>
<p>Catalyst is much more flexible than many other frameworks. Rest assured you can use your favorite Perl modules with Catalyst.</p>
<ul> <li><b>Multiple Models, Views, and Controllers</b> <p>To build a Catalyst application, you handle each type of concern inside special modules called &quot;Components&quot;. Often this code will be very simple, just calling out to Perl modules like those listed above under &quot;MVC&quot;. Catalyst handles these components in a very flexible way. Use as many Models, Views, and Controllers as you like, using as many different Perl modules as you like, all in the same application. Want to manipulate multiple databases, and retrieve some data via LDAP? No problem. Want to present data from the same Model using Template Toolkit and PDF::Template? Easy.</p> </li> <li><b>Reuseable Components</b> <p>Not only does Catalyst promote the re-use of already existing Perl modules, it also allows you to re-use your Catalyst components in multiple Catalyst applications.</p> </li> <li><b>Unrestrained URL-to-Action Dispatching</b> <p>Catalyst allows you to dispatch any URLs to any application &quot;Actions&quot;, even through regular expressions! Unlike most other frameworks, it doesn't require mod_rewrite or class and method names in URLs.</p> <p>With Catalyst you register your actions and address them directly. For example:</p>  <pre>    sub hello : Local {
        my ( $self, $context ) = @_;
        $context-&gt;response-&gt;body('Hello World!');
    }
    </pre> <p>Now http://localhost:3000/hello prints &quot;Hello World!&quot;.</p> <p>Note that actions with the &quot; :Local &quot; attribute are equivalent to using a :Path('action_name')  attribute, so our action could be equivalently:</p>  <pre>    sub hi : Path('hello') {
        my ( $self, $context ) = @_;
        $context-&gt;response-&gt;body('Hello World!');
    }
    </pre> </li> <li><b>Support for CGI, mod_perl, Apache::Request, FastCGI</b> <p>Use Catalyst::Engine::Apache or Catalyst::Engine::CGI. Another interesting engine is Catalyst::Engine::HTTP::Prefork - available from CPAN separately - which will turn the built server into a fully fledged production ready server (although you'll probably want to run it behind a front end proxy if you end up using it).</p> </li> <li>PSGI Support <p>Starting with Catalyst version 5.9 Catalyst ships with PSGI integration for even more powerful and flexible testing and deployment options. See Catalyst::PSGI for details.</p> </li>
</ul>
<p><i>Simplicity</i></p>
<p>The best part is that Catalyst implements all this flexibility in a very simple way.</p>
<ul> <li><b>Building Block Interface</b> <p>Components interoperate very smoothly. For example, Catalyst automatically makes a &quot;Context&quot; object available to every component. Via the context, you can access the request object, share data between components, and control the flow of your application. Building a Catalyst application feels a lot like snapping together toy building blocks, and everything just works.</p> </li> <li><b>Component Auto-Discovery</b> <p>No need to &quot;use&quot; all of your components. Catalyst automatically finds and loads them.</p> </li> <li><b>Pre-Built Components for Popular Modules</b> <p>See Catalyst::Model::DBIC::Schema for DBIx::Class, or Catalyst::View::TT for Template Toolkit.</p> </li> <li><b>Built-in Test Framework</b> <p>Catalyst comes with a built-in, lightweight http server and test framework, making it easy to test applications from the web browser, and the command line.</p> </li> <li><b>Helper Scripts</b> <p>Catalyst provides helper scripts to quickly generate running starter code for components and unit tests. Install Catalyst::Devel and see Catalyst::Helper.</p> </li>
</ul> <h3>Quickstart</h3>
<p>Here's how to install Catalyst and get a simple application up and running, using the helper scripts described above.</p>
<p><i>Install</i></p>
<p>Installation of Catalyst should be straightforward:</p>

<pre>    # perl -MCPAN -e 'install Catalyst::Runtime'
    # perl -MCPAN -e 'install Catalyst::Devel'
    # perl -MCPAN -e 'install Catalyst::View::TT'
</pre>
<p><i>Setup</i></p>

<pre>    $ catalyst.pl MyApp
    # output omitted
    $ cd MyApp
    $ script/myapp_create.pl controller Library::Login
</pre>
<p>Frank Speiser's Amazon EC2 Catalyst SDK</p>
<p>There are currently two flavors of publicly available Amazon Machine Images (AMI) that include all the elements you'd need to begin developing in a fully functional Catalyst environment within minutes. See Catalyst::Manual::Installation for more details.</p>
<p><i>Run</i></p>

<pre>    $ script/myapp_server.pl
</pre>
<p>Now visit these locations with your favorite browser or user agent to see Catalyst in action:</p>
<p>(NOTE: Although we create a controller here, we don't actually use it. Both of these URLs should take you to the welcome page.)</p>
<dl> 
<dt>http://localhost:3000/</dt> 
 
<dt>http://localhost:3000/library/login/</dt> 

</dl> <h3>How It Works</h3>
<p>Let's see how Catalyst works, by taking a closer look at the components and other parts of a Catalyst application.</p>
<p><i>Components</i></p>
<p>Catalyst has an uncommonly flexible component system. You can define as many &quot;Models&quot;, &quot;Views&quot;, and &quot;Controllers&quot; as you like. As discussed previously, the general idea is that the View is responsible for the output of data to the user (typically via a web browser, but a View can also generate PDFs or e-mails, for example); the Model is responsible for providing data (typically from a relational database); and the Controller is responsible for interacting with the user and deciding how user input determines what actions the application takes.</p>
<p>In the world of MVC, there are frequent discussions and disagreements about the nature of each element - whether certain types of logic belong in the Model or the Controller, etc. Catalyst's flexibility means that this decision is entirely up to you, the programmer; Catalyst doesn't enforce anything. See Catalyst::Manual::About for a general discussion of these issues.</p>
<p>Model, View and Controller components must inherit from Catalyst::Model, Catalyst::View and Catalyst::Controller, respectively. These, in turn, inherit from Catalyst::Component which provides a simple class structure and some common class methods like &quot;config&quot; and &quot;new&quot; (constructor).</p>

<pre>    package MyApp::Controller::Catalog;
    use Moose;
    use namespace::autoclean;
    BEGIN { extends 'Catalyst::Controller' }
    __PACKAGE__-&gt;config( foo =&gt; 'bar' );
    1;
</pre>
<p>You don't have to &quot;use&quot; or otherwise register Models, Views, and Controllers. Catalyst automatically discovers and instantiates them when you call &quot;setup&quot; in the main application. All you need to do is put them in directories named for each Component type. You can use a short alias for each one.</p>
<ul> <li><b>MyApp/Model/</b></li> <li><b>MyApp/View/</b></li> <li><b>MyApp/Controller/</b></li>
</ul>
<p>Views</p>
<p>To show how to define views, we'll use an already-existing base class for the Template Toolkit, Catalyst::View::TT. All we need to do is inherit from this class:</p>

<pre>    package MyApp::View::TT;
    use strict;
    use base 'Catalyst::View::TT';
    1;
</pre>
<p>(You can also generate this automatically by using the helper script:</p>

<pre>    script/myapp_create.pl view TT TT
</pre>
<p>where the first &quot;TT&quot; tells the script that the name of the view should be &quot;TT&quot;, and the second that it should be a Template Toolkit view.)</p>
<p>This gives us a <b>process()</b> method and we can now just do &quot;$c-&gt;forward('MyApp::View::TT')&quot; to render our templates. The base class makes <b>process()</b> implicit, so we don't have to say &quot;$c-&gt;forward(qw/MyApp::View::TT process/)&quot;.</p>

<pre>    sub hello : Global {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{template} = 'hello.tt';
    }
    sub end : Private {
        my ( $self, $c ) = @_;
        $c-&gt;forward( $c-&gt;view('TT') );
    }
</pre>
<p>You normally render templates at the end of a request, so it's a perfect use for the global &quot;end&quot; action.</p>
<p>In practice, however, you would use a default &quot;end&quot; action as supplied by Catalyst::Action::RenderView.</p>
<p>Also, be sure to put the template under the directory specified in &quot;$c-&gt;config-&gt;{root}&quot;, or you'll end up looking at the debug screen.</p>
<p>Models</p>
<p>Models are providers of data. This data could come from anywhere - a search engine index, a spreadsheet, the file system - but typically a Model represents a database table. The data source does not intrinsically have much to do with web applications or Catalyst - it could just as easily be used to write an offline report generator or a command-line tool.</p>
<p>To show how to define models, again we'll use an already-existing base class, this time for DBIx::Class: Catalyst::Model::DBIC::Schema. We'll also need DBIx::Class::Schema::Loader.</p>
<p>But first, we need a database.</p>

<pre>    -- myapp.sql
    CREATE TABLE foo (
        id INTEGER PRIMARY KEY,
        data TEXT
    );
    CREATE TABLE bar (
        id INTEGER PRIMARY KEY,
        foo INTEGER REFERENCES foo,
        data TEXT
    );
    INSERT INTO foo (data) VALUES ('TEST!');
    % sqlite3 /tmp/myapp.db &lt; myapp.sql
</pre>
<p>Now we can create a DBIC::Schema model for this database.</p>

<pre>    script/myapp_create.pl model MyModel DBIC::Schema MySchema create=static 'dbi:SQLite:/tmp/myapp.db'
</pre>
<p>DBIx::Class::Schema::Loader can automatically load table layouts and relationships, and convert them into a static schema definition &quot;MySchema&quot;, which you can edit later.</p>
<p>Use the stash to pass data to your templates.</p>
<p>We add the following to MyApp/Controller/Root.pm</p>

<pre>    sub view : Global {
        my ( $self, $c, $id ) = @_;
        $c-&gt;stash-&gt;{item} = $c-&gt;model('MyModel::Foo')-&gt;find($id);
    }
    1;
    sub end : Private {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{template} ||= 'index.tt';
        $c-&gt;forward( $c-&gt;view('TT') );
    }
</pre>
<p>We then create a new template file &quot;root/index.tt&quot; containing:</p>

<pre>    The Id's data is [% item.data %]
</pre>
<p>Models do not have to be part of your Catalyst application; you can always call an outside module that serves as your Model:</p>

<pre>    # in a Controller
    sub list : Local {
      my ( $self, $c ) = @_;
      $c-&gt;stash-&gt;{template} = 'list.tt';
      use Some::Outside::Database::Module;
      my @records = Some::Outside::Database::Module-&gt;search({
        artist =&gt; 'Led Zeppelin',
        });
      $c-&gt;stash-&gt;{records} = \@records;
    }
</pre>
<p>But by using a Model that is part of your Catalyst application, you gain several things: you don't have to &quot;use&quot; each component, Catalyst will find and load it automatically at compile-time; you can &quot;forward&quot; to the module, which can only be done to Catalyst components. Only Catalyst components can be fetched with &quot;$c-&gt;model('SomeModel')&quot;.</p>
<p>Happily, since many people have existing Model classes that they would like to use with Catalyst (or, conversely, they want to write Catalyst models that can be used outside of Catalyst, e.g. in a cron job), it's trivial to write a simple component in Catalyst that slurps in an outside Model:</p>

<pre>    package MyApp::Model::DB;
    use base qw/Catalyst::Model::DBIC::Schema/;
    __PACKAGE__-&gt;config(
        schema_class =&gt; 'Some::DBIC::Schema',
        connect_info =&gt; ['dbi:SQLite:foo.db', '', '', {AutoCommit=&gt;1}]
    );
    1;
</pre>
<p>and that's it! Now &quot;Some::DBIC::Schema&quot; is part of your Cat app as &quot;MyApp::Model::DB&quot;.</p>
<p>Within Catalyst, the common approach to writing a model for your application is wrapping a generic model (e.g. DBIx::Class::Schema, a bunch of XMLs, or anything really) with an object that contains configuration data, convenience methods, and so forth. Thus you will in effect have two models - a wrapper model that knows something about Catalyst and your web application, and a generic model that is totally independent of these needs.</p>
<p>Technically, within Catalyst a model is a <b>component</b> - an instance of the model's class belonging to the application. It is important to stress that the lifetime of these objects is per application, not per request.</p>
<p>While the model base class (Catalyst::Model) provides things like &quot;config&quot; to better integrate the model into the application, sometimes this is not enough, and the model requires access to $c itself.</p>
<p>Situations where this need might arise include:</p>
<ul> <li>Interacting with another model</li> <li>Using per-request data to control behavior</li> <li>Using plugins from a Model (for example Catalyst::Plugin::Cache).</li>
</ul>
<p>From a style perspective it's usually considered bad form to make your model &quot;too smart&quot; about things - it should worry about business logic and leave the integration details to the controllers. If, however, you find that it does not make sense at all to use an auxiliary controller around the model, and the model's need to access $c cannot be sidestepped, there exists a power tool called &quot;ACCEPT_CONTEXT&quot;.</p>
<p>Controllers</p>
<p>Multiple controllers are a good way to separate logical domains of your application.</p>

<pre>    package MyApp::Controller::Login;
    use base qw/Catalyst::Controller/;
    sub sign_in : Path(&quot;sign-in&quot;) { }
    sub new_password : Path(&quot;new-password&quot;) { }
    sub sign_out : Path(&quot;sign-out&quot;) { }
    package MyApp::Controller::Catalog;
    use base qw/Catalyst::Controller/;
    sub view : Local { }
    sub list : Local { }
    package MyApp::Controller::Cart;
    use base qw/Catalyst::Controller/;
    sub add : Local { }
    sub update : Local { }
    sub order : Local { }
</pre>
<p>Note that you can also supply attributes via the Controller's config so long as you have at least one attribute on a subref to be exported (:Action is commonly used for this) - for example the following is equivalent to the same controller above:</p>

<pre>    package MyApp::Controller::Login;
    use base qw/Catalyst::Controller/;
    __PACKAGE__-&gt;config(
      actions =&gt; {
        'sign_in' =&gt; { Path =&gt; 'sign-in' },
        'new_password' =&gt; { Path =&gt; 'new-password' },
        'sign_out' =&gt; { Path =&gt; 'sign-out' },
      },
    );
    sub sign_in : Action { }
    sub new_password : Action { }
    sub sign_out : Action { }
</pre>
<p><i>ACCEPT_CONTEXT</i></p>
<p>Whenever you call &quot;$c-&gt;component(&quot;Foo&quot;)&quot; you get back an object - the instance of the model. If the component supports the &quot;ACCEPT_CONTEXT&quot; method instead of returning the model itself, the return value of &quot;$model-&gt;ACCEPT_CONTEXT( $c )&quot; will be used.</p>
<p>This means that whenever your model/view/controller needs to talk to $c it gets a chance to do this when it's needed.</p>
<p>A typical &quot;ACCEPT_CONTEXT&quot; method will either clone the model and return one with the context object set, or it will return a thin wrapper that contains $c and delegates to the per-application model object.</p>
<p>Generally it's a bad idea to expose the context object ($c) in your model or view code. Instead you use the &quot;ACCEPT_CONTEXT&quot; subroutine to grab the bits of the context object that you need, and provide accessors to them in the model. This ensures that $c is only in scope where it is needed which reduces maintenance and debugging headaches. So, if for example you needed two Catalyst::Model::DBIC::Schema models in the same Catalyst model code, you might do something like this:</p>

<pre> __PACKAGE__-&gt;mk_accessors(qw(model1_schema model2_schema));
 sub ACCEPT_CONTEXT {
     my ( $self, $c, @extra_arguments ) = @_;
     $self = bless({ %$self,
             model1_schema  =&gt; $c-&gt;model('Model1')-&gt;schema,
             model2_schema =&gt; $c-&gt;model('Model2')-&gt;schema
         }, ref($self));
     return $self;
 }
</pre>
<p>This effectively treats $self as a <b>prototype object</b> that gets a new parameter. @extra_arguments comes from any trailing arguments to &quot;$c-&gt;component( $bah, @extra_arguments )&quot; (or &quot;$c-&gt;model(...)&quot;, &quot;$c-&gt;view(...)&quot; etc).</p>
<p>In a subroutine in the model code, we can then do this:</p>

<pre> sub whatever {
     my ($self) = @_;
     my $schema1 = $self-&gt;model1_schema;
     my $schema2 = $self-&gt;model2_schema;
     ...
 }
</pre>
<p>Note that we still want the Catalyst models to be a thin wrapper around classes that will work independently of the Catalyst application to promote reusability of code. Here we might just want to grab the &quot;$c-&gt;model('DB')-&gt;schema&quot; so as to get the connection information from the Catalyst application's configuration for example.</p>
<p>The life time of this value is <b>per usage</b>, and not per request. To make this per request you can use the following technique:</p>
<p>Add a field to $c, like &quot;my_model_instance&quot;. Then write your &quot;ACCEPT_CONTEXT&quot; method to look like this:</p>

<pre>    sub ACCEPT_CONTEXT {
      my ( $self, $c ) = @_;
      if ( my $per_request = $c-&gt;my_model_instance ) {
        return $per_request;
      } else {
        my $new_instance = bless { %$self, c =&gt; $c }, ref($self);
        Scalar::Util::weaken($new_instance-&gt;{c}); # or we have a circular reference
        $c-&gt;my_model_instance( $new_instance );
        return $new_instance;
      }
    }
</pre>
<p>For a similar technique to grab a new component instance on each request, see Catalyst::Component::InstancePerContext.</p>
<p><i>Application Class</i></p>
<p>In addition to the Model, View, and Controller components, there's a single class that represents your application itself. This is where you configure your application, load plugins, and extend Catalyst.</p>

<pre>    package MyApp;
    use strict;
    use parent qw/Catalyst/;
    use Catalyst qw/-Debug ConfigLoader Static::Simple/;
    MyApp-&gt;config(
        name =&gt; 'My Application',
        # You can put anything else you want in here:
        my_configuration_variable =&gt; 'something',
    );
    1;
</pre>
<p>In older versions of Catalyst, the application class was where you put global actions. However, as of version 5.66, the recommended practice is to place such actions in a special Root controller (see &quot;Actions&quot;, below), to avoid namespace collisions.</p>
<dl> 
<dt>•</dt> 
<dd><b>name</b> <p>The name of your application.</p> </dd>
</dl>
<p>Optionally, you can specify a <b>root</b> parameter for templates and static data. If omitted, Catalyst will try to auto-detect the directory's location. You can define as many parameters as you want for plugins or whatever you need. You can access them anywhere in your application via &quot;$context-&gt;config-&gt;{$param_name}&quot;.</p>
<p><i>Context</i></p>
<p>Catalyst automatically blesses a Context object into your application class and makes it available everywhere in your application. Use the Context to directly interact with Catalyst and glue your &quot;Components&quot; together. For example, if you need to use the Context from within a Template Toolkit template, it's already there:</p>

<pre>    &lt;h1&gt;Welcome to [% c.config.name %]!&lt;/h1&gt;
</pre>
<p>As illustrated in our URL-to-Action dispatching example, the Context is always the second method parameter, behind the Component object reference or class name itself. Previously we called it $context for clarity, but most Catalyst developers just call it $c:</p>

<pre>    sub hello : Global {
        my ( $self, $c ) = @_;
        $c-&gt;res-&gt;body('Hello World!');
    }
</pre>
<p>The Context contains several important objects:</p>
<ul> <li>Catalyst::Request  <pre>    $c-&gt;request
    $c-&gt;req # alias
    </pre> <p>The request object contains all kinds of request-specific information, like query parameters, cookies, uploads, headers, and more.</p>  <pre>    $c-&gt;req-&gt;params-&gt;{foo};
    $c-&gt;req-&gt;cookies-&gt;{sessionid};
    $c-&gt;req-&gt;headers-&gt;content_type;
    $c-&gt;req-&gt;base;
    $c-&gt;req-&gt;uri_with( { page = $pager-&gt;next_page } );
    </pre> </li> <li>Catalyst::Response  <pre>    $c-&gt;response
    $c-&gt;res # alias
    </pre> <p>The response is like the request, but contains just response-specific information.</p>  <pre>    $c-&gt;res-&gt;body('Hello World');
    $c-&gt;res-&gt;status(404);
    $c-&gt;res-&gt;redirect('http://oook.de');
    </pre> </li> <li>config  <pre>    $c-&gt;config
    $c-&gt;config-&gt;{root};
    $c-&gt;config-&gt;{name};
    </pre> </li> <li>Catalyst::Log  <pre>    $c-&gt;log
    $c-&gt;log-&gt;debug('Something happened');
    $c-&gt;log-&gt;info('Something you should know');
    </pre> </li> <li><b>Stash</b>  <pre>    $c-&gt;stash
    $c-&gt;stash-&gt;{foo} = 'bar';
    $c-&gt;stash-&gt;{baz} = {baz =&gt; 'qox'};
    $c-&gt;stash-&gt;{fred} = [qw/wilma pebbles/];
    </pre> <p>and so on.</p> </li>
</ul>
<p>The last of these, the stash, is a universal hash for sharing data among application components. For an example, we return to our 'hello' action:</p>

<pre>    sub hello : Global {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{message} = 'Hello World!';
        $c-&gt;forward('show_message');
    }
    sub show_message : Private {
        my ( $self, $c ) = @_;
        $c-&gt;res-&gt;body( $c-&gt;stash-&gt;{message} );
    }
</pre>
<p>Note that the stash should be used only for passing data in an individual request cycle; it gets cleared at a new request. If you need to maintain persistent data, use a session. See Catalyst::Plugin::Session for a comprehensive set of Catalyst-friendly session-handling tools.</p>
<p><i>Actions</i></p>
<p>You've already seen some examples of actions in this document: subroutines with &quot;:Path&quot; and &quot;:Local&quot; attributes attached. Here, we explain what actions are and how these attributes affect what's happening.</p>
<p>When Catalyst processes a webpage request, it looks for actions to take that will deal with the incoming request and produce a response such as a webpage. You create these actions for your application by writing subroutines within your controller and marking them with special attributes. The attributes, the namespace, and the function name determine when Catalyst will call the subroutine.</p>
<p>These action subroutines call certain functions to say what response the webserver will give to the web request. They can also tell Catalyst to run other actions on the request (one example of this is called forwarding the request; this is discussed later).</p>
<p>Action subroutines must have a special attribute on to show that they are actions - as well as marking when to call them, this shows that they take a specific set of arguments and behave in a specific way. At startup, Catalyst looks for all the actions in controllers, registers them and creates Catalyst::Action objects describing them. When requests come in, Catalyst chooses which actions should be called to handle the request.</p>
<p>(Occasionally, you might use the action objects directly, but in general, when we talk about actions, we're talking about the subroutines in your application that do things to process a request.)</p>
<p>You can choose one of several attributes for action subroutines; these specify which requests are processed by that subroutine. Catalyst will look at the URL it is processing, and the actions that it has found, and automatically call the actions it finds that match the circumstances of the request.</p>
<p>The URL (for example &quot;http://localhost:3000/foo/bar&quot;) consists of two parts, the base, describing how to connect to the server (&quot;http://localhost:3000/&quot; in this example) and the path, which the server uses to decide what to return (&quot;foo/bar&quot;). Please note that the trailing slash after the hostname[:port] always belongs to base and not to the path. Catalyst uses only the path part when trying to find actions to process.</p>
<p>Depending on the type of action used, the URLs may match a combination of the controller namespace, the arguments passed to the action attribute, and the name of the subroutine.</p>
<ul> <li><b>Controller namespaces</b> <p>The namespace is a modified form of the component's class (package) name. This modified class name excludes the parts that have a pre-defined meaning in Catalyst (&quot;MyApp::Controller&quot; in the above example), replaces &quot;::&quot; with &quot;/&quot;, and converts the name to lower case. See &quot;Components&quot; for a full explanation of the pre-defined meaning of Catalyst component class names.</p> </li> <li><b>Overriding the namespace</b> <p>Note that &quot;__PACKAGE__-&gt;config-&gt;(namespace =&gt; ... )&quot; can be used to override the current namespace when matching. So:</p>  <pre>    package MyApp::Controller::Example;
    </pre> <p>would normally use 'example' as its namespace for matching, but if this is specially overridden with</p>  <pre>    __PACKAGE__-&gt;config( namespace =&gt; 'thing' );
    </pre> <p>it matches using the namespace 'thing' instead.</p> </li> <li><b>Application-Wide Actions</b> <p>MyApp::Controller::Root, as created by the catalyst.pl script, will typically contain actions which are called for the top level of the application (e.g. &quot;http://localhost:3000/&quot;):</p>  <pre>    package MyApp::Controller::Root;
    use base 'Catalyst::Controller';
    # Sets the actions in this controller to be registered with no prefix
    # so they function identically to actions created in MyApp.pm
    __PACKAGE__-&gt;config( namespace =&gt; '');
    sub default : Path  {
        my ( $self, $context ) = @_;
        $context-&gt;response-&gt;status(404);
        $context-&gt;response-&gt;body('404 not found');
    }
    1;
    </pre> <p>The code</p>  <pre>    __PACKAGE__-&gt;config( namespace =&gt; '' );
    </pre> <p>makes the controller act as if its namespace is empty. As you'll see below, an empty namespace makes many of the URL-matching attributes, such as :Path and :Local match at the start of the URL path (i.e. the application root).</p> </li>
</ul>
<p>Action types</p>
<p>Catalyst supports several types of actions. These mainly correspond to ways of matching a URL to an action subroutine. Internally, these matching types are implemented by Catalyst::DispatchType-derived classes; the documentation there can be helpful in seeing how they work.</p>
<p>They will all attempt to match the start of the path. The remainder of the path is passed as arguments.</p>
<ul> <li>Namespace-prefixed (&quot;:Local&quot;)  <pre>    package MyApp::Controller::My::Controller;
    sub foo : Local { }
    </pre> <p>Matches any URL beginning with&gt; &quot;http://localhost:3000/my/controller/foo&quot;. The namespace and subroutine name together determine the path.</p> </li> <li>Root-level (&quot;:Global&quot;)  <pre>    package MyApp::Controller::Foo;
    sub bar : Global {
        my ($self, $c) = @_;
        $c-&gt;res-&gt;body(
          $c-&gt;res-&gt;body('sub bar in Controller::Foo triggered on a request for '
                         . $c-&gt;req-&gt;uri));
    }
    </pre> <p>1;</p> <p>Matches &quot;http://localhost:3000/bar&quot; - that is, the action is mapped directly to the method name, ignoring the controller namespace.</p> <p>&quot;:Global&quot; always matches from the application root: it is simply shorthand for :Path('/methodname'). &quot;:Local&quot; is shorthand for :Path('methodname'), which takes the controller namespace as described above.</p> <p>Usage of the &quot;Global&quot; handler is rare in all but very old Catalyst applications (e.g. before Catalyst 5.7). The use cases where &quot;Global&quot; used to make sense are now largely replaced by the &quot;Chained&quot; dispatch type, or by empty &quot;Path&quot; declarations on an controller action. &quot;Global&quot; is still included in Catalyst for backwards compatibility, although legitimate use-cases for it may still exist.</p> </li> <li>Changing handler behaviour: eating arguments (&quot;:Args&quot;) <p>&quot;:Args&quot; is not an action type per se, but an action modifier - it adds a match restriction to any action it's provided to, additionally requiring as many path parts as are specified for the action to be matched. For example, in MyApp::Controller::Foo,</p>  <pre>  sub bar :Local
    </pre> <p>would match any URL starting /foo/bar. To restrict this you can do</p>  <pre>  sub bar :Local :Args(1)
    </pre> <p>to only match URLs starting /foo/bar/* - with one additional path element required after 'bar'.</p> <p>NOTE that adding :Args(0) and omitting &quot;:Args&quot; are <b>not</b> the same thing.</p> <p>:Args(0) means that no arguments are taken. Thus, the URL and path must match precisely.</p> <p>No &quot;:Args&quot; at all means that <b>any number</b> of arguments are taken. Thus, any URL that <b>starts with</b> the controller's path will match. Obviously, this means you cannot chain from an action that does not specify args, as the next action in the chain will be swallowed as an arg to the first!</p> </li> <li>Literal match (&quot;:Path&quot;) <p>&quot;Path&quot; actions match things starting with a precise specified path, and nothing else.</p> <p>&quot;Path&quot; actions without a leading forward slash match a specified path relative to their current namespace. This example matches URLs starting with &quot;http://localhost:3000/my/controller/foo/bar&quot;:</p>  <pre>    package MyApp::Controller::My::Controller;
    sub bar : Path('foo/bar') { }
    </pre> <p>&quot;Path&quot; actions <b>with</b> a leading slash ignore their namespace, and match from the start of the URL path. Example:</p>  <pre>    package MyApp::Controller::My::Controller;
    sub bar : Path('/foo/bar') { }
    </pre> <p>This matches URLs beginning with &quot;http://localhost:3000/foo/bar&quot;.</p> <p>Empty &quot;Path&quot; definitions match on the namespace only, exactly like &quot;:Global&quot;.</p>  <pre>    package MyApp::Controller::My::Controller;
    sub bar : Path { }
    </pre> <p>The above code matches &quot;http://localhost:3000/my/controller&quot;.</p> <p>Actions with the &quot;:Local&quot; attribute are similarly equivalent to :Path('action_name'):</p>  <pre>    sub foo : Local { }
    </pre> <p>is equivalent to</p>  <pre>    sub foo : Path('foo') { }
    </pre> </li> <li>Pattern match (&quot;:Regex&quot; and &quot;:LocalRegex&quot;) <p><b>Status: deprecated.</b> Use Chained methods or other techniques. If you really depend on this, install the standalone Catalyst::DispatchType::Regex distribution.</p>  <pre>    package MyApp::Controller::My::Controller;
    sub bar : Regex('^item(\d+)/order(\d+)$') { }
    </pre> <p>This matches any URL that matches the pattern in the action key, e.g. &quot;http://localhost:3000/item23/order42&quot;. The '' around the regexp is optional, but perltidy likes it. :)</p> <p>&quot;:Regex&quot; matches act globally, i.e. without reference to the namespace from which they are called. So the above will <b>not</b> match &quot;http://localhost:3000/my/controller/item23/order42&quot; - use a &quot;:LocalRegex&quot; action instead.</p>  <pre>    package MyApp::Controller::My::Controller;
    sub bar : LocalRegex('^widget(\d+)$') { }
    </pre> <p>&quot;:LocalRegex&quot; actions act locally, i.e. the namespace is matched first. The above example would match urls like &quot;http://localhost:3000/my/controller/widget23&quot;.</p> <p>If you omit the &quot;&quot;^&quot;&quot; from either sort of regex, then it will match any depth from the base path:</p>  <pre>    package MyApp::Controller::Catalog;
    sub bar : LocalRegex('widget(\d+)$') { }
    </pre> <p>This differs from the previous example in that it will match &quot;http://localhost:3000/my/controller/foo/widget23&quot; - and a number of other paths.</p> <p>For both &quot;:LocalRegex&quot; and &quot;:Regex&quot; actions, if you use capturing parentheses to extract values within the matching URL, those values are available in the &quot;$c-&gt;req-&gt;captures&quot; array. In the above example, &quot;widget23&quot; would capture &quot;23&quot; in the above example, and &quot;$c-&gt;req-&gt;captures-&gt;[0]&quot; would be &quot;23&quot;. If you want to pass arguments at the end of your URL, you must use regex action keys. See &quot;URL Path Handling&quot; below.</p> </li> <li>Chained handlers (&quot;:Chained&quot;) <p>Catalyst also provides a method to build and dispatch chains of actions, like</p>  <pre>    sub catalog : Chained : CaptureArgs(1) {
        my ( $self, $c, $arg ) = @_;
        ...
    }
    sub item : Chained('catalog') : Args(1) {
        my ( $self, $c, $arg ) = @_;
        ...
    }
    </pre> <p>to handle a &quot;/catalog/*/item/*&quot; path. Matching actions are called one after another - catalog() gets called and handed one path element, then item() gets called with another one. For further information about this dispatch type, please see Catalyst::DispatchType::Chained.</p> </li> <li><b>Private</b>  <pre>    sub foo : Private { }
    </pre> <p>This will never match a URL - it provides a private action which can be called programmatically from within Catalyst, but is never called automatically due to the URL being requested.</p> <p>Catalyst's &quot;:Private&quot; attribute is exclusive and doesn't work with other attributes (so will not work combined with &quot;:Path&quot; or &quot;:Chained&quot; attributes, for instance).</p> <p>Private actions can only be executed explicitly from inside a Catalyst application. You might do this in your controllers by calling catalyst methods such as &quot;forward&quot; or &quot;detach&quot; to fire them:</p>  <pre>    $c-&gt;forward('foo');
    # or
    $c-&gt;detach('foo');
    </pre> <p>See &quot;Flow Control&quot; for a full explanation of how you can pass requests on to other actions. Note that, as discussed there, when forwarding from another component, you must use the absolute path to the method, so that a private &quot;bar&quot; method in your &quot;MyApp::Controller::Catalog::Order::Process&quot; controller must, if called from elsewhere, be reached with &quot;$c-&gt;forward('/catalog/order/process/bar')&quot;.</p> </li>
</ul>
<p><b>Note:</b> After seeing these examples, you probably wonder what the point is of defining subroutine names for regex and path actions. However, every public action is also a private one with a path corresponding to its namespace and subroutine name, so you have one unified way of addressing components in your &quot;forward&quot;s.</p>
<p>Built-in special actions</p>
<p>If present, the special actions &quot; index &quot;, &quot; auto &quot;, &quot;begin&quot;, &quot;end&quot; and &quot; default &quot; are called at certain points in the request cycle.</p>
<p>In response to specific application states, Catalyst will automatically call these built-in actions in your application class:</p>
<ul> <li><b>default : Path</b> <p>This is called when no other action matches. It could be used, for example, for displaying a generic frontpage for the main app, or an error page for individual controllers. <b>Note</b>: in older Catalyst applications you will see &quot;default : Private&quot; which is roughly speaking equivalent.</p> </li> <li><b>index : Path : Args (0) </b> <p>&quot;index&quot; is much like &quot;default&quot; except that it takes no arguments and it is weighted slightly higher in the matching process. It is useful as a static entry point to a controller, e.g. to have a static welcome page. Note that it's also weighted higher than Path. Actually the sub name &quot;index&quot; can be called anything you want. The sub attributes are what determines the behaviour of the action. <b>Note</b>: in older Catalyst applications, you will see &quot;index : Private&quot; used, which is roughly speaking equivalent.</p> </li> <li><b>begin : Private</b> <p>Called at the beginning of a request, once the controller that will run has been identified, but before any URL-matching actions are called. Catalyst will call the &quot;begin&quot; function in the controller which contains the action matching the URL.</p> </li> <li><b>end : Private</b> <p>Called at the end of a request, after all URL-matching actions are called. Catalyst will call the &quot;end&quot; function in the controller which contains the action matching the URL.</p> </li> <li><b>auto : Private</b> <p>In addition to the normal built-in actions, you have a special action for making chains, &quot;auto&quot;. &quot;auto&quot; actions will be run after any &quot;begin&quot;, but before your URL-matching action is processed. Unlike the other built-ins, multiple &quot;auto&quot; actions can be called; they will be called in turn, starting with the application class and going through to the most specific class.</p> </li>
</ul>
<p>Built-in actions in controllers/autochaining</p>

<pre>    package MyApp::Controller::Foo;
    sub begin : Private { }
    sub default : Path  { }
    sub end : Path  { }
</pre>
<p>You can define built-in actions within your controllers as well as on your application class. In other words, for each of the three built-in actions above, only one will be run in any request cycle. Thus, if &quot;MyApp::Controller::Catalog::begin&quot; exists, it will be run in place of &quot;MyApp::begin&quot; if you're in the &quot;catalog&quot; namespace, and &quot;MyApp::Controller::Catalog::Order::begin&quot; would override this in turn.</p>

<pre>    sub auto : Private { }
</pre>
<p>&quot;auto&quot;, however, doesn't override like this: providing they exist, &quot;MyApp::Controller::Root::auto&quot;, &quot;MyApp::Controller::Catalog::auto&quot; and &quot;MyApp::Catalog::Order::auto&quot; would be called in turn.</p>
<p>Here are some examples of the order in which the various built-ins would be called:</p>
<dl> 
<dt>for a request for &quot;/foo/foo&quot;</dt> 
<dd> <pre>  MyApp::Controller::Foo::auto
  MyApp::Controller::Foo::default # in the absence of MyApp::Controller::Foo::Foo
  MyApp::Controller::Foo::end
    </pre> </dd> 
<dt>for a request for &quot;/foo/bar/foo&quot;</dt> 
<dd> <pre>  MyApp::Controller::Foo::Bar::begin
  MyApp::Controller::Foo::auto
  MyApp::Controller::Foo::Bar::auto
  MyApp::Controller::Foo::Bar::default # for MyApp::Controller::Foo::Bar::foo
  MyApp::Controller::Foo::Bar::end
    </pre> </dd>
</dl>
<p>The &quot;auto&quot; action is also distinguished by the fact that you can break out of the processing chain by returning 0. If an &quot;auto&quot; action returns 0, any remaining actions will be skipped, except for &quot;end&quot;. So, for the request above, if the first auto returns false, the chain would look like this:</p>
<dl> 
<dt>for a request for &quot;/foo/bar/foo&quot; where first &quot;auto&quot; returns false</dt> 
<dd> <pre>  MyApp::Controller::Foo::Bar::begin
  MyApp::Controller::Foo::auto # returns false, skips some calls:
  # MyApp::Controller::Foo::Bar::auto - never called
  # MyApp::Controller::Foo::Bar::foo - never called
  MyApp::Controller::Foo::Bar::end
    </pre> <p>You can also &quot;die&quot; in the auto action; in that case, the request will go straight to the finalize stage, without processing further actions. So in the above example, &quot;MyApp::Controller::Foo::Bar::end&quot; is skipped as well.</p> </dd>
</dl>
<p>An example of why one might use &quot;auto&quot; is an authentication action: you could set up a &quot;auto&quot; action to handle authentication in your application class (which will always be called first), and if authentication fails, returning 0 would skip any remaining methods for that URL.</p>
<p><b>Note:</b> Looking at it another way, &quot;auto&quot; actions have to return a true value to continue processing!</p>
<p>URL Path Handling</p>
<p>You can pass arguments as part of the URL path, separated with forward slashes (/). If the action is a Regex or LocalRegex, the '$' anchor must be used. For example, suppose you want to handle &quot;/foo/$bar/$baz&quot;, where $bar and $baz may vary:</p>

<pre>    sub foo : Regex('^foo$') { my ($self, $context, $bar, $baz) = @_; }
</pre>
<p>But what if you also defined actions for &quot;/foo/boo&quot; and &quot;/foo/boo/hoo&quot;?</p>

<pre>    sub boo : Path('foo/boo') { .. }
    sub hoo : Path('foo/boo/hoo') { .. }
</pre>
<p>Catalyst matches actions in most specific to least specific order - that is, whatever matches the most pieces of the path wins:</p>

<pre>    /foo/boo/hoo
    /foo/boo
    /foo # might be /foo/bar/baz but won't be /foo/boo/hoo
</pre>
<p>So Catalyst would never mistakenly dispatch the first two URLs to the '^foo$' action.</p>
<p>If a Regex or LocalRegex action doesn't use the '$' anchor, the action will still match a URL containing arguments; however the arguments won't be available via @_, because the Regex will 'eat' them.</p>
<p>Beware! If you write two matchers, that match the same path, with the same specificity (that is, they match the same quantity of the path), there's no guarantee which will actually get called. Non-regex matchers get tried first, followed by regex ones, but if you have, for instance:</p>

<pre>   package MyApp::Controller::Root;
   sub match1 :Path('/a/b') { }
   package MyApp::Controller::A;
   sub b :Local { } # Matches /a/b
</pre>
<p>then Catalyst will call the one it finds first. In summary, Don't Do This.</p>
<p>Query Parameter Processing</p>
<p>Parameters passed in the URL query string are handled with methods in the Catalyst::Request class. The &quot;param&quot; method is functionally equivalent to the &quot;param&quot; method of CGI.pm and can be used in modules that require this.</p>

<pre>    # http://localhost:3000/catalog/view/?category=hardware&amp;page=3
    my $category = $c-&gt;req-&gt;param('category');
    my $current_page = $c-&gt;req-&gt;param('page') || 1;
    # multiple values for single parameter name
    my @values = $c-&gt;req-&gt;param('scrolling_list');
    # DFV requires a CGI.pm-like input hash
    my $results = Data::FormValidator-&gt;check($c-&gt;req-&gt;params, \%dfv_profile);
</pre>
<p><i>Flow Control</i></p>
<p>You control the application flow with the &quot;forward&quot; method, which accepts the key of an action to execute. This can be an action in the same or another Catalyst controller, or a Class name, optionally followed by a method name. After a &quot;forward&quot;, the control flow will return to the method from which the &quot;forward&quot; was issued.</p>
<p>A &quot;forward&quot; is similar to a method call. The main differences are that it wraps the call in an &quot;eval&quot; to allow exception handling; it automatically passes along the context object ($c or $context); and it allows profiling of each call (displayed in the log with debugging enabled).</p>

<pre>    sub hello : Global {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{message} = 'Hello World!';
        $c-&gt;forward('check_message'); # $c is automatically included
    }
    sub check_message : Private {
        my ( $self, $c ) = @_;
        return unless $c-&gt;stash-&gt;{message};
        $c-&gt;forward('show_message');
    }
    sub show_message : Private {
        my ( $self, $c ) = @_;
        $c-&gt;res-&gt;body( $c-&gt;stash-&gt;{message} );
    }
</pre>
<p>A &quot;forward&quot; does not create a new request, so your request object (&quot;$c-&gt;req&quot;) will remain unchanged. This is a key difference between using &quot;forward&quot; and issuing a redirect.</p>
<p>You can pass new arguments to a &quot;forward&quot; by adding them in an anonymous array. In this case &quot;$c-&gt;req-&gt;args&quot; will be changed for the duration of the &quot;forward&quot; only; upon return, the original value of &quot;$c-&gt;req-&gt;args&quot; will be reset.</p>

<pre>    sub hello : Global {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{message} = 'Hello World!';
        $c-&gt;forward('check_message',[qw/test1/]);
        # now $c-&gt;req-&gt;args is back to what it was before
    }
    sub check_message : Action {
        my ( $self, $c, $first_argument ) = @_;
        my $also_first_argument = $c-&gt;req-&gt;args-&gt;[0]; # now = 'test1'
        # do something...
    }
</pre>
<p>As you can see from these examples, you can just use the method name as long as you are referring to methods in the same controller. If you want to forward to a method in another controller, or the main application, you will have to refer to the method by absolute path.</p>

<pre>  $c-&gt;forward('/my/controller/action');
  $c-&gt;forward('/default'); # calls default in main application
</pre>
<p>You can also forward to classes and methods.</p>

<pre>    sub hello : Global {
        my ( $self, $c ) = @_;
        $c-&gt;forward(qw/MyApp::View:Hello say_hello/);
    }
    sub bye : Global {
        my ( $self, $c ) = @_;
        $c-&gt;forward('MyApp::Model::Hello'); # no method: will try 'process'
    }
    package MyApp::View::Hello;
    sub say_hello {
        my ( $self, $c ) = @_;
        $c-&gt;res-&gt;body('Hello World!');
    }
    sub process {
        my ( $self, $c ) = @_;
        $c-&gt;res-&gt;body('Goodbye World!');
    }
</pre>
<p>This mechanism is used by Catalyst::Action::RenderView to forward to the &quot;process&quot; method in a view class.</p>
<p>It should be noted that whilst forward is useful, it is not the only way of calling other code in Catalyst. Forward just gives you stats in the debug screen, wraps the code you're calling in an exception handler and localises &quot;$c-&gt;request-&gt;args&quot;.</p>
<p>If you don't want or need these features then it's perfectly acceptable (and faster) to do something like this:</p>

<pre>    sub hello : Global {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{message} = 'Hello World!';
        $self-&gt;check_message( $c, 'test1' );
    }
    sub check_message {
        my ( $self, $c, $first_argument ) = @_;
        # do something...
    }
</pre>
<p>Note that &quot;forward&quot; returns to the calling action and continues processing after the action finishes. If you want all further processing in the calling action to stop, use &quot;detach&quot; instead, which will execute the &quot;detach&quot;ed action and not return to the calling sub. In both cases, Catalyst will automatically try to call <b>process()</b> if you omit the method.</p>
<p><i>Testing</i></p>
<p>Catalyst has a built-in http server for testing or local deployment. (Later, you can easily use a more powerful server, for example Apache/mod_perl or FastCGI, in a production environment.)</p>
<p>Start your application on the command line...</p>

<pre>    script/myapp_server.pl
</pre>
<p>...then visit http://localhost:3000/ in a browser to view the output.</p>
<p>You can also do it all from the command line:</p>

<pre>    script/myapp_test.pl http://localhost/
</pre>
<p>Catalyst has a number of tools for actual regression testing of applications. The helper scripts will automatically generate basic tests that can be extended as you develop your project. To write your own comprehensive test scripts, Test::WWW::Mechanize::Catalyst is an invaluable tool.</p>
<p>For more testing ideas, see Catalyst::Manual::Tutorial::08_Testing.</p>
<p>Have fun!</p> <h2>SEE ALSO</h2>
<ul> <li>Catalyst::Manual::About</li> <li>Catalyst::Manual::Tutorial</li> <li>Catalyst</li>
</ul> <h2>SUPPORT</h2>
<p>IRC:</p>

<pre>    Join #catalyst on irc.perl.org.
    Join #catalyst-dev on irc.perl.org to help with development.
</pre>
<p>Mailing lists:</p>

<pre>    http://lists.scsys.co.uk/mailman/listinfo/catalyst
    http://lists.scsys.co.uk/mailman/listinfo/catalyst-dev
</pre>
<p>Wiki:</p>

<pre>    http://dev.catalystframework.org/wiki
</pre>
<p>FAQ:</p>

<pre>    http://dev.catalystframework.org/wiki/faq
</pre> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
