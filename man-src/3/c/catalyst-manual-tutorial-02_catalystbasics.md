---
title: "Catalyst::Manual::Tutorial::02_CatalystBasics(3)"
name: "catalyst-manual-tutorial-02_catalystbasics"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-tutorial-02_catalystbasics/"
description: "Catalyst::Manual::Tutorial::02_CatalystBasics – Catalyst Tutorial - Chapter 2: Catalyst Application Development Basics"
---

<p>Catalyst::Manual::Tutorial::02_CatalystBasics – Catalyst Tutorial - Chapter 2: Catalyst Application Development Basics</p> <h2>OVERVIEW</h2>
<p>This is <b>Chapter 2 of 10</b> for the Catalyst tutorial.</p>
<p>Tutorial Overview</p>
<dl> 
<dt>1.</dt> 
<dd>Introduction</dd> 
<dt>2.</dt> 
<dd><b>02_Catalyst Basics</b></dd> 
<dt>3.</dt> 
<dd>More Catalyst Basics</dd> 
<dt>4.</dt> 
<dd>Basic CRUD</dd> 
<dt>5.</dt> 
<dd>Authentication</dd> 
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
<p>In this chapter of the tutorial, we will create a very basic Catalyst web application, demonstrating a number of powerful capabilities, such as:</p>
<ul> <li>Helper Scripts <p>Catalyst helper scripts that can be used to rapidly bootstrap the skeletal structure of an application.</p> </li> <li>MVC <p>Model/View/Controller (MVC) provides an architecture that facilitates a clean &quot;separation of control&quot; between the different portions of your application. Given that many other documents cover this subject in detail, MVC will not be discussed in depth here (for an excellent introduction to MVC and general Catalyst concepts, please see Catalyst::Manual::About). In short:</p> </li>
</ul> <ul> <li>Model <p>The model usually represents a data store. In most applications, the model equates to the objects that are created from and saved to your SQL database.</p> </li> <li>View <p>The view takes model objects and renders them into something for the end user to look at. Normally this involves a template-generation tool that creates HTML for the user's web browser, but it could easily be code that generates other forms such as PDF documents, e-mails, spreadsheets, or even &quot;behind the scenes&quot; formats such as XML and JSON.</p> </li> <li>Controller <p>As suggested by its name, the controller takes user requests and routes them to the necessary model and view.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>ORM <p>The use of Object-Relational Mapping (ORM) technology for database access. Specifically, ORM provides an automated and standardized means to persist and restore objects to/from a relational database and will automatically create our Catalyst model for use with a database.</p> </dd>
</dl>
<p>You can checkout the source code for this example from the catalyst subversion repository as per the instructions in Catalyst::Manual::Tutorial::01_Intro.</p> <h2>CREATE A CATALYST PROJECT</h2>
<p>Catalyst provides a number of helper scripts that can be used to quickly flesh out the basic structure of your application. All Catalyst projects begin with the <i>catalyst.pl</i> helper (see Catalyst::Helper for more information on helpers). Also note that as of Catalyst 5.7000, you will not have the helper scripts unless you install both Catalyst::Runtime and Catalyst::Devel.</p>
<p>In this first chapter of the tutorial, use the Catalyst <i>catalyst.pl</i> script to initialize the framework for an application called &quot;Hello&quot;:</p>

<pre>    $ catalyst.pl Hello
    created &quot;Hello&quot;
    created &quot;Hello/script&quot;
    created &quot;Hello/lib&quot;
    created &quot;Hello/root&quot;
    ...
    created &quot;Hello/script/hello_create.pl&quot;
    Change to application directory and Run &quot;perl Makefile.PL&quot; to make sure your install is complete
    $ cd Hello
</pre>
<p>Note: If you are using Strawberry Perl on Win32, drop the &quot;.pl&quot; from the end of the &quot;catalyst.pl&quot; command and simply use &quot;catalyst Hello&quot;.</p>
<p>The <i>catalyst.pl</i> helper script will display the names of the directories and files it creates:</p>

