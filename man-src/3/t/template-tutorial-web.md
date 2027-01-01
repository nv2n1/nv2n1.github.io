---
title: "Template::Tutorial::Web(3)"
name: "template-tutorial-web"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-tutorial-web/"
description: "Template::Tutorial::Web – Generating Web Content Using the Template Toolkit"
---

<p>Template::Tutorial::Web – Generating Web Content Using the Template Toolkit</p> <h2>Overview</h2>
<p>This tutorial document provides a introduction to the Template Toolkit and demonstrates some of the typical ways it may be used for generating web content. It covers the generation of static pages from templates using the tpage and ttree scripts and then goes on to show dynamic content generation using CGI scripts and Apache/mod_perl handlers.</p>
<p>Various features of the Template Toolkit are introduced and described briefly and explained by use of example. For further information, see Template, Template::Manual and the various sections within it. e.g</p>

<pre>    perldoc Template                    # Template.pm module usage
    perldoc Template::Manual            # index to manual
    perldoc Template::Manual::Config    # e.g. configuration options
</pre>
<p>The documentation is also available in HTML format to read online, or download from the Template Toolkit web site:</p>

<pre>    http://template-toolkit.org/docs/
</pre> <h2>Introduction</h2>
<p>The Template Toolkit is a set of Perl modules which collectively implement a template processing system.</p>
<p>A template is a text document with special markup tags embedded in it. By default, the Template Toolkit uses '&quot;[%&quot;' and '&quot;%]&quot;' to denote the start and end of a tag. Here's an example:</p>

<pre>    [% INCLUDE header %]
    
    People of [% planet %], your attention please.
    
    This is [% captain %] of the
    Galactic Hyperspace Planning Council.
    
    As you will no doubt be aware, the plans
    for development of the outlying regions
    of the Galaxy require the building of a
    hyperspatial express route through your
    star system, and regrettably your planet
    is one of those scheduled for destruction.
    
    The process will take slightly less than
    [% time %].
    
    Thank you.
    
    [% INCLUDE footer %]
</pre>
<p>Tags can contain simple <i>variables</i> (like &quot;planet&quot; and &quot;captain&quot;) and more complex <i>directives</i> that start with an upper case keyword (like &quot;INCLUDE&quot;). A directive is an instruction that tells the template processor to perform some action, like processing another template (&quot;header&quot; and &quot;footer&quot; in this example) and inserting the output into the current template. In fact, the simple variables we mentioned are actually &quot;GET&quot; directives, but the &quot;GET&quot; keyword is optional.</p>

<pre>    People of [% planet %], your attention please.      # short form
    People of [% GET planet %], your attention please.  # long form
</pre>
<p>Other directives include &quot;SET&quot; to set a variable value (the &quot;SET&quot; keyword is also optional), &quot;FOREACH&quot; to iterate through a list of values, and &quot;IF&quot;, &quot;UNLESS&quot;, &quot;ELSIF&quot; and &quot;ELSE&quot; to declare conditional blocks.</p>
<p>The Template Toolkit processes all <i>text</i> files equally, regardless of what kind of content they contain. So you can use TT to generate HTML, XML, CSS, Javascript, Perl, RTF, LaTeX, or any other text-based format. In this tutorial, however, we'll be concentrating on generating HTML for web pages.</p> <h2>Generating Static Web Content</h2>
<p>Here's an example of a template used to generate an HTML document.</p>

<pre>    [%  INCLUDE header
          title = 'This is an HTML example';
        
        pages = [
          { url   = 'http://foo.org'
            title = 'The Foo Organisation' 
          }
          { url   = 'http://bar.org'
            title = 'The Bar Organisation' 
          }
        ]
    %]
       &lt;h1&gt;Some Interesting Links&lt;/h1&gt;
       &lt;ul&gt;
    [%  FOREACH page IN pages %]
         &lt;li&gt;&lt;a href=&quot;[% page.url %]&quot;&gt;[% page.title %]&lt;/a&gt;
    [%  END %]
       &lt;/ul&gt;
    
    [% INCLUDE footer %]
