---
title: "Catalyst::Manual::Tutorial::03_MoreCatalystBasics(3)"
name: "catalyst-manual-tutorial-03_morecatalystbasics"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-tutorial-03_morecatalystbasics/"
description: "Catalyst::Manual::Tutorial::03_MoreCatalystBasics – Catalyst Tutorial - Chapter 3: More Catalyst Application Development Basics"
---

<p>Catalyst::Manual::Tutorial::03_MoreCatalystBasics – Catalyst Tutorial - Chapter 3: More Catalyst Application Development Basics</p> <h2>OVERVIEW</h2>
<p>This is <b>Chapter 3 of 10</b> for the Catalyst tutorial.</p>
<p>Tutorial Overview</p>
<dl> 
<dt>1.</dt> 
<dd>Introduction</dd> 
<dt>2.</dt> 
<dd>Catalyst Basics</dd> 
<dt>3.</dt> 
<dd><b>03_More Catalyst Basics</b></dd> 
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
<p>This chapter of the tutorial builds on the work done in Chapter 2 to explore some features that are more typical of &quot;real world&quot; web applications. From this chapter of the tutorial onward, we will be building a simple book database application. Although the application will be too limited to be of use to anyone, it should provide a basic environment where we can explore a variety of features used in virtually all web applications.</p>
<p>Source code for the tutorial in included in the <i>/home/catalyst/Final</i> directory of the Tutorial Virtual machine (one subdirectory per chapter). There are also instructions for downloading the code in Catalyst::Manual::Tutorial::01_Intro.</p>
<p>Please take a look at &quot;STARTING WITH THE TUTORIAL VIRTUAL MACHINE&quot; in Catalyst::Manual::Tutorial::01_Intro before doing the rest of this tutorial. Although the tutorial should work correctly under most any recent version of Perl running on any operating system, the tutorial has been written using the virtual machine that is available for download. The entire tutorial has been tested to be sure it runs correctly in this environment, so it is the most trouble-free way to get started with Catalyst.</p> <h2>CREATE A NEW APPLICATION</h2>
<p>The remainder of the tutorial will build an application called &quot;MyApp&quot;. First use the Catalyst <i>catalyst.pl</i> script to initialize the framework for the &quot;MyApp&quot; application (make sure you aren't still inside the directory of the &quot;Hello&quot; application from the previous chapter of the tutorial or in a directory that already has a &quot;MyApp&quot; subdirectory):</p>

<pre>    $ catalyst.pl MyApp
    created &quot;MyApp&quot;
    created &quot;MyApp/script&quot;
    created &quot;MyApp/lib&quot;
    created &quot;MyApp/root&quot;
    ...
    created &quot;MyApp/script/myapp_create.pl&quot;
    Change to application directory and Run &quot;perl Makefile.PL&quot; to make sure your install is complete
</pre>
<p>And change the &quot;MyApp&quot; directory the helper created:</p>

<pre>    $ cd MyApp
</pre>
<p>This creates a similar skeletal structure to what we saw in Chapter 2 of the tutorial, except with &quot;MyApp&quot; and &quot;myapp&quot; substituted for &quot;Hello&quot; and &quot;hello&quot;. (As noted in Chapter 2, omit the &quot;.pl&quot; from the command if you are using Strawberry Perl.)</p> <h2>EDIT THE LIST OF CATALYST PLUGINS</h2>
<p>One of the greatest benefits of Catalyst is that it has such a large library of base classes and plugins available that you can use to easily add functionality to your application. Plugins are used to seamlessly integrate existing Perl modules into the overall Catalyst framework. In general, they do this by adding additional methods to the &quot;context&quot; object (generally written as $c) that Catalyst passes to every component throughout the framework.</p>
<p>Take a look at the file <i>lib/MyApp.pm</i> that the helper created above. By default, Catalyst enables three plugins/flags:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;-Debug&quot; Flag <p>Enables the Catalyst debug output you saw when we started the <i>script/myapp_server.pl</i> development server earlier. You can remove this item when you place your application into production.</p> <p>To be technically correct, it turns out that &quot;-Debug&quot; is not a plugin, but a <i>flag</i>. Although most of the items specified on the &quot;use Catalyst&quot; line of your application class will be plugins, Catalyst supports a limited number of flag options (of these, &quot;-Debug&quot; is the most common). See the documentation for Catalyst.pm to get details on other flags (currently &quot;-Engine&quot;, &quot;-Home&quot;, &quot;-Log&quot;, and &quot;-Stats&quot;).</p> <p>If you prefer, there are several other ways to enable debug output:</p> </dd>
</dl> <ul> <li>the &quot;$c-&gt;debug&quot; method on the $c Catalyst context object</li> <li>the &quot;-d&quot; option on the <i>script/myapp_server.pl</i> script</li> <li>the &quot;CATALYST_DEBUG=1&quot; environment variable (or &quot;CATALYST_DEBUG=0&quot; to temporarily disable debug output)</li>
</ul> <p><b>TIP</b>: Depending on your needs, it can be helpful to permanently remove &quot;-Debug&quot; from &quot;lib/MyApp.pm&quot; and then use the &quot;-d&quot; option to <i>script/myapp_server.pl</i> to re-enable it when needed. We will not be using that approach in the tutorial, but feel free to make use of it in your own projects.</p> <ul> <li>Catalyst::Plugin::ConfigLoader <p>&quot;ConfigLoader&quot; provides an automatic way to load configurable parameters for your application from a central Config::General file (versus having the values hard-coded inside your Perl modules). Config::General uses syntax very similar to Apache configuration files. We will see how to use this feature of Catalyst during the authentication and authorization sections (Chapter 5 and Chapter 6).</p> <p><b>IMPORTANT NOTE:</b> If you are using a version of Catalyst::Devel prior to version 1.06, be aware that Catalyst changed the default format from YAML to the more straightforward Config::General style. This tutorial uses the newer &quot;myapp.conf&quot; file for Config::General. However, Catalyst supports both formats and will automatically use either <i>myapp.conf</i> or <i>myapp.yml</i> (or any other format supported by Catalyst::Plugin::ConfigLoader and Config::Any). If you are using a version of Catalyst::Devel prior to 1.06, you can convert to the newer format by simply creating the <i>myapp.conf</i> file manually and deleting <i>myapp.yml</i>. The default contents of the <i>myapp.conf</i> you create should only consist of one line:</p>  <pre>    name MyApp
    </pre> <p><b>TIP</b>: This script can be useful for converting between configuration formats:</p>  <pre>    perl -Ilib -e 'use MyApp; use Config::General;
        Config::General-&gt;new-&gt;save_file(&quot;myapp.conf&quot;, MyApp-&gt;config);'
    </pre> </li> <li>Catalyst::Plugin::Static::Simple <p>&quot;Static::Simple&quot; provides an easy way to serve static content, such as images and CSS files, from the development server.</p> </li>
</ul>
<p>For our application, we want to add one new plugin to the mix. To do this, edit <i>lib/MyApp.pm</i> (this file is generally referred to as your <i>application class</i>) and delete the lines with:</p>

<pre>    use Catalyst qw/
        -Debug
        ConfigLoader
        Static::Simple
    /;
</pre>
<p>Then replace it with:</p>

<pre>    # Load plugins
    use Catalyst qw/
        -Debug
        ConfigLoader
        Static::Simple
        StackTrace
    /;
</pre>
<p><b>Note:</b> Recent versions of Catalyst::Devel have used a variety of techniques to load these plugins/flags. For example, you might see the following:</p>

<pre>    __PACKAGE__-&gt;setup(qw/-Debug ConfigLoader Static::Simple/);
</pre>
<p>Don't let these variations confuse you -- they all accomplish the same result.</p>
<p>This tells Catalyst to start using one additional plugin, Catalyst::Plugin::StackTrace, to add a stack trace near the top of the standard Catalyst &quot;debug screen&quot; (the screen Catalyst sends to your browser when an error occurs). Be aware that StackTrace output appears in your browser, not in the console window from which you're running your application, which is where logging output usually goes.</p>
<p>Make sure when adding new plugins you also include them as a new dependency within the Makefile.PL file. For example, after adding the StackTrace plugin the Makefile.PL should include the following line:</p>

<pre>    requires 'Catalyst::Plugin::StackTrace';
</pre>
<p><b>Notes:</b></p>
<ul> <li>&quot;__PACKAGE__&quot; is just a shorthand way of referencing the name of the package where it is used. Therefore, in <i>MyApp.pm</i>, &quot;__PACKAGE__&quot; is equivalent to &quot;MyApp&quot;.</li> <li>You will want to disable StackTrace before you put your application into production, but it can be helpful during development.</li> <li>When specifying plugins, you can omit &quot;Catalyst::Plugin::&quot; from the name. Additionally, you can spread the plugin names across multiple lines as shown here or place them all on one line.</li> <li>If you want to see what the StackTrace error screen looks like, edit <i>lib/MyApp/Controller/Root.pm</i> and put a &quot;die &quot;Oops&quot;;&quot; command in the &quot;sub index :Path :Args(0)&quot; method. Then start the development server and open &quot;http://localhost:3000/&quot; in your browser. You should get a screen that starts with &quot;Caught exception in MyApp::Controller::Root-&gt;index&quot; with sections showing a stacktrace, information about the Request and Response objects, the stash (something we will learn about soon), and the applications configuration. <b>Just don't forget to remove the die before you continue the tutorial!</b> :-)</li>
</ul> <h2>CREATE A CATALYST CONTROLLER</h2>
<p>As discussed earlier, controllers are where you write methods that interact with user input. Typically, controller methods respond to &quot;GET&quot; and &quot;POST&quot; requests from the user's web browser.</p>
<p>Use the Catalyst &quot;create&quot; script to add a controller for book-related actions:</p>

<pre>    $ script/myapp_create.pl controller Books
     exists &quot;/home/catalyst/MyApp/script/../lib/MyApp/Controller&quot;
     exists &quot;/home/catalyst/MyApp/script/../t&quot;
    created &quot;/home/catalyst/MyApp/script/../lib/MyApp/Controller/Books.pm&quot;
    created &quot;/home/catalyst/MyApp/script/../t/controller_Books.t&quot;
</pre>
<p>Then edit <i>lib/MyApp/Controller/Books.pm</i> (as discussed in Chapter 2 of the Tutorial, Catalyst has a separate directory under <i>lib/MyApp</i> for each of the three parts of MVC: &quot;Model&quot;, &quot;View&quot; and &quot;Controller&quot;) and add the following method to the controller:</p>

<pre>    =head2 list
    Fetch all book objects and pass to books/list.tt2 in stash to be displayed
    =cut
    sub list :Local {
        # Retrieve the usual Perl OO '$self' for this object. $c is the Catalyst
        # 'Context' that's used to 'glue together' the various components
        # that make up the application
        my ($self, $c) = @_;
        # Retrieve all of the book records as book model objects and store in the
        # stash where they can be accessed by the TT template
        # $c-&gt;stash(books =&gt; [$c-&gt;model('DB::Book')-&gt;all]);
        # But, for now, use this code until we create the model later
        $c-&gt;stash(books =&gt; '');
        # Set the TT template to use.  You will almost always want to do this
        # in your action methods (action methods respond to user input in
        # your controllers).
        $c-&gt;stash(template =&gt; 'books/list.tt2');
    }
</pre>
<p><b>TIP</b>: See Appendix 1 for tips on removing the leading spaces when cutting and pasting example code from POD-based documents.</p>
<p>Programmers experienced with object-oriented Perl should recognize $self as a reference to the object where this method was called. On the other hand, $c will be new to many Perl programmers who have not used Catalyst before. This is the &quot;Catalyst Context object&quot;, and it is automatically passed as the second argument to all Catalyst action methods. It is used to pass information between components and provide access to Catalyst and plugin functionality.</p>
<p>Catalyst Controller actions are regular Perl methods, but they make use of attributes (the &quot;&quot;:Local&quot;&quot; next to the &quot;&quot;sub list&quot;&quot; in the code above) to provide additional information to the Catalyst dispatcher logic (note that there can be an optional space between the colon and the attribute name; you will see attributes written both ways). Most Catalyst Controllers use one of five action types:</p>
<dl> 
<dt>•</dt> 
<dd><b>:Private</b> -- Use &quot;:Private&quot; for methods that you want to make into an action, but you do not want Catalyst to directly expose the method to your users. Catalyst will not map &quot;:Private&quot; methods to a URI. Use them for various sorts of &quot;special&quot; methods (the &quot;begin&quot;, &quot;auto&quot;, etc. discussed below) or for methods you want to be able to &quot;forward&quot; or &quot;detach&quot; to. (If the method is a &quot;plain old method&quot; that you don't want to be an action at all, then just define the method without any attribute -- you can call it in your code, but the Catalyst dispatcher will ignore it. You will also have to manually include $c if you want access to the context object in the method vs. having Catalyst automatically include $c in the argument list for you if it's a full-fledged action.) <p>There are five types of &quot;special&quot; built-in &quot;:Private&quot; actions: &quot;begin&quot;, &quot;end&quot;, &quot;default&quot;, &quot;index&quot;, and &quot;auto&quot;.</p> </dd>
</dl> <ul> <li>With &quot;begin&quot;, &quot;end&quot;, &quot;default&quot;, &quot;index&quot; private actions, only the most specific action of each type will be called. For example, if you define a &quot;begin&quot; action in your controller it will <i>override</i> a &quot;begin&quot; action in your application/root controller -- <i>only</i> the action in your controller will be called.</li> <li>Unlike the other actions where only a single method is called for each request, <i>every</i> auto action along the chain of namespaces will be called. Each &quot;auto&quot; action will be called <i>from the application/root</i> <i>controller down through the most specific class</i>.</li>
</ul> 
<ul> <li><b>:Path</b> -- &quot;:Path&quot; actions let you map a method to an explicit URI path. For example, &quot;:Path('list')&quot; in <i>lib/MyApp/Controller/Books.pm</i> would match on the URL &quot;http://localhost:3000/books/list&quot;, but &quot;:Path('/list')&quot; would match on &quot;http://localhost:3000/list&quot; (because of the leading slash). You can use :Args() to specify how many arguments an action should accept. See &quot;Action-types&quot; in Catalyst::Manual::Intro for more information and examples.</li> <li><b>:Local</b> -- &quot;:Local&quot; is merely a shorthand for &quot;:Path('_name_of_method_')&quot;. For example, these are equivalent: &quot;&quot;sub create_book :Local {...}&quot;&quot; and &quot;&quot;sub create_book :Path('create_book') {...}&quot;&quot;.</li> <li><b>:Global</b> -- &quot;:Global&quot; is merely a shorthand for &quot;:Path('/_name_of_method_')&quot;. For example, these are equivalent: &quot;&quot;sub create_book :Global {...}&quot;&quot; and &quot;&quot;sub create_book :Path('/create_book') {...}&quot;&quot;.</li> <li><b>:Chained</b> -- Newer Catalyst applications tend to use the Chained dispatch form of action types because of its power and flexibility. It allows a series of controller methods to be automatically dispatched when servicing a single user request. See Catalyst::Manual::Tutorial::04_BasicCRUD and Catalyst::DispatchType::Chained for more information on chained actions.</li>
</ul>
<p>You should refer to &quot;Action-types&quot; in Catalyst::Manual::Intro for additional information and for coverage of some lesser-used action types not discussed here (&quot;Regex&quot; and &quot;LocalRegex&quot;).</p> <h2>CATALYST VIEWS</h2>
<p>As mentioned in Chapter 2 of the tutorial, views are where you render output, typically for display in the user's web browser (but can generate other types of output such as PDF or JSON). The code in <i>lib/MyApp/View</i> selects the <i>type</i> of view to use, with the actual rendering template found in the &quot;root&quot; directory. As with virtually every aspect of Catalyst, options abound when it comes to the specific view technology you adopt inside your application. However, most Catalyst applications use the Template Toolkit, known as TT (for more information on TT, see &lt;http://www.template-toolkit.org&gt;). Other somewhat popular view technologies include Mason (&lt;http://www.masonhq.com&gt; and &lt;https://masonbook.houseabsolute.com/book/&gt;) and HTML::Template.</p> <h3>Create a Catalyst View</h3>
<p>When using TT for the Catalyst view, the main helper script is Catalyst::Helper::View::TT. You may also come across references to Catalyst::Helper::View::TTSite, but its use is now deprecated.</p>
<p>For our book application, enter the following command to enable the &quot;TT&quot; style of view rendering:</p>

<pre>    $ script/myapp_create.pl view HTML TT
     exists &quot;/home/catalyst/MyApp/script/../lib/MyApp/View&quot;
     exists &quot;/home/catalyst/MyApp/script/../t&quot;
     created &quot;/home/catalyst/MyApp/script/../lib/MyApp/View/HTML.pm&quot;
     created &quot;/home/catalyst/MyApp/script/../t/view_HTML.t&quot;
</pre>
<p>This creates a view called &quot;HTML&quot; (the first argument) in a file called &quot;HTML.pm&quot; that uses Catalyst::View::TT (the second argument) as the &quot;rendering engine&quot;.</p>
<p>It is now up to you to decide how you want to structure your view layout. For the tutorial, we will start with a very simple TT template to initially demonstrate the concepts, but quickly migrate to a more typical &quot;wrapper page&quot; type of configuration (where the &quot;wrapper&quot; controls the overall &quot;look and feel&quot; of your site from a single file or set of files).</p>
<p>Edit <i>lib/MyApp/View/HTML.pm</i> and you should see something similar to the following:</p>

<pre>    __PACKAGE__-&gt;config(
        TEMPLATE_EXTENSION =&gt; '.tt',
        render_die =&gt; 1,
    );
</pre>
<p>And update it to match:</p>

<pre>    __PACKAGE__-&gt;config(
        # Change default TT extension
        TEMPLATE_EXTENSION =&gt; '.tt2',
        render_die =&gt; 1,
    );
</pre>
<p>This changes the default extension for Template Toolkit from '.tt' to '.tt2'.</p>
<p>You can also configure components in your application class. For example, Edit <i>lib/MyApp.pm</i> and you should see the default configuration above the call to &quot;_PACKAGE__-&gt;setup&quot; (your defaults could be different depending on the version of Catalyst you are using):</p>

<pre>    __PACKAGE__-&gt;config(
        name =&gt; 'MyApp',
        # Disable deprecated behavior needed by old applications
        disable_component_resolution_regex_fallback =&gt; 1,
    );
</pre>
<p>Change this to match the following (insert a new &quot;__PACKAGE__-&gt;config&quot; below the existing statement):</p>

<pre>    __PACKAGE__-&gt;config(
        name =&gt; 'MyApp',
        # Disable deprecated behavior needed by old applications
        disable_component_resolution_regex_fallback =&gt; 1,
    );
    __PACKAGE__-&gt;config(
        # Configure the view
        'View::HTML' =&gt; {
            #Set the location for TT files
            INCLUDE_PATH =&gt; [
                __PACKAGE__-&gt;path_to( 'root', 'src' ),
            ],
        },
    );
</pre>
<p>This changes the base directory for your template files from &quot;root&quot; to <i>root/src</i>.</p>
<p>Please stick with the settings above for the duration of the tutorial, but feel free to use whatever options you desire in your applications (as with most things in Perl, there's more than one way to do it...).</p>
<p><b>Note:</b> We will use <i>root/src</i> as the base directory for our template files, with a full naming convention of <i>root/src/_controller_name_/_action_name_.tt2</i>. Another popular option is to use <i>root/</i> as the base (with a full filename pattern of <i>root/_controller_name_/_action_name_.tt2</i>).</p> <h3>Create a TT Template Page</h3>
<p>First create a directory for book-related TT templates:</p>

<pre>    $ mkdir -p root/src/books
</pre>
<p>Then create <i>root/src/books/list.tt2</i> in your editor and enter:</p>

<pre>    [% # This is a TT comment. -%]
    [%- # Provide a title -%]
    [% META title = 'Book List' -%]
    [% # Note That the '-' at the beginning or end of TT code  -%]
    [% # &quot;chomps&quot; the whitespace/newline at that end of the    -%]
    [% # output (use View Source in browser to see the effect) -%]
    [% # Some basic HTML with a loop to display books -%]
    &lt;table&gt;
    &lt;tr&gt;&lt;th&gt;Title&lt;/th&gt;&lt;th&gt;Rating&lt;/th&gt;&lt;th&gt;Author(s)&lt;/th&gt;&lt;/tr&gt;
    [% # Display each book in a table row %]
    [% FOREACH book IN books -%]
      &lt;tr&gt;
        &lt;td&gt;[% book.title %]&lt;/td&gt;
        &lt;td&gt;[% book.rating %]&lt;/td&gt;
        &lt;td&gt;&lt;/td&gt;
      &lt;/tr&gt;
    [% END -%]
    &lt;/table&gt;
</pre>
<p>As indicated by the inline comments above, the &quot;META title&quot; line uses TT's META feature to provide a title to the &quot;wrapper&quot; that we will create later (and essentially does nothing at the moment). Meanwhile, the &quot;FOREACH&quot; loop iterates through each &quot;book&quot; model object and prints the &quot;title&quot; and &quot;rating&quot; fields.</p>
<p>The &quot;[%&quot; and &quot;%]&quot; tags are used to delimit Template Toolkit code. TT supports a wide variety of directives for &quot;calling&quot; other files, looping, conditional logic, etc. In general, TT simplifies the usual range of Perl operators down to the single dot (&quot;.&quot;) operator. This applies to operations as diverse as method calls, hash lookups, and list index values (see Template::Manual::Variables for details and examples). In addition to the usual Template::Toolkit module Pod documentation, you can access the TT manual at Template::Manual.</p>
<p><b>TIP:</b> While you can build all sorts of complex logic into your TT templates, you should in general keep the &quot;code&quot; part of your templates as simple as possible. If you need more complex logic, create helper methods in your model that abstract out a set of code into a single call from your TT template. (Note that the same is true of your controller logic as well -- complex sections of code in your controllers should often be pulled out and placed into your model objects.) In Chapter 4 of the tutorial we will explore some extremely helpful and powerful features of DBIx::Class that allow you to pull code out of your views and controllers and place it where it rightfully belongs in a model class.</p> <h3>Test Run The Application</h3>
<p>To test your work so far, first start the development server:</p>

<pre>    $ script/myapp_server.pl -r
</pre>
<p>Then point your browser to &lt;http://localhost:3000&gt; and you should still get the Catalyst welcome page. Next, change the URL in your browser to &lt;http://localhost:3000/books/list&gt;. If you have everything working so far, you should see a web page that displays nothing other than our column headers for &quot;Title&quot;, &quot;Rating&quot;, and &quot;Author(s)&quot; -- we will not see any books until we get the database and model working below.</p>
<p>If you run into problems getting your application to run correctly, it might be helpful to refer to some of the debugging techniques covered in the Debugging chapter of the tutorial.</p> <h2>CREATE A SQLITE DATABASE</h2>
<p>In this step, we make a text file with the required SQL commands to create a database table and load some sample data. We will use SQLite (&lt;https://www.sqlite.org&gt;), a popular database that is lightweight and easy to use. Be sure to get at least version 3. Open <i>myapp01.sql</i> in your editor and enter:</p>

<pre>    --
    -- Create a very simple database to hold book and author information
    --
    PRAGMA foreign_keys = ON;
    CREATE TABLE book (
            id          INTEGER PRIMARY KEY,
            title       TEXT ,
            rating      INTEGER
    );
    -- 'book_author' is a many-to-many join table between books &amp; authors
    CREATE TABLE book_author (
            book_id     INTEGER REFERENCES book(id) ON DELETE CASCADE ON UPDATE CASCADE,
            author_id   INTEGER REFERENCES author(id) ON DELETE CASCADE ON UPDATE CASCADE,
            PRIMARY KEY (book_id, author_id)
    );
    CREATE TABLE author (
            id          INTEGER PRIMARY KEY,
            first_name  TEXT,
            last_name   TEXT
    );
    ---
    --- Load some sample data
    ---
    INSERT INTO book VALUES (1, 'CCSP SNRS Exam Certification Guide', 5);
    INSERT INTO book VALUES (2, 'TCP/IP Illustrated, Volume 1', 5);
    INSERT INTO book VALUES (3, 'Internetworking with TCP/IP Vol.1', 4);
    INSERT INTO book VALUES (4, 'Perl Cookbook', 5);
    INSERT INTO book VALUES (5, 'Designing with Web Standards', 5);
    INSERT INTO author VALUES (1, 'Greg', 'Bastien');
    INSERT INTO author VALUES (2, 'Sara', 'Nasseh');
    INSERT INTO author VALUES (3, 'Christian', 'Degu');
    INSERT INTO author VALUES (4, 'Richard', 'Stevens');
    INSERT INTO author VALUES (5, 'Douglas', 'Comer');
    INSERT INTO author VALUES (6, 'Tom', 'Christiansen');
    INSERT INTO author VALUES (7, 'Nathan', 'Torkington');
    INSERT INTO author VALUES (8, 'Jeffrey', 'Zeldman');
    INSERT INTO book_author VALUES (1, 1);
    INSERT INTO book_author VALUES (1, 2);
    INSERT INTO book_author VALUES (1, 3);
    INSERT INTO book_author VALUES (2, 4);
    INSERT INTO book_author VALUES (3, 5);
    INSERT INTO book_author VALUES (4, 6);
    INSERT INTO book_author VALUES (4, 7);
    INSERT INTO book_author VALUES (5, 8);
</pre>
<p>Then use the following command to build a <i>myapp.db</i> SQLite database:</p>

<pre>    $ sqlite3 myapp.db &lt; myapp01.sql
</pre>
<p>If you need to create the database more than once, you probably want to issue the &quot;rm myapp.db&quot; command to delete the database before you use the &quot;sqlite3 myapp.db &lt; myapp01.sql&quot; command.</p>
<p>Once the <i>myapp.db</i> database file has been created and initialized, you can use the SQLite command line environment to do a quick dump of the database contents:</p>

<pre>    $ sqlite3 myapp.db
    SQLite version 3.7.3
    Enter &quot;.help&quot; for instructions
    Enter SQL statements terminated with a &quot;;&quot;
    sqlite&gt; select * from book;
    1|CCSP SNRS Exam Certification Guide|5
    2|TCP/IP Illustrated, Volume 1|5
    3|Internetworking with TCP/IP Vol.1|4
    4|Perl Cookbook|5
    5|Designing with Web Standards|5
    sqlite&gt; .q
    $
</pre>
<p>Or:</p>

<pre>    $ sqlite3 myapp.db &quot;select * from book&quot;
    1|CCSP SNRS Exam Certification Guide|5
    2|TCP/IP Illustrated, Volume 1|5
    3|Internetworking with TCP/IP Vol.1|4
    4|Perl Cookbook|5
    5|Designing with Web Standards|5
</pre>
<p>As with most other SQL tools, if you are using the full &quot;interactive&quot; environment you need to terminate your SQL commands with a &quot;;&quot; (it's not required if you do a single SQL statement on the command line). Use &quot;.q&quot; to exit from SQLite from the SQLite interactive mode and return to your OS command prompt.</p>
<p>Please note that here we have chosen to use 'singular' table names. This is because the default inflection code for older versions of DBIx::Class::Schema::Loader does NOT handle plurals. There has been much philosophical discussion on whether table names should be plural or singular. There is no one correct answer, as long as one makes a choice and remains consistent with it. If you prefer plural table names (e.g. you think that they are easier to read) then see the documentation in &quot;naming&quot; in DBIx::Class::Schema::Loader::Base (version 0.05 or greater).</p>
<p>For using other databases, such as PostgreSQL or MySQL, see Appendix 2.</p> <h2>DATABASE ACCESS WITH DBIx::Class</h2>
<p>Catalyst can be used with virtually any form of datastore available via Perl. For example, Catalyst::Model::DBI can be used to access databases through the traditional Perl DBI interface or you can use a model to access files of any type on the filesystem. However, most Catalyst applications use some form of object-relational mapping (ORM) technology to create objects associated with tables in a relational database, and Matt Trout's DBIx::Class (abbreviated as &quot;DBIC&quot;) is the usual choice (this tutorial will use DBIx::Class).</p>
<p>Although DBIx::Class has included support for a &quot;create=dynamic&quot; mode to automatically read the database structure every time the application starts, its use is no longer recommended. While it can make for &quot;flashy&quot; demos, the use of the &quot;create=static&quot; mode we use below can be implemented just as quickly and provides many advantages (such as the ability to add your own methods to the overall DBIC framework, a technique that we see in Chapter 4).</p> <h3>Create Static DBIx::Class Schema Files</h3>
<p><b>Note:</b> If you are not following along in the Tutorial Virtual Machine, please be sure that you have version 1.27 or higher of DBD::SQLite and version 0.39 or higher of Catalyst::Model::DBIC::Schema. (The Tutorial VM already has versions that are known to work.) You can get your currently installed version numbers with the following commands.</p>

<pre>    $ perl -MCatalyst::Model::DBIC::Schema\ 999
    $ perl -MDBD::SQLite\ 999
</pre>
<p>Before you continue, make sure your <i>myapp.db</i> database file is in the application's topmost directory. Now use the model helper with the &quot;create=static&quot; option to read the database with DBIx::Class::Schema::Loader and automatically build the required files for us:</p>

<pre>    $ script/myapp_create.pl model DB DBIC::Schema MyApp::Schema \
        create=static dbi:SQLite:myapp.db \
        on_connect_do=&quot;PRAGMA foreign_keys = ON&quot;
     exists &quot;/home/catalyst/MyApp/script/../lib/MyApp/Model&quot;
     exists &quot;/home/catalyst/MyApp/script/../t&quot;
    Dumping manual schema for MyApp::Schema to directory /home/catalyst/MyApp/script/../lib ...
    Schema dump completed.
    created &quot;/home/catalyst/MyApp/script/../lib/MyApp/Model/DB.pm&quot;
    created &quot;/home/catalyst/MyApp/script/../t/model_DB.t&quot;
</pre>
<p>Please note the '\' above. Depending on your environment, you might be able to cut and paste the text as shown or need to remove the '\' character to that the command is all on a single line.</p>
<p>The <i>script/myapp_create.pl</i> command breaks down like this:</p>
<ul> <li>&quot;DB&quot; is the name of the model class to be created by the helper in the <i>lib/MyApp/Model</i> directory.</li> <li>&quot;DBIC::Schema&quot; is the type of the model to create. This equates to Catalyst::Model::DBIC::Schema, the standard way to use a DBIC-based model inside of Catalyst.</li> <li>&quot;MyApp::Schema&quot; is the name of the DBIC schema file written to <i>lib/MyApp/Schema.pm</i>.</li> <li>&quot;create=static&quot; causes DBIx::Class::Schema::Loader to load the schema as it runs and then write that information out into <i>lib/MyApp/Schema.pm</i> and files under the <i>lib/MyApp/Schema</i> directory.</li> <li>&quot;dbi:SQLite:myapp.db&quot; is the standard DBI connect string for use with SQLite.</li> <li>And finally, the &quot;on_connect_do&quot; string requests that DBIx::Class::Schema::Loader create foreign key relationships for us (this is not needed for databases such as PostgreSQL and MySQL, but is required for SQLite). If you take a look at <i>lib/MyApp/Model/DB.pm</i>, you will see that the SQLite pragma is propagated to the Model, so that SQLite's recent (and optional) foreign key enforcement is enabled at the start of every database connection.</li>
</ul>
<p>If you look in the <i>lib/MyApp/Schema.pm</i> file, you will find that it only contains a call to the &quot;load_namespaces&quot; method. You will also find that <i>lib/MyApp</i> contains a &quot;Schema&quot; subdirectory, which then has a subdirectory called &quot;Result&quot;. This &quot;Result&quot; subdirectory then has files named according to each of the tables in our simple database (<i>Author.pm</i>, <i>BookAuthor.pm</i>, and <i>Book.pm</i>). These three files are called &quot;Result Classes&quot; (or &quot;ResultSource Classes&quot;) in DBIx::Class nomenclature. Although the Result Class files are named after tables in our database, the classes correspond to the <i>row-level data</i> that is returned by DBIC (more on this later, especially in &quot;EXPLORING THE POWER OF DBIC&quot; in Catalyst::Manual::Tutorial::04_BasicCRUD).</p>
<p>The idea with the Result Source files created under <i>lib/MyApp/Schema/Result</i> by the &quot;create=static&quot; option is to only edit the files below the &quot;# DO NOT MODIFY THIS OR ANYTHING ABOVE!&quot; warning. If you place all of your changes below that point in the file, you can regenerate the automatically created information at the top of each file should your database structure get updated.</p>
<p>Also note the &quot;flow&quot; of the model information across the various files and directories. Catalyst will initially load the model from <i>lib/MyApp/Model/DB.pm</i>. This file contains a reference to <i>lib/MyApp/Schema.pm</i>, so that file is loaded next. Finally, the call to &quot;load_namespaces&quot; in &quot;Schema.pm&quot; will load each of the &quot;Result Class&quot; files from the <i>lib/MyApp/Schema/Result</i> subdirectory. The final outcome is that Catalyst will dynamically create three table-specific Catalyst models every time the application starts (you can see these three model files listed in the debug output generated when you launch the application).</p>
<p>Additionally, the <i>lib/MyApp/Schema.pm</i> model can easily be loaded outside of Catalyst, for example, in command-line utilities and/or cron jobs. <i>lib/MyApp/Model/DB.pm</i> provides a very thin &quot;bridge&quot; between Catalyst and this external database model. Once you see how we can add some powerful features to our DBIC model in Chapter 4, the elegance of this approach will start to become more obvious.</p>
<p><b>NOTE:</b> Older versions of Catalyst::Model::DBIC::Schema use the deprecated DBIx::Class &quot;load_classes&quot; technique instead of the newer &quot;load_namespaces&quot;. For new applications, please try to use &quot;load_namespaces&quot; since it more easily supports a very useful DBIC technique called &quot;ResultSet Classes.&quot; If you need to convert an existing application from &quot;load_classes&quot; to &quot;load_namespaces,&quot; you can use this process to automate the migration, but first make sure you have version 0.39 of Catalyst::Model::DBIC::Schema and DBIx::Class::Schema::Loader version 0.05000 or later.</p>

<pre>    $ # Re-run the helper to upgrade for you
    $ script/myapp_create.pl model DB DBIC::Schema MyApp::Schema \
        create=static naming=current use_namespaces=1 \
        dbi:SQLite:myapp.db \
        on_connect_do=&quot;PRAGMA foreign_keys = ON&quot;
</pre> <h2>ENABLE THE MODEL IN THE CONTROLLER</h2>
<p>Open <i>lib/MyApp/Controller/Books.pm</i> and un-comment the model code we left disabled earlier so that your version matches the following (un-comment the line containing &quot;[$c-&gt;model('DB::Book')-&gt;all]&quot; and delete the next 2 lines):</p>

<pre>    =head2 list
    Fetch all book objects and pass to books/list.tt2 in stash to be displayed
    =cut
    sub list :Local {
        # Retrieve the usual Perl OO '$self' for this object. $c is the Catalyst
        # 'Context' that's used to 'glue together' the various components
        # that make up the application
        my ($self, $c) = @_;
        # Retrieve all of the book records as book model objects and store
        # in the stash where they can be accessed by the TT template
        $c-&gt;stash(books =&gt; [$c-&gt;model('DB::Book')-&gt;all]);
        # Set the TT template to use.  You will almost always want to do this
        # in your action methods (action methods respond to user input in
        # your controllers).
        $c-&gt;stash(template =&gt; 'books/list.tt2');
    }
</pre>
<p><b>TIP</b>: You may see the &quot;$c-&gt;model('DB::Book')&quot; un-commented above written as &quot;$c-&gt;model('DB')-&gt;resultset('Book')&quot;. The two are equivalent. Either way, &quot;$c-&gt;model&quot; returns a DBIx::Class::ResultSet which handles queries against the database and iterating over the set of results that is returned.</p>
<p>We are using the &quot;-&gt;all&quot; to fetch all of the books. DBIC supports a wide variety of more advanced operations to easily do things like filtering and sorting the results. For example, the following could be used to sort the results by descending title:</p>

<pre>    $c-&gt;model('DB::Book')-&gt;search({}, {order_by =&gt; 'title DESC'});
</pre>
<p>Some other examples are provided in &quot;Complex WHERE clauses&quot; in DBIx::Class::Manual::Cookbook, with additional information found at &quot;search&quot; in DBIx::Class::ResultSet, &quot;Searching&quot; in DBIx::Class::Manual::FAQ, DBIx::Class::Manual::Intro and Catalyst::Model::DBIC::Schema.</p> <h3>Test Run The Application</h3>
<p>First, let's enable an environment variable that causes DBIx::Class to dump the SQL statements used to access the database. This is a helpful trick when you are trying to debug your database-oriented code. Press &quot;Ctrl-C&quot; to break out of the development server and enter:</p>

<pre>    $ export DBIC_TRACE=1
    $ script/myapp_server.pl -r
</pre>
<p>This assumes you are using bash as your shell -- adjust accordingly if you are using a different shell (for example, under tcsh, use &quot;setenv DBIC_TRACE 1&quot;).</p>
<p><b>NOTE:</b> You can also set this in your code using &quot;$class-&gt;storage-&gt;debug(1);&quot;. See DBIx::Class::Manual::Troubleshooting for details (including options to log to a file instead of displaying to the Catalyst development server log).</p>
<p>Then launch the Catalyst development server. The log output should display something like:</p>

<pre>    $ script/myapp_server.pl -r
    [debug] Debug messages enabled
    [debug] Statistics enabled
    [debug] Loaded plugins:
    .----------------------------------------------------------------------------.
    | Catalyst::Plugin::ConfigLoader  0.30                                       |
    | Catalyst::Plugin::StackTrace  0.11                                         |
    '----------------------------------------------------------------------------'
    [debug] Loaded dispatcher &quot;Catalyst::Dispatcher&quot;
    [debug] Loaded engine &quot;Catalyst::Engine&quot;
    [debug] Found home &quot;/home/catalyst/MyApp&quot;
    [debug] Loaded Config &quot;/home/catalyst/MyApp/myapp.conf&quot;
    [debug] Loaded components:
    .-----------------------------------------------------------------+----------.
    | Class                                                           | Type     |
    +-----------------------------------------------------------------+----------+
    | MyApp::Controller::Books                                        | instance |
    | MyApp::Controller::Root                                         | instance |
    | MyApp::Model::DB                                                | instance |
    | MyApp::Model::DB::Author                                        | class    |
    | MyApp::Model::DB::Book                                          | class    |
    | MyApp::Model::DB::BookAuthor                                    | class    |
    | MyApp::View::HTML                                               | instance |
    '-----------------------------------------------------------------+----------'
    [debug] Loaded Private actions:
    .----------------------+--------------------------------------+--------------.
    | Private              | Class                                | Method       |
    +----------------------+--------------------------------------+--------------+
    | /default             | MyApp::Controller::Root              | default      |
    | /end                 | MyApp::Controller::Root              | end          |
    | /index               | MyApp::Controller::Root              | index        |
    | /books/index         | MyApp::Controller::Books             | index        |
    | /books/list          | MyApp::Controller::Books             | list         |
    '----------------------+--------------------------------------+--------------'
    [debug] Loaded Path actions:
    .-------------------------------------+--------------------------------------.
    | Path                                | Private                              |
    +-------------------------------------+--------------------------------------+
    | /                                   | /default                             |
    | /                                   | /index                               |
    | /books                              | /books/index                         |
    | /books/list                         | /books/list                          |
    '-------------------------------------+--------------------------------------'
    [info] MyApp powered by Catalyst 5.80020
    HTTP::Server::PSGI: Accepting connections at http://0:3000
</pre>
<p><b>NOTE:</b> Be sure you run the <i>script/myapp_server.pl</i> command from the 'base' directory of your application, not inside the <i>script</i> directory itself or it will not be able to locate the <i>myapp.db</i> database file. You can use a fully qualified or a relative path to locate the database file, but we did not specify that when we ran the model helper earlier.</p>
<p>Some things you should note in the output above:</p>
<ul> <li>Catalyst::Model::DBIC::Schema dynamically created three model classes, one to represent each of the three tables in our database (&quot;MyApp::Model::DB::Author&quot;, &quot;MyApp::Model::DB::BookAuthor&quot;, and &quot;MyApp::Model::DB::Book&quot;).</li> <li>The &quot;list&quot; action in our Books controller showed up with a path of &quot;/books/list&quot;.</li>
</ul>
<p>Point your browser to &lt;http://localhost:3000&gt; and you should still get the Catalyst welcome page.</p>
<p>Next, to view the book list, change the URL in your browser to &lt;http://localhost:3000/books/list&gt;. You should get a list of the five books loaded by the <i>myapp01.sql</i> script above without any formatting. The rating for each book should appear on each row, but the &quot;Author(s)&quot; column will still be blank (we will fill that in later).</p>
<p>Also notice in the output of the <i>script/myapp_server.pl</i> that DBIx::Class used the following SQL to retrieve the data:</p>

<pre>    SELECT me.id, me.title, me.rating FROM book me
</pre>
<p>because we enabled DBIC_TRACE.</p>
<p>You now have the beginnings of a simple but workable web application. Continue on to future sections and we will develop the application more fully.</p> <h2>CREATE A WRAPPER FOR THE VIEW</h2>
<p>When using TT, you can (and should) create a wrapper that will literally wrap content around each of your templates. This is certainly useful as you have one main source for changing things that will appear across your entire site/application instead of having to edit many individual files.</p> <h3>Configure HTML.pm For The Wrapper</h3>
<p>In order to create a wrapper, you must first edit your TT view and tell it where to find your wrapper file.</p>
<p>Edit your TT view in <i>lib/MyApp/View/HTML.pm</i> and change it to match the following:</p>

<pre>    __PACKAGE__-&gt;config(
        # Change default TT extension
        TEMPLATE_EXTENSION =&gt; '.tt2',
        # Set the location for TT files
        INCLUDE_PATH =&gt; [
                MyApp-&gt;path_to( 'root', 'src' ),
            ],
        # Set to 1 for detailed timer stats in your HTML as comments
        TIMER              =&gt; 0,
        # This is your wrapper template located in the 'root/src'
        WRAPPER =&gt; 'wrapper.tt2',
    );
</pre> <h3>Create the Wrapper Template File and Stylesheet</h3>
<p>Next you need to set up your wrapper template. Basically, you'll want to take the overall layout of your site and put it into this file. For the tutorial, open <i>root/src/wrapper.tt2</i> and input the following:</p>

<pre>    &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
    &lt;!DOCTYPE html PUBLIC &quot;-//W3C//DTD XHTML 1.0 Strict//EN&quot; [%#
        %]&quot;http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd&quot;&gt;
    &lt;html xmlns=&quot;http://www.w3.org/1999/xhtml&quot; xml:lang=&quot;en&quot; lang=&quot;en&quot;&gt;
    &lt;head&gt;
    &lt;title&gt;[% template.title or &quot;My Catalyst App!&quot; %]&lt;/title&gt;
    &lt;link rel=&quot;stylesheet&quot; href=&quot;[% c.uri_for('/static/css/main.css') %]&quot; /&gt;
    &lt;/head&gt;
    &lt;body&gt;
    &lt;div id=&quot;outer&quot;&gt;
    &lt;div id=&quot;header&quot;&gt;
        [%# Your logo could go here -%]
        &lt;img src=&quot;[% c.uri_for('/static/images/btn_88x31_powered.png') %]&quot; /&gt;
        [%# Insert the page title -%]
        &lt;h1&gt;[% template.title or site.title %]&lt;/h1&gt;
    &lt;/div&gt;
    &lt;div id=&quot;bodyblock&quot;&gt;
    &lt;div id=&quot;menu&quot;&gt;
        Navigation:
        &lt;ul&gt;
            &lt;li&gt;&lt;a href=&quot;[% c.uri_for('/books/list') %]&quot;&gt;Home&lt;/a&gt;&lt;/li&gt;
            &lt;li&gt;&lt;a href=&quot;[% c.uri_for('/')
                %]&quot; title=&quot;Catalyst Welcome Page&quot;&gt;Welcome&lt;/a&gt;&lt;/li&gt;
        &lt;/ul&gt;
    &lt;/div&gt;&lt;!-- end menu --&gt;
    &lt;div id=&quot;content&quot;&gt;
        [%# Status and error messages %]
        &lt;span class=&quot;message&quot;&gt;[% status_msg %]&lt;/span&gt;
        &lt;span class=&quot;error&quot;&gt;[% error_msg %]&lt;/span&gt;
        [%# This is where TT will stick all of your template's contents. -%]
        [% content %]
    &lt;/div&gt;&lt;!-- end content --&gt;
    &lt;/div&gt;&lt;!-- end bodyblock --&gt;
    &lt;div id=&quot;footer&quot;&gt;Copyright (c) your name goes here&lt;/div&gt;
    &lt;/div&gt;&lt;!-- end outer --&gt;
    &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>Notice the status and error message sections in the code above:</p>

<pre>    &lt;span class=&quot;status&quot;&gt;[% status_msg %]&lt;/span&gt;
    &lt;span class=&quot;error&quot;&gt;[% error_msg %]&lt;/span&gt;
</pre>
<p>If we set either message in the Catalyst stash (e.g., &quot;$c-&gt;stash-&gt;{status_msg} = 'Request was successful!'&quot;) it will be displayed whenever any view used by that request is rendered. The &quot;message&quot; and &quot;error&quot; CSS styles can be customized to suit your needs in the <i>root/static/css/main.css</i> file we create below.</p>
<p><b>Notes:</b></p>
<ul> <li>The Catalyst stash only lasts for a single HTTP request. If you need to retain information across requests you can use Catalyst::Plugin::Session (we will use Catalyst sessions in the Authentication chapter of the tutorial).</li> <li>Although it is beyond the scope of this tutorial, you may wish to use a JavaScript or AJAX tool such as jQuery (&lt;https://www.jquery.com&gt;) or Dojo (&lt;https://dojotoolkit.org/&gt;).</li>
</ul>
<p><i>Create A Basic Stylesheet</i></p>
<p>First create a central location for stylesheets under the static directory:</p>

<pre>    $ mkdir root/static/css
</pre>
<p>Then open the file <i>root/static/css/main.css</i> (the file referenced in the stylesheet href link of our wrapper above) and add the following content:</p>

<pre>    #header {
        text-align: center;
    }
    #header h1 {
        margin: 0;
    }
    #header img {
        float: right;
    }
    #footer {
        text-align: center;
        font-style: italic;
        padding-top: 20px;
    }
    #menu {
        font-weight: bold;
        background-color: #ddd;
    }
    #menu ul {
        list-style: none;
        float: left;
        margin: 0;
        padding: 0 0 50% 5px;
        font-weight: normal;
        background-color: #ddd;
        width: 100px;
    }
    #content {
        margin-left: 120px;
    }
    .message {
        color: #390;
    }
    .error {
        color: #f00;
    }
</pre>
<p>You may wish to check out a &quot;CSS Framework&quot; like Emastic (&lt;http://code.google.com/p/emastic/&gt;) as a way to quickly provide lots of high-quality CSS functionality.</p> <h3>Test Run The Application</h3>
<p>Hit &quot;Reload&quot; in your web browser and you should now see a formatted version of our basic book list. (Again, the development server should have automatically restarted when you made changes to <i>lib/MyApp/View/HTML.pm</i>. If you are not using the &quot;-r&quot; option, you will need to hit &quot;Ctrl-C&quot; and manually restart it. Also note that the development server does <i>NOT</i> need to restart for changes to the TT and static files we created and edited in the &quot;root&quot; directory -- those updates are handled on a per-request basis.)</p>
<p>Although our wrapper and stylesheet are obviously very simple, you should see how it allows us to control the overall look of an entire website from two central files. To add new pages to the site, just provide a template that fills in the &quot;content&quot; section of our wrapper template -- the wrapper will provide the overall feel of the page.</p> <h3>Updating the Generated DBIx::Class Result Class Files</h3>
<p>If you take a look at the Schema files automatically generated by DBIx::Class::Schema::Loader, you will see that it has already defined &quot;has_many&quot; and &quot;belongs_to&quot; relationships on each side of our foreign keys. For example, take a look at <i>lib/MyApp/Schema/Result/Book.pm</i> and notice the following code:</p>

<pre>    =head1 RELATIONS
    =head2 book_authors
    Type: has_many
    Related object: L&lt;MyApp::Schema::Result::BookAuthor&gt;
    =cut
    __PACKAGE__-&gt;has_many(
      &quot;book_authors&quot;,
      &quot;MyApp::Schema::Result::BookAuthor&quot;,
      { &quot;foreign.book_id&quot; =&gt; &quot;self.id&quot; },
      { cascade_copy =&gt; 0, cascade_delete =&gt; 0 },
    );
</pre>
<p>Each &quot;Book&quot; &quot;has_many&quot; &quot;book_authors&quot;, where &quot;BookAuthor&quot; is the many-to-many table that allows each Book to have multiple Authors, and each Author to have multiple books. The arguments to &quot;has_many&quot; are:</p>
<ul> <li>&quot;book_authors&quot; - The name for this relationship. DBIC will create an accessor on the &quot;Books&quot; DBIC Row object with this name.</li> <li>&quot;MyApp::Schema::Result::BookAuthor&quot; - The name of the DBIC model class referenced by this &quot;has_many&quot; relationship.</li> <li>&quot;foreign.book_id&quot; - &quot;book_id&quot; is the name of the foreign key column in the <i>foreign</i> table that points back to this table.</li> <li>&quot;self.id&quot; - &quot;id&quot; is the name of the column in <i>this</i> table that is referenced by the foreign key.</li>
</ul>
<p>See &quot;has_many&quot; in DBIx::Class::Relationship for additional information. Note that you might see a &quot;hand coded&quot; version of the &quot;has_many&quot; relationship above expressed as:</p>

<pre>    __PACKAGE__-&gt;has_many(
      &quot;book_authors&quot;,
      &quot;MyApp::Schema::Result::BookAuthor&quot;,
      &quot;book_id&quot;,
    );
</pre>
<p>Where the third argument is simply the name of the column in the foreign table. However, the hashref syntax used by DBIx::Class::Schema::Loader is more flexible (for example, it can handle &quot;multi-column foreign keys&quot;).</p>
<p><b>Note:</b> If you are using older versions of SQLite and related DBIC tools, you will need to manually define your &quot;has_many&quot; and &quot;belongs_to&quot; relationships. We recommend upgrading to the versions specified above. :-)</p>
<p>Have a look at <i>lib/MyApp/Schema/Result/BookAuthor.pm</i> and notice that there is a &quot;belongs_to&quot; relationship defined that acts as the &quot;mirror image&quot; to the &quot;has_many&quot; relationship we just looked at above:</p>

<pre>    =head1 RELATIONS
    =head2 book
    Type: belongs_to
    Related object: L&lt;MyApp::Schema::Result::Book&gt;
    =cut
    __PACKAGE__-&gt;belongs_to(
      &quot;book&quot;,
      &quot;MyApp::Schema::Result::Book&quot;,
      { id =&gt; &quot;book_id&quot; },
      { join_type =&gt; &quot;LEFT&quot;, on_delete =&gt; &quot;CASCADE&quot;, on_update =&gt; &quot;CASCADE&quot; },
    );
</pre>
<p>The arguments are similar, but see &quot;belongs_to&quot; in DBIx::Class::Relationship for the details.</p>
<p>Although recent versions of SQLite and DBIx::Class::Schema::Loader automatically handle the &quot;has_many&quot; and &quot;belongs_to&quot; relationships, &quot;many_to_many&quot; relationship bridges (not technically a relationship) currently need to be manually inserted. To add a &quot;many_to_many&quot; relationship bridge, first edit <i>lib/MyApp/Schema/Result/Book.pm</i> and add the following text below the &quot;# You can replace this text...&quot; comment:</p>

<pre>    # many_to_many():
    #   args:
    #     1) Name of relationship bridge, DBIC will create accessor with this name
    #     2) Name of has_many() relationship this many_to_many() is shortcut for
    #     3) Name of belongs_to() relationship in model class of has_many() above
    #   You must already have the has_many() defined to use a many_to_many().
    __PACKAGE__-&gt;many_to_many(authors =&gt; 'book_authors', 'author');
</pre>
<p><b>Note:</b> Be careful to put this code <i>above</i> the &quot;1;&quot; at the end of the file. As with any Perl package, we need to end the last line with a statement that evaluates to &quot;true&quot;. This is customarily done with &quot;1;&quot; on a line by itself.</p>
<p>The &quot;many_to_many&quot; relationship bridge is optional, but it makes it easier to map a book to its collection of authors. Without it, we would have to &quot;walk&quot; through the &quot;book_author&quot; table as in &quot;$book-&gt;book_author-&gt;first-&gt;author-&gt;last_name&quot; (we will see examples on how to use DBIx::Class objects in your code soon, but note that because &quot;$book-&gt;book_author&quot; can return multiple authors, we have to use &quot;first&quot; to display a single author). &quot;many_to_many&quot; allows us to use the shorter &quot;$book-&gt;author-&gt;first-&gt;last_name&quot;. Note that you cannot define a &quot;many_to_many&quot; relationship bridge without also having the &quot;has_many&quot; relationship in place.</p>
<p>Then edit <i>lib/MyApp/Schema/Result/Author.pm</i> and add the reverse &quot;many_to_many&quot; relationship bridge for &quot;Author&quot; as follows (again, be careful to put in above the &quot;1;&quot; but below the &quot;# DO NOT MODIFY THIS OR ANYTHING ABOVE!&quot; comment):</p>

<pre>    # many_to_many():
    #   args:
    #     1) Name of relationship bridge, DBIC will create accessor with this name
    #     2) Name of has_many() relationship this many_to_many() is shortcut for
    #     3) Name of belongs_to() relationship in model class of has_many() above
    #   You must already have the has_many() defined to use a many_to_many().
    __PACKAGE__-&gt;many_to_many(books =&gt; 'book_authors', 'book');
</pre> <h3>Run The Application</h3>
<p>Run the Catalyst development server script with the &quot;DBIC_TRACE&quot; option (it might still be enabled from earlier in the tutorial, but here is an alternate way to specify the trace option just in case):</p>

<pre>    $ DBIC_TRACE=1 script/myapp_server.pl -r
</pre>
<p>Make sure that the application loads correctly and that you see the three dynamically created model classes (one for each of the Result Classes we created).</p>
<p>Then hit the URL &lt;http://localhost:3000/books/list&gt; with your browser and be sure that the book list still displays correctly.</p>
<p><b>Note:</b> You will not see the authors yet because the view isn't taking advantage of these relationships. Read on to the next section where we update the template to do that.</p> <h2>UPDATING THE VIEW</h2>
<p>Let's add a new column to our book list page that takes advantage of the relationship information we manually added to our schema files in the previous section. Edit <i>root/src/books/list.tt2</i> and replace the &quot;empty&quot; table cell &quot;&quot;&lt;td&gt;&lt;/td&gt;&quot;&quot; with the following:</p>

<pre>    ...
    &lt;td&gt;
      [% # NOTE: See Chapter 4 for a better way to do this!                      -%]
      [% # First initialize a TT variable to hold a list.  Then use a TT FOREACH -%]
      [% # loop in 'side effect notation' to load just the last names of the     -%]
      [% # authors into the list. Note that the 'push' TT vmethod doesn't return -%]
      [% # a value, so nothing will be printed here.  But, if you have something -%]
      [% # in TT that does return a value and you don't want it printed, you     -%]
      [% # 1) assign it to a bogus value, or                                     -%]
      [% # 2) use the CALL keyword to call it and discard the return value.      -%]
      [% tt_authors = [ ];
         tt_authors.push(author.last_name) FOREACH author = book.authors %]
      [% # Now use a TT 'virtual method' to display the author count in parens   -%]
      [% # Note the use of the TT filter &quot;| html&quot; to escape dangerous characters -%]
      ([% tt_authors.size | html %])
      [% # Use another TT vmethod to join &amp; print the names &amp; comma separators   -%]
      [% tt_authors.join(', ') | html %]
    &lt;/td&gt;
    ...
</pre>
<p><b>IMPORTANT NOTE:</b> Again, you should keep as much &quot;logic code&quot; as possible out of your views. This kind of logic belongs in your model (the same goes for controllers -- keep them as &quot;thin&quot; as possible and push all of the &quot;complicated code&quot; out to your model objects). Avoid code like you see in the previous example -- we are only using it here to show some extra features in TT until we get to the more advanced model features we will see in Chapter 4 (see &quot;EXPLORING THE POWER OF DBIC&quot; in Catalyst::Manual::Tutorial::04_BasicCRUD).</p>
<p>Then hit &quot;Reload&quot; in your browser (note that you don't need to reload the development server or use the &quot;-r&quot; option when updating TT templates) and you should now see the number of authors each book has along with a comma-separated list of the authors' last names. (If you didn't leave the development server running from the previous step, you will obviously need to start it before you can refresh your browser window.)</p>
<p>If you are still running the development server with &quot;DBIC_TRACE&quot; enabled, you should also now see five more &quot;SELECT&quot; statements in the debug output (one for each book as the authors are being retrieved by DBIx::Class):</p>

<pre>    SELECT me.id, me.title, me.rating FROM book me:
    SELECT author.id, author.first_name, author.last_name FROM book_author me
    JOIN author author ON author.id = me.author_id WHERE ( me.book_id = ? ): '1'
    SELECT author.id, author.first_name, author.last_name FROM book_author me
    JOIN author author ON author.id = me.author_id WHERE ( me.book_id = ? ): '2'
    SELECT author.id, author.first_name, author.last_name FROM book_author me
    JOIN author author ON author.id = me.author_id WHERE ( me.book_id = ? ): '3'
    SELECT author.id, author.first_name, author.last_name FROM book_author me
    JOIN author author ON author.id = me.author_id WHERE ( me.book_id = ? ): '4'
    SELECT author.id, author.first_name, author.last_name FROM book_author me
    JOIN author author ON author.id = me.author_id WHERE ( me.book_id = ? ): '5'
</pre>
<p>Also note in <i>root/src/books/list.tt2</i> that we are using &quot;| html&quot;, a type of TT filter, to escape characters such as &lt; and &gt; to &amp;lt; and &amp;gt; and avoid various types of dangerous hacks against your application. In a real application, you would probably want to put &quot;| html&quot; at the end of every field where a user has control over the information that can appear in that field (and can therefore inject markup or code if you don't &quot;neutralize&quot; those fields). In addition to &quot;| html&quot;, Template Toolkit has a variety of other useful filters that can be found in the documentation for Template::Filters. (While we are on the topic of security and escaping of dangerous values, one of the advantages of using tools like DBIC for database access or HTML::FormFu for form management [see Chapter 9] is that they automatically handle most escaping for you and therefore dramatically increase the security of your app.)</p> <h2>RUNNING THE APPLICATION FROM THE COMMAND LINE</h2>
<p>In some situations, it can be useful to run your application and display a page without using a browser. Catalyst lets you do this using the <i>script/myapp_test.pl</i> script. Just supply the URL you wish to display and it will run that request through the normal controller dispatch logic and use the appropriate view to render the output (obviously, complex pages may dump a lot of text to your terminal window). For example, if &quot;Ctrl+C&quot; out of the development server and then type:</p>

<pre>    $ script/myapp_test.pl &quot;/books/list&quot;
</pre>
<p>You should get the same text as if you visited &lt;http://localhost:3000/books/list&gt; with the normal development server and asked your browser to view the page source. You can even pipe this HTML text output to a text-based browser using a command like:</p>

<pre>    $ script/myapp_test.pl &quot;/books/list&quot; | lynx -stdin
</pre>
<p>And you should see a fully rendered text-based view of your page. (If you are following along in Debian 6, type &quot;sudo aptitude -y install lynx&quot; to install lynx.) If you do start lynx, you can use the &quot;Q&quot; key to quit.</p> <h2>OPTIONAL INFORMATION</h2>
<p><b>NOTE: The rest of this chapter of the tutorial is optional. You can</b> <b>skip to Chapter 4, Basic CRUD,</b> <b>if you wish.</b></p> <h3>Using 'RenderView' for the Default View</h3>
<p>Once your controller logic has processed the request from a user, it forwards processing to your view in order to generate the appropriate response output. Catalyst uses Catalyst::Action::RenderView by default to automatically perform this operation. If you look in <i>lib/MyApp/Controller/Root.pm</i>, you should see the empty definition for the &quot;sub end&quot; method:</p>

<pre>    sub end : ActionClass('RenderView') {}
</pre>
<p>The following bullet points provide a quick overview of the &quot;RenderView&quot; process:</p>
<ul> <li><i>Root.pm</i> is designed to hold application-wide logic.</li> <li>At the end of a given user request, Catalyst will call the most specific &quot;end&quot; method that's appropriate. For example, if the controller for a request has an &quot;end&quot; method defined, it will be called. However, if the controller does not define a controller-specific &quot;end&quot; method, the &quot;global&quot; &quot;end&quot; method in <i>Root.pm</i> will be called.</li> <li>Because the definition includes an &quot;ActionClass&quot; attribute, the Catalyst::Action::RenderView logic will be executed <b>after</b> any code inside the definition of &quot;sub end&quot; is run. See Catalyst::Manual::Actions for more information on &quot;ActionClass&quot;.</li> <li>Because &quot;sub end&quot; is empty, this effectively just runs the default logic in &quot;RenderView&quot;. However, you can easily extend the &quot;RenderView&quot; logic by adding your own code inside the empty method body (&quot;{}&quot;) created by the Catalyst Helpers when we first ran the <i>catalyst.pl</i> to initialize our application. See Catalyst::Action::RenderView for more detailed information on how to extend &quot;RenderView&quot; in &quot;sub end&quot;.</li>
</ul> <h3>RenderView's &quot;dump_info&quot; Feature</h3>
<p>One of the nice features of &quot;RenderView&quot; is that it automatically allows you to add &quot;dump_info=1&quot; to the end of any URL for your application and it will force the display of the &quot;exception dump&quot; screen to the client browser. You can try this out by pointing your browser to this URL:</p>

<pre>    http://localhost:3000/books/list?dump_info=1
</pre>
<p>You should get a page with the following message at the top:</p>

<pre>    Caught exception in MyApp::Controller::Root-&gt;end &quot;Forced debug -
    Scrubbed output at /usr/share/perl5/Catalyst/Action/RenderView.pm line 46.&quot;
</pre>
<p>Along with a summary of your application's state at the end of the processing for that request. The &quot;Stash&quot; section should show a summarized version of the DBIC book model objects. If desired, you can adjust the summarization logic (called &quot;scrubbing&quot; logic) -- see Catalyst::Action::RenderView for details.</p>
<p>Note that you shouldn't need to worry about &quot;normal clients&quot; using this technique to &quot;reverse engineer&quot; your application -- &quot;RenderView&quot; only supports the &quot;dump_info=1&quot; feature when your application is running in &quot;-Debug&quot; mode (something you won't do once you have your application deployed in production).</p> <h3>Using The Default Template Name</h3>
<p>By default, &quot;Catalyst::View::TT&quot; will look for a template that uses the same name as your controller action, allowing you to save the step of manually specifying the template name in each action. For example, this would allow us to remove the &quot;$c-&gt;stash-&gt;{template} = 'books/list.tt2';&quot; line of our &quot;list&quot; action in the Books controller. Open &quot;lib/MyApp/Controller/Books.pm&quot; in your editor and comment out this line to match the following (only the &quot;$c-&gt;stash-&gt;{template}&quot; line has changed):</p>

<pre>    =head2 list
    Fetch all book objects and pass to books/list.tt2 in stash to be displayed
    =cut
    sub list :Local {
        # Retrieve the usual Perl OO '$self' for this object. $c is the Catalyst
        # 'Context' that's used to 'glue together' the various components
        # that make up the application
        my ($self, $c) = @_;
        # Retrieve all of the book records as book model objects and store in the
        # stash where they can be accessed by the TT template
        $c-&gt;stash(books =&gt; [$c-&gt;model('DB::Book')-&gt;all]);
        # Set the TT template to use.  You will almost always want to do this
        # in your action methods (actions methods respond to user input in
        # your controllers).
        #$c-&gt;stash(template =&gt; 'books/list.tt2');
    }
</pre>
<p>You should now be able to access the &lt;http://localhost:3000/books/list&gt; URL as before.</p>
<p><b>NOTE:</b> If you use the default template technique, you will <b>not</b> be able to use either the &quot;$c-&gt;forward&quot; or the &quot;$c-&gt;detach&quot; mechanisms (these are discussed in Chapter 2 and Chapter 9 of the Tutorial).</p>
<p><b>IMPORTANT:</b> Make sure that you do <b>not</b> skip the following section before continuing to the next chapter 4 Basic CRUD.</p> <h3>Return To A Manually Specified Template</h3>
<p>In order to be able to use &quot;$c-&gt;forward&quot; and &quot;$c-&gt;detach&quot; later in the tutorial, you should remove the comment from the statement in &quot;sub list&quot; in <i>lib/MyApp/Controller/Books.pm</i>:</p>

<pre>    $c-&gt;stash(template =&gt; 'books/list.tt2');
</pre>
<p>Then delete the &quot;TEMPLATE_EXTENSION&quot; line in <i>lib/MyApp/View/HTML.pm</i>.</p>
<p>Check the &lt;http://localhost:3000/books/list&gt; URL in your browser. It should look the same manner as with earlier sections.</p>
<p>You can jump to the next chapter of the tutorial here: Basic CRUD</p> <h2>AUTHOR</h2>
<p>Kennedy Clark, &quot;hkclark@gmail.com&quot;</p>
<p>Feel free to contact the author for any errors or suggestions, but the best way to report issues is via the CPAN RT Bug system at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Manual&gt;.</p>
<p>Copyright 2006-2011, Kennedy Clark, under the Creative Commons Attribution Share-Alike License Version 3.0 (&lt;https://creativecommons.org/licenses/by-sa/3.0/us/&gt;).</p>