<pre>    Changes               # Record of application changes
    lib                   # Lib directory for your app's Perl modules
        Hello             # Application main code directory
            Controller    # Directory for Controller modules
            Model         # Directory for Models
            View          # Directory for Views
        Hello.pm          # Base application module
    Makefile.PL           # Makefile to build application
    hello.conf            # Application configuration file
    README                # README file
    root                  # Equiv of htdocs, dir for templates, css, javascript
        favicon.ico
        static            # Directory for static files
            images        # Directory for image files used in welcome screen
    script                # Directory for Perl scripts
        hello_cgi.pl      # To run your app as a cgi (not recommended)
        hello_create.pl   # To create models, views, controllers
        hello_fastcgi.pl  # To run app as a fastcgi program
        hello_server.pl   # The normal development server
        hello_test.pl     # Test your app from the command line
    t                     # Directory for tests
        01app.t           # Test scaffold
        02pod.t
        03podcoverage.t
</pre>
<p>Catalyst will &quot;auto-discover&quot; modules in the Controller, Model, and View directories. When you use the <i>hello_create.pl</i> script it will create Perl module scaffolds in those directories, plus test files in the &quot;t&quot; directory. The default location for templates is in the &quot;root&quot; directory. The scripts in the script directory will always start with the lowercased version of your application name. If your app is MaiTai, then the create script would be &quot;maitai_create.pl&quot;.</p>
<p>Though it's too early for any significant celebration, we already have a functioning application. We can use the Catalyst supplied script to start up a development server and view the default Catalyst page in your browser. All scripts in the script directory should be run from the base directory of your application, so change to the Hello directory.</p>
<p>Run the following command to start up the built-in development web server (make sure you didn't forget the &quot;&quot;cd Hello&quot;&quot; from the previous step):</p>
<p><b>Note</b>: The &quot;-r&quot; argument enables reloading on code changes so you don't have to stop and start the server when you update code. See &quot;perldoc script/hello_server.pl&quot; or &quot;script/hello_server.pl --help&quot; for additional options you might find helpful. Most of the rest of the tutorial will assume that you are using &quot;-r&quot; when you start the development server, but feel free to manually start and stop it (use &quot;Ctrl-C&quot; to breakout of the dev server) if you prefer.</p>

<pre>    $ script/hello_server.pl -r
    [debug] Debug messages enabled
    [debug] Statistics enabled
    [debug] Loaded plugins:
    .----------------------------------------------------------------------------.
    | Catalyst::Plugin::ConfigLoader  0.30                                       |
    '----------------------------------------------------------------------------'
    [debug] Loaded dispatcher &quot;Catalyst::Dispatcher&quot;
    [debug] Loaded engine &quot;Catalyst::Engine&quot;
    [debug] Found home &quot;/home/catalyst/Hello&quot;
    [debug] Loaded Config &quot;/home/catalyst/Hello/hello.conf&quot;
    [debug] Loaded components:
    .-----------------------------------------------------------------+----------.
    | Class                                                           | Type     |
    +-----------------------------------------------------------------+----------+
    | Hello::Controller::Root                                         | instance |
    '-----------------------------------------------------------------+----------'
    [debug] Loaded Private actions:
    .----------------------+--------------------------------------+--------------.
    | Private              | Class                                | Method       |
    +----------------------+--------------------------------------+--------------+
    | /default             | Hello::Controller::Root              | default      |
    | /end                 | Hello::Controller::Root              | end          |
    | /index               | Hello::Controller::Root              | index        |
    '----------------------+--------------------------------------+--------------'
    [debug] Loaded Path actions:
    .-------------------------------------+--------------------------------------.
    | Path                                | Private                              |
    +-------------------------------------+--------------------------------------+
    | /                                   | /index                               |
    | /                                   | /default                             |
    '-------------------------------------+--------------------------------------'
    [info] Hello powered by Catalyst 5.90002
    HTTP::Server::PSGI: Accepting connections at http://0:3000/
</pre>
<p>Point your web browser to &lt;http://localhost:3000&gt; (substituting a different hostname or IP address as appropriate) and you should be greeted by the Catalyst welcome screen (if you get some other welcome screen or an &quot;Index&quot; screen, you probably forgot to specify port 3000 in your URL). Information similar to the following should be appended to the logging output of the development server:</p>

<pre>    [info] Hello powered by Catalyst 5.90002
    HTTP::Server::PSGI: Accepting connections at http://0:3000/
    [info] *** Request 1 (0.067/s) [19026] [Tue Aug 30 17:24:32 2011] ***
    [debug] &quot;GET&quot; request for &quot;/&quot; from &quot;192.168.245.2&quot;
    [debug] Path is &quot;/&quot;
    [debug] Response Code: 200; Content-Type: text/html; charset=utf-8; Content-Length: 5613
    [info] Request took 0.040895s (24.453/s)
    .------------------------------------------------------------+-----------.
    | Action                                                     | Time      |
    +------------------------------------------------------------+-----------+
    | /index                                                     | 0.000916s |
    | /end                                                       | 0.000877s |
    '------------------------------------------------------------+-----------'
</pre>
<p><b>Note</b>: Press &quot;Ctrl-C&quot; to break out of the development server if necessary.</p> <h2>HELLO WORLD</h2> <h3>The Simplest Way</h3>
<p>The Root.pm controller is a place to put global actions that usually execute on the root URL. Open the <i>lib/Hello/Controller/Root.pm</i> file in your editor. You will see the &quot;index&quot; subroutine, which is responsible for displaying the welcome screen that you just saw in your browser.</p>

<pre>    sub index :Path :Args(0) {
        my ( $self, $c ) = @_;
        # Hello World
        $c-&gt;response-&gt;body( $c-&gt;welcome_message );
    }
</pre>
<p>Later on you'll want to change that to something more reasonable, such as a &quot;404&quot; message or a redirect, but for now just leave it alone.</p>
<p>The &quot;$c&quot; here refers to the Catalyst context, which is used to access the Catalyst application. In addition to many other things, the Catalyst context provides access to &quot;response&quot; and &quot;request&quot; objects. (See Catalyst::Runtime, Catalyst::Response, and Catalyst::Request)</p>
<p>&quot;$c-&gt;response-&gt;body&quot; sets the HTTP response (see Catalyst::Response), while &quot;$c-&gt;welcome_message&quot; is a special method that returns the welcome message that you saw in your browser.</p>
<p>The &quot;&quot;:Path :Args(0)&quot;&quot; after the method name are attributes which determine which URLs will be dispatched to this method. (You might see &quot;:Private&quot; if you are using an older version of Catalyst, but using that with &quot;default&quot; or &quot;index&quot; is currently deprecated. If so, you should also probably upgrade before continuing the tutorial.)</p>
<p>Some MVC frameworks handle dispatching in a central place. Catalyst, by policy, prefers to handle URL dispatching with attributes on controller methods. There is a lot of flexibility in specifying which URLs to match. This particular method will match all URLs, because it doesn't specify the path (nothing comes after &quot;Path&quot;), but will only accept a URL without any args because of the &quot;:Args(0)&quot;.</p>
<p>The default is to map URLs to controller names, and because of the way that Perl handles namespaces through package names, it is simple to create hierarchical structures in Catalyst. This means that you can create controllers with deeply nested actions in a clean and logical way. For example, the URL &quot;http://hello.com/admin/articles/create&quot; maps to the package &quot;Hello::Controller::Admin::Articles&quot;, and the &quot;create&quot; method.</p>
<p>While you leave the &quot;script/hello_server.pl -r&quot; command running the development server in one window (don't forget the &quot;-r&quot; at the end!), open another window and add the following subroutine to your <i>lib/Hello/Controller/Root.pm</i> file:</p>

<pre>    sub hello :Global {
        my ( $self, $c ) = @_;
        $c-&gt;response-&gt;body(&quot;Hello, World!&quot;);
    }
</pre>
<p><b>TIP</b>: See Appendix 1 for tips on removing the leading spaces when cutting and pasting example code from POD-based documents.</p>
<p>Notice in the window running the Development Server that you should get output similar to the following:</p>

<pre>    Saw changes to the following files:
     - /home/catalyst/Hello/lib/Hello/Controller/Root.pm (modify)
    Attempting to restart the server
    ...
    [debug] Loaded Private actions:
    .----------------------+--------------------------------------+--------------.
    | Private              | Class                                | Method       |
    +----------------------+--------------------------------------+--------------+
    | /default             | Hello::Controller::Root              | default      |
    | /end                 | Hello::Controller::Root              | end          |
    | /index               | Hello::Controller::Root              | index        |
    | /hello               | Hello::Controller::Root              | hello        |
    '----------------------+--------------------------------------+--------------'
    ...
</pre>
<p>The development server noticed the change in &quot;Hello::Controller::Root&quot; and automatically restarted itself.</p>
<p>Go to &lt;http://localhost:3000/hello&gt; to see &quot;Hello, World!&quot;. Also notice that the newly defined 'hello' action is listed under &quot;Loaded Private actions&quot; in the development server debug output.</p> <h3>Hello, World! Using a View and a Template</h3>
<p>In the Catalyst world a &quot;View&quot; itself is not a page of XHTML or a template designed to present a page to a browser. Rather, it is the module that determines the <i>type</i> of view -- HTML, PDF, XML, etc. For the thing that generates the <i>content</i> of that view (such as a Template Toolkit template file), the actual templates go under the &quot;root&quot; directory.</p>
<p>To create a TT view, run:</p>

<pre>    $ script/hello_create.pl view HTML TT
</pre>
<p>This creates the <i>lib/Hello/View/HTML.pm</i> module, which is a subclass of Catalyst::View::TT.</p>
<ul> <li>The &quot;view&quot; keyword tells the create script that you are creating a view.</li> <li>The first argument &quot;HTML&quot; tells the script to name the View module &quot;HTML.pm&quot;, which is a commonly used name for TT views. You can name it anything you want, such as &quot;MyView.pm&quot;. If you have more than one view, be sure to set the default_view in Hello.pm (See Catalyst::View::TT for more details on setting this).</li> <li>The final &quot;TT&quot; tells Catalyst the <i>type</i> of the view, with &quot;TT&quot; indicating that you want to use a Template Toolkit view.</li>
</ul>
<p>If you look at <i>lib/Hello/View/HTML.pm</i> you will find that it only contains a config statement to set the TT extension to &quot;.tt&quot;.</p>
<p>Now that the HTML.pm &quot;View&quot; exists, Catalyst will autodiscover it and be able to use it to display the view templates using the &quot;process&quot; method that it inherits from the Catalyst::View::TT class.</p>
<p>Template Toolkit is a very full-featured template facility, with excellent documentation at &lt;http://template-toolkit.org/&gt;, but since this is not a TT tutorial, we'll stick to only basic TT usage here (and explore some of the more common TT features in later chapters of the tutorial).</p>
<p>Create a <i>root/hello.tt</i> template file (put it in the &quot;root&quot; under the &quot;Hello&quot; directory that is the base of your application). Here is a simple sample:</p>

<pre>    &lt;p&gt;
        This is a TT view template, called '[% template.name %]'.
    &lt;/p&gt;
</pre>
<p>[% and %] are markers for the TT parts of the template. Inside you can access Perl variables and classes, and use TT directives. In this case, we're using a special TT variable that defines the name of the template file (<i>hello.tt</i>). The rest of the template is normal HTML.</p>
<p>Change the hello method in <i>lib/Hello/Controller/Root.pm</i> to the following:</p>

<pre>    sub hello :Global {
        my ( $self, $c ) = @_;
        $c-&gt;stash(template =&gt; 'hello.tt');
    }
</pre>
<p>This time, instead of doing &quot;$c-&gt;response-&gt;body()&quot;, you are setting the value of the &quot;template&quot; hash key in the Catalyst &quot;stash&quot;, an area for putting information to share with other parts of your application. The &quot;template&quot; key determines which template will be displayed at the end of the request cycle. Catalyst controllers have a default &quot;end&quot; action for all methods which causes the first (or default) view to be rendered (unless there's a &quot;$c-&gt;response-&gt;body()&quot; statement). So your template will be magically displayed at the end of your method.</p>
<p>After saving the file, the development server should automatically restart (again, the tutorial is written to assume that you are using the &quot;-r&quot; option -- manually restart it if you aren't), and look at &lt;http://localhost:3000/hello&gt; in your web browser again. You should see the template that you just created.</p>
<p><b>TIP:</b> If you keep the server running with &quot;-r&quot; in a &quot;background window,&quot; don't let that window get totally hidden... if you have a syntax error in your code, the debug server output will contain the error information.</p>
<p><b>Note:</b> You will probably run into a variation of the &quot;stash&quot; statement above that looks like:</p>

<pre>    $c-&gt;stash-&gt;{template} = 'hello.tt';
</pre>
<p>Although this style is still relatively common, the approach we used previous is becoming more common because it allows you to set multiple stash variables in one line. For example:</p>

<pre>    $c-&gt;stash(template =&gt; 'hello.tt', foo =&gt; 'bar',
              another_thing =&gt; 1);
</pre>
<p>You can also set multiple stash values with a hashref:</p>

<pre>    $c-&gt;stash({template =&gt; 'hello.tt', foo =&gt; 'bar',
              another_thing =&gt; 1});
</pre>
<p>Any of these formats work, but the &quot;$c-&gt;stash(name =&gt; value);&quot; style is growing in popularity -- you may wish to use it all the time (even when you are only setting a single value).</p> <h2>CREATE A SIMPLE CONTROLLER AND AN ACTION</h2>
<p>Create a controller named &quot;Site&quot; by executing the create script:</p>

<pre>    $ script/hello_create.pl controller Site
</pre>
<p>This will create a <i>lib/Hello/Controller/Site.pm</i> file (and a test file). If you bring Site.pm up in your editor, you can see that there's not much there to see.</p>
<p>In <i>lib/Hello/Controller/Site.pm</i>, add the following method:</p>

<pre>    sub test :Local {
        my ( $self, $c ) = @_;
        $c-&gt;stash(username =&gt; 'John',
                  template =&gt; 'site/test.tt');
    }
</pre>
<p>Notice the &quot;Local&quot; attribute on the &quot;test&quot; method. This will cause the &quot;test&quot; action (now that we have assigned an &quot;action type&quot; to the method it appears as a &quot;controller action&quot; to Catalyst) to be executed on the &quot;controller/method&quot; URL, or, in this case, &quot;site/test&quot;. We will see additional information on controller actions throughout the rest of the tutorial, but if you are curious take a look at &quot;Actions&quot; in Catalyst::Manual::Intro.</p>
<p>It's not actually necessary to set the template value as we do here. By default TT will attempt to render a template that follows the naming pattern &quot;controller/method.tt&quot;, and we're following that pattern here. However, in other situations you will need to specify the template (such as if you've &quot;forwarded&quot; to the method, or if it doesn't follow the default naming convention).</p>
<p>We've also put the variable &quot;username&quot; into the stash, for use in the template.</p>
<p>Make a subdirectory &quot;site&quot; in the &quot;root&quot; directory.</p>

<pre>    $ mkdir root/site
</pre>
<p>Create a new template file in that directory named <i>root/site/test.tt</i> and include a line like:</p>

<pre>    &lt;p&gt;Hello, [% username %]!&lt;/p&gt;
</pre>
<p>Once the server automatically restarts, notice in the server output that &quot;/site/test&quot; is listed in the Loaded Path actions. Go to &lt;http://localhost:3000/site/test&gt; in your browser and you should see your test.tt file displayed, including the name &quot;John&quot; that you set in the controller.</p>
<p>You can jump to the next chapter of the tutorial here: More Catalyst Basics</p> <h2>AUTHORS</h2>
<p>Gerda Shank, &quot;gerda.shank@gmail.com&quot; Kennedy Clark, &quot;hkclark@gmail.com&quot;</p>
<p>Feel free to contact the author for any errors or suggestions, but the best way to report issues is via the CPAN RT Bug system at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Manual&gt;.</p>
<p>Copyright 2006-2011, Kennedy Clark, under the Creative Commons Attribution Share-Alike License Version 3.0 (&lt;https://creativecommons.org/licenses/by-sa/3.0/us/&gt;).</p>