</pre>
<p>This example shows how the &quot;INCLUDE&quot; directive is used to load and process separate '&quot;header&quot;' and '&quot;footer&quot;' template files, including the output in the current document. These files might look something like this:</p>
<p>header:</p>

<pre>    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;[% title %]&lt;/title&gt;
      &lt;/head&gt;
      &lt;body&gt;
</pre>
<p>footer:</p>

<pre>        &lt;div class=&quot;copyright&quot;&gt;
          &amp;copy; Copyright 2007 Arthur Dent
        &lt;/div&gt;
      &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>The example also uses the &quot;FOREACH&quot; directive to iterate through the '&quot;pages&quot;' list to build a table of links. In this example, we have defined this list within the template to contain a number of hash references, each containing a '&quot;url&quot;' and '&quot;title&quot;' member. The &quot;FOREACH&quot; directive iterates through the list, aliasing '&quot;page&quot;' to each item (in this case, hash array references). The &quot;[% page.url %]&quot; and &quot;[% page.title %]&quot; directives then access the individual values in the hash arrays and insert them into the document.</p> <h3>Using tpage</h3>
<p>Having created a template file we can now process it to generate some real output. The quickest and easiest way to do this is to use the tpage script. This is provided as part of the Template Toolkit and should be installed in your usual Perl bin directory.</p>
<p>Assuming you saved your template file as <i>example.html</i>, you would run the command:</p>

<pre>    $ tpage example.html
</pre>
<p>This will process the template file, sending the output to &quot;STDOUT&quot; (i.e. whizzing past you on the screen). You may want to redirect the output to a file but be careful not to specify the same name as the template file, or you'll overwrite it. You may want to use one prefix for your templates (e.g. '&quot;.tt&quot;') and another (e.g. '&quot;.html&quot;') for the output files.</p>

<pre>    $ tpage example.tt &gt; example.html
</pre>
<p>Or you can redirect the output to another directory. e.g.</p>

<pre>    $ tpage templates/example.tt &gt; html/example.html
</pre>
<p>The output generated would look like this:</p>

<pre>    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;This is an HTML example&lt;/title&gt;
      &lt;/head&gt;
      &lt;body&gt;
        &lt;h1&gt;Some Interesting Links&lt;/h1&gt;
        &lt;ul&gt;
          &lt;li&gt;&lt;a href=&quot;http://foo.org&quot;&gt;The Foo Organsiation&lt;/a&gt;
          &lt;li&gt;&lt;a href=&quot;http://bar.org&quot;&gt;The Bar Organsiation&lt;/a&gt;
        &lt;/ul&gt;
        &lt;div class=&quot;copyright&quot;&gt;
          &amp;copy; Copyright 2007 Arthur Dent
        &lt;/div&gt;
      &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>The <i>header</i> and <i>footer</i> template files have been included (assuming you created them and they're in the current directory) and the link data has been built into an HTML list.</p> <h3>Using ttree</h3>
<p>The tpage script gives you a simple and easy way to process a single template without having to write any Perl code. The &lt;ttree:Template::Tools::ttree&gt; script, also distributed as part of the Template Toolkit, provides a more flexible way to process a number of template documents in one go.</p>
<p>The first time you run the script, it will ask you if it should create a configuration file (<i>.ttreerc</i>) in your home directory. Answer &quot;y&quot; to have it create the file.</p>
<p>The &lt;ttree:Template::Tools::ttree&gt; documentation describes how you can change the location of this file and also explains the syntax and meaning of the various options in the file. Comments are written to the sample configuration file which should also help.</p>
<p>In brief, the configuration file describes the directories in which template files are to be found (&quot;src&quot;), where the corresponding output should be written to (&quot;dest&quot;), and any other directories (&quot;lib&quot;) that may contain template files that you plan to &quot;INCLUDE&quot; into your source documents. You can also specify processing options (such as &quot;verbose&quot; and &quot;recurse&quot;) and provide regular expression to match files that you don't want to process (&quot;ignore&quot;, &quot;accept&quot;)&gt; or should be copied instead of being processed as templates (&quot;copy&quot;).</p>
<p>An example <i>.ttreerc</i> file is shown here:</p>
<p>$HOME/.ttreerc:</p>

<pre>    verbose 
    recurse
    
    # this is where I keep other ttree config files
    cfg = ~/.ttree
    
    src  = ~/websrc/src
    lib  = ~/websrc/lib
    dest = ~/public_html/test
    
    ignore = \b(CVS|RCS)\b
    ignore = ^#
</pre>
<p>You can create many different configuration files and store them in the directory specified in the &quot;cfg&quot; option, shown above. You then add the &quot;-f filename&quot; option to &quot;ttree&quot; to have it read that file.</p>
<p>When you run the script, it compares all the files in the &quot;src&quot; directory (including those in sub-directories if the &quot;recurse&quot; option is set), with those in the &quot;dest&quot; directory. If the destination file doesn't exist or has an earlier modification time than the corresponding source file, then the source will be processed with the output written to the destination file. The &quot;-a&quot; option forces all files to be processed, regardless of modification times.</p>
<p>The script <i>doesn't</i> process any of the files in the &quot;lib&quot; directory, but it does add it to the &quot;INCLUDE_PATH&quot; for the template processor so that it can locate these files via an &quot;INCLUDE&quot;, &quot;PROCESS&quot; or &quot;WRAPPER&quot; directive. Thus, the &quot;lib&quot; directory is an excellent place to keep template elements such as header, footers, etc., that aren't complete documents in their own right.</p>
<p>You can also specify various Template Toolkit options from the configuration file. Consult the ttree documentation and help summary (&quot;ttree -h&quot;) for full details. e.g.</p>
<p>$HOME/.ttreerc:</p>

<pre>    pre_process = config
    interpolate
    post_chomp
</pre>
<p>The &quot;pre_process&quot; option allows you to specify a template file which should be processed before each file. Unsurprisingly, there's also a &quot;post_process&quot; option to add a template after each file. In the fragment above, we have specified that the &quot;config&quot; template should be used as a prefix template. We can create this file in the &quot;lib&quot; directory and use it to define some common variables, including those web page links we defined earlier and might want to re-use in other templates. We could also include an HTML header, title, or menu bar in this file which would then be prepended to each and every template file, but for now we'll keep all that in a separate &quot;header&quot; file.</p>
<p>$lib/config:</p>

<pre>    [% root     = '~/abw'
       home     = &quot;$root/index.html&quot;
       images   = &quot;$root/images&quot;
       email    = 'abw@wardley.org'
       graphics = 1
       webpages = [
         { url =&gt; 'http://foo.org', title =&gt; 'The Foo Organsiation' }
         { url =&gt; 'http://bar.org', title =&gt; 'The Bar Organsiation' }
       ]
    %]
</pre>
<p>Assuming you've created or copied the &quot;header&quot; and &quot;footer&quot; files from the earlier example into your &quot;lib&quot; directory, you can now start to create web pages like the following in your &quot;src&quot; directory and process them with &quot;ttree&quot;.</p>
<p>$src/newpage.html:</p>

<pre>    [% INCLUDE header
       title = 'Another Template Toolkit Test Page'
    %]
    
        &lt;a href=&quot;[% home %]&quot;&gt;Home&lt;/a&gt;
        &lt;a href=&quot;mailto:[% email %]&quot;&gt;Email&lt;/a&gt;
    
    [% IF graphics %]
        &lt;img src=&quot;[% images %]/logo.gif&quot; align=right width=60 height=40&gt;
    [% END %]
    
    [% INCLUDE footer %]
</pre>
<p>Here we've shown how pre-defined variables can be used as flags to enable certain feature (e.g. &quot;graphics&quot;) and to specify common items such as an email address and URL's for the home page, images directory and so on. This approach allows you to define these values once so that they're consistent across all pages and can easily be changed to new values.</p>
<p>When you run <i>ttree</i>, you should see output similar to the following (assuming you have the verbose flag set).</p>

<pre>    ttree 2.9 (Template Toolkit version 2.20)
    
         Source: /home/abw/websrc/src
    Destination: /home/abw/public_html/test
   Include Path: [ /home/abw/websrc/lib ]
         Ignore: [ \b(CVS|RCS)\b, ^# ]
           Copy: [  ]
         Accept: [ * ]
         
    + newpage.html
</pre>
<p>The &quot;+&quot; in front of the &quot;newpage.html&quot; filename shows that the file was processed, with the output being written to the destination directory. If you run the same command again, you'll see the following line displayed instead showing a &quot;-&quot; and giving a reason why the file wasn't processed.</p>

<pre>    - newpage.html                     (not modified)
</pre>
<p>It has detected a &quot;newpage.html&quot; in the destination directory which is more recent than that in the source directory and so hasn't bothered to waste time re-processing it. To force all files to be processed, use the &quot;-a&quot; option. You can also specify one or more filenames as command line arguments to &quot;ttree&quot;:</p>

<pre>    tpage newpage.html
</pre>
<p>This is what the destination page looks like.</p>
<p>$dest/newpage.html:</p>

<pre>    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;Another Template Toolkit Test Page&lt;/title&gt;
      &lt;/head&gt;
      &lt;body&gt;
        
        &lt;a href=&quot;~/abw/index.html&quot;&gt;Home&lt;/a&gt;
        &lt;a href=&quot;mailto:abw@wardley.org&quot;&gt;Email me&lt;/a&gt;
        &lt;img src=&quot;~/abw/images/logo.gif&quot; align=right width=60 height=40&gt;
        
        &lt;div class=&quot;copyright&quot;&gt;
          &amp;copy; Copyright 2007 Arthur Dent
        &lt;/div&gt;
      &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>You can add as many documents as you like to the &quot;src&quot; directory and &quot;ttree&quot; will apply the same process to them all. In this way, it is possible to build an entire tree of static content for a web site with a single command. The added benefit is that you can be assured of consistency in links, header style, or whatever else you choose to implement in terms of common templates elements or variables.</p> <h2>Dynamic Content Generation Via CGI Script</h2>
<p>The Template module provides a simple front-end to the Template Toolkit for use in CGI scripts and Apache/mod_perl handlers. Simply &quot;use&quot; the Template module, create an object instance with the <b>new()</b> method and then call the <b>process()</b> method on the object, passing the name of the template file as a parameter. The second parameter passed is a reference to a hash array of variables that we want made available to the template:</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Template;
    
    my $file = 'src/greeting.html';
    my $vars = {
       message  =&gt; &quot;Hello World\n&quot;
    };
    
    my $template = Template-&gt;new();
    
    $template-&gt;process($file, $vars)
        || die &quot;Template process failed: &quot;, $template-&gt;error(), &quot;\n&quot;;
</pre>
<p>So that our scripts will work with the same template files as our earlier examples, we'll can add some configuration options to the constructor to tell it about our environment:</p>

<pre>    my $template-&gt;new({
        # where to find template files
        INCLUDE_PATH =&gt; ['/home/abw/websrc/src', '/home/abw/websrc/lib'],
        # pre-process lib/config to define any extra values
        PRE_PROCESS  =&gt; 'config',
    });
</pre>
<p>Note that here we specify the &quot;config&quot; file as a &quot;PRE_PROCESS&quot; option. This means that the templates we process can use the same global variables defined earlier for our static pages. We don't have to replicate their definitions in this script. However, we can supply additional data and functionality specific to this script via the hash of variables that we pass to the process() method.</p>
<p>These entries in this hash may contain simple text or other values, references to lists, others hashes, sub-routines or objects. The Template Toolkit will automatically apply the correct procedure to access these different types when you use the variables in a template.</p>
<p>Here's a more detailed example to look over. Amongst the different template variables we define in $vars, we create a reference to a CGI object and a get_user_projects() sub-routine.</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Template;
    use CGI;
    
    $| = 1;
    print &quot;Content-type: text/html\n\n&quot;;
    
    my $file = 'userinfo.html';
    my $vars = {
        'version'  =&gt; 3.14,
        'days'     =&gt; [ qw( mon tue wed thu fri sat sun ) ],
        'worklist' =&gt; \&amp;get_user_projects,
        'cgi'      =&gt; CGI-&gt;new(),
        'me'       =&gt; {
            'id'     =&gt; 'abw',
            'name'   =&gt; 'Andy Wardley',
        },
    };
    
    sub get_user_projects {
        my $user = shift;
        my @projects = ...   # do something to retrieve data
        return \@projects;
    }
    
    my $template = Template-&gt;new({
        INCLUDE_PATH =&gt; '/home/abw/websrc/src:/home/abw/websrc/lib',
        PRE_PROCESS  =&gt; 'config',
    });
    
    $template-&gt;process($file, $vars)
        || die $template-&gt;error();
</pre>
<p>Here's a sample template file that we might create to build the output for this script.</p>
<p>$src/userinfo.html:</p>

<pre>    [% INCLUDE header
       title = 'Template Toolkit CGI Test'
    %]
    
    &lt;a href=&quot;mailto:[% email %]&quot;&gt;Email [% me.name %]&lt;/a&gt;
    
    &lt;p&gt;This is version [% version %]&lt;/p&gt;
    
    &lt;h3&gt;Projects&lt;/h3&gt;
    &lt;ul&gt;
    [% FOREACH project IN worklist(me.id) %]
       &lt;li&gt; &lt;a href=&quot;[% project.url %]&quot;&gt;[% project.name %]&lt;/a&gt;
    [% END %]
    &lt;/ul&gt;
    
    [% INCLUDE footer %]
</pre>
<p>This example shows how we've separated the Perl implementation (code) from the presentation (HTML). This not only makes them easier to maintain in isolation, but also allows the re-use of existing template elements such as headers and footers, etc. By using template to create the output of your CGI scripts, you can give them the same consistency as your static pages built via ttree or other means.</p>
<p>Furthermore, we can modify our script so that it processes any one of a number of different templates based on some condition. A CGI script to maintain a user database, for example, might process one template to provide an empty form for new users, the same form with some default values set for updating an existing user record, a third template for listing all users in the system, and so on. You can use any Perl functionality you care to write to implement the logic of your application and then choose one or other template to generate the desired output for the application state.</p> <h2>Dynamic Content Generation Via Apache/Mod_Perl Handler</h2>
<p><b>NOTE:</b> the Apache::Template module is available from CPAN and provides a simple and easy to use Apache/mod_perl interface to the Template Toolkit. Although basic, it implements most, if not all of what is described below, and it avoids the need to write your own handler. However, in many cases, you'll want to write your own handler to customise processing for your own need, and this section will show you how to get started.</p>
<p>The Template module can be used from an Apache/mod_perl handler. Here's an example of a typical Apache <i>httpd.conf</i> file:</p>

<pre>    PerlModule CGI;
    PerlModule Template
    PerlModule MyOrg::Apache::User
    
    PerlSetVar websrc_root   /home/abw/websrc
    
    &lt;Location /user/bin&gt;
        SetHandler     perl-script
        PerlHandler    MyOrg::Apache::User
    &lt;/Location&gt;
</pre>
<p>This defines a location called &quot;/user/bin&quot; to which all requests will be forwarded to the handler() method of the &quot;MyOrg::Apache::User&quot; module. That module might look something like this:</p>

<pre>    package MyOrg::Apache::User;
    
    use strict;
    use Apache::Constants qw( :common );
    use Template;
    use CGI;
    
    our $VERSION = 1.59;
    
    sub handler {
        my $r = shift;
        
        my $websrc = $r-&gt;dir_config('websrc_root')
            or return fail($r, SERVER_ERROR,
                           &quot;'websrc_root' not specified&quot;);
                           
        my $template = Template-&gt;new({ 
            INCLUDE_PATH  =&gt; &quot;$websrc/src/user:$websrc/lib&quot;,
            PRE_PROCESS   =&gt; 'config',
            OUTPUT        =&gt; $r,     # direct output to Apache request
        });
        
        my $params = {
            uri     =&gt; $r-&gt;uri,
            cgi     =&gt; CGI-&gt;new,
        };
        
        # use the path_info to determine which template file to process
        my $file = $r-&gt;path_info;
        $file =~ s[^/][];
        
        $r-&gt;content_type('text/html');
        $r-&gt;send_http_header;
            
        $template-&gt;process($file, $params) 
            || return fail($r, SERVER_ERROR, $template-&gt;error());
        
        return OK;
    }
    
    sub fail {
        my ($r, $status, $message) = @_;
        $r-&gt;log_reason($message, $r-&gt;filename);
        return $status;
    }
</pre>
<p>The handler accepts the request and uses it to determine the &quot;websrc_root&quot; value from the config file. This is then used to define an &quot;INCLUDE_PATH&quot; for a new Template object. The URI is extracted from the request and a CGI object is created. These are both defined as template variables.</p>
<p>The name of the template file itself is taken from the &quot;PATH_INFO&quot; element of the request. In this case, it would comprise the part of the URL coming after &quot;/user/bin&quot;, e.g for &quot;/user/bin/edit&quot;, the template file would be &quot;edit&quot; located in &quot;$websrc/src/user&quot;. The headers are sent and the template file is processed. All output is sent directly to the print() method of the Apache request object.</p> <h2>Using Plugins to Extend Functionality</h2>
<p>As we've already shown, it is possible to bind Perl data and functions to template variables when creating dynamic content via a CGI script or Apache/mod_perl process. The Template Toolkit also supports a plugin interface which allows you define such additional data and/or functionality in a separate module and then load and use it as required with the &quot;USE&quot; directive.</p>
<p>The main benefit to this approach is that you can load the extension into any template document, even those that are processed &quot;statically&quot; by &quot;tpage&quot; or &quot;ttree&quot;. You <i>don't</i> need to write a Perl wrapper to explicitly load the module and make it available via the stash.</p>
<p>Let's demonstrate this principle using the &quot;DBI&quot; plugin written by Simon Matthews (available from CPAN). You can create this template in your &quot;src&quot; directory and process it using &quot;ttree&quot; to see the results. Of course, this example relies on the existence of the appropriate SQL database but you should be able to adapt it to your own resources, or at least use it as a demonstrative example of what's possible.</p>

<pre>    [% INCLUDE header
         title = 'User Info'
    %]
    
    [% USE DBI('dbi:mSQL:mydbname') %]
    
    &lt;table border=0 width=&quot;100%&quot;&gt;
      &lt;tr&gt;
        &lt;th&gt;User ID&lt;/th&gt; 
        &lt;th&gt;Name&lt;/th&gt;  
        &lt;th&gt;Email&lt;/th&gt;
      &lt;/tr&gt;
    [% FOREACH user IN DBI.query('SELECT * FROM user ORDER BY id') %]
      &lt;tr&gt;
        &lt;td&gt;[% user.id %]&lt;/td&gt; 
        &lt;td&gt;[% user.name %]&lt;/td&gt; 
        &lt;td&gt;[% user.email %]&lt;/td&gt;
      &lt;/tr&gt;
    [% END %]
    &lt;/table&gt;
    
    [% INCLUDE footer %]
</pre>
<p>A plugin is simply a Perl module in a known location and conforming to a known standard such that the Template Toolkit can find and load it automatically. You can create your own plugin by inheriting from the Template::Plugin module.</p>
<p>Here's an example which defines some data items (&quot;foo&quot; and &quot;people&quot;) and also an object method (&quot;bar&quot;). We'll call the plugin &quot;FooBar&quot; for want of a better name and create it in the &quot;MyOrg::Template::Plugin::FooBar&quot; package. We've added a &quot;MyOrg&quot; to the regular &quot;Template::Plugin::*&quot; package to avoid any conflict with existing plugins.</p>

<pre>    package MyOrg::Template::Plugin::FooBar;
    use base 'Template::Plugin'
    our $VERSION = 1.23;
    
    sub new {
        my ($class, $context, @params) = @_;
        
        bless {
            _CONTEXT =&gt; $context,
            foo      =&gt; 25,
            people   =&gt; [ 'tom', 'dick', 'harry' ],
        }, $class;
    }
    
    sub bar {
        my ($self, @params) = @_;
        # ...do something...    
        return $some_value;
    }
</pre>
<p>The plugin constructor new() receives the class name as the first parameter, as is usual in Perl, followed by a reference to something called a Template::Context object. You don't need to worry too much about this at the moment, other than to know that it's the main processing object for the Template Toolkit. It provides access to the functionality of the processor and some plugins may need to communicate with it. We don't at this stage, but we'll save the reference anyway in the &quot;_CONTEXT&quot; member. The leading underscore is a convention which indicates that this item is private and the Template Toolkit won't attempt to access this member. The other members defined, &quot;foo&quot; and &quot;people&quot; are regular data items which will be made available to templates using this plugin. Following the context reference are passed any additional parameters specified with the USE directive, such as the data source parameter, &quot;dbi:mSQL:mydbname&quot;, that we used in the earlier DBI example.</p>
<p>If you don't or can't install it to the regular place for your Perl modules (perhaps because you don't have the required privileges) then you can set the PERL5LIB environment variable to specify another location. If you're using &quot;ttree&quot; then you can add the following line to your configuration file instead.</p>
<p>$HOME/.ttreerc:</p>

<pre>    perl5lib = /path/to/modules
</pre>
<p>One further configuration item must be added to inform the toolkit of the new package name we have adopted for our plugins:</p>
<p>$HOME/.ttreerc:</p>

<pre>    plugin_base = 'MyOrg::Template::Plugin'
</pre>
<p>If you're writing Perl code to control the Template modules directly, then this value can be passed as a configuration parameter when you create the module.</p>

<pre>    use Template;
    
    my $template = Template-&gt;new({ 
        PLUGIN_BASE =&gt; 'MyOrg::Template::Plugin' 
    });
</pre>
<p>Now we can create a template which uses this plugin:</p>

<pre>    [% INCLUDE header
       title = 'FooBar Plugin Test'
    %]
    
    [% USE FooBar %]
    
    Some values available from this plugin:
      [% FooBar.foo %] [% FooBar.bar %]
      
    The users defined in the 'people' list:
    [% FOREACH uid = FooBar.people %]
      * [% uid %]
    [% END %]
    
    [% INCLUDE footer %]
</pre>
<p>The &quot;foo&quot;, &quot;bar&quot;, and &quot;people&quot; items of the FooBar plugin are automatically resolved to the appropriate data items or method calls on the underlying object.</p>
<p>Using this approach, it is possible to create application functionality in a single module which can then be loaded and used on demand in any template. The simple interface between template directives and plugin objects allows complex, dynamic content to be built from a few simple template documents without knowing anything about the underlying implementation.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2007 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
