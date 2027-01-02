---
title: "CGI::Application(3)"
name: "cgi-application"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application/"
description: "CGI::Application – Framework for building reusable web-applications"
---

<p>CGI::Application – Framework for building reusable web-applications</p> <h2>SYNOPSIS</h2>
<pre><code>  # In "WebApp.pm"...
  package WebApp;
  use base 'CGI::Application';
  # ( setup() can even be skipped for common cases. See docs below. )
  sub setup {
        my $self = shift;
        $self-&gt;start_mode('mode1');
        $self-&gt;mode_param('rm');
        $self-&gt;run_modes(
                'mode1' =&gt; 'do_stuff',
                'mode2' =&gt; 'do_more_stuff',
                'mode3' =&gt; 'do_something_else'
        );
  }
  sub do_stuff { ... }
  sub do_more_stuff { ... }
  sub do_something_else { ... }
  1;
  ### In "webapp.cgi"...
  use WebApp;
  my $webapp = WebApp-&gt;new();
  $webapp-&gt;run();
  ### Or, in a PSGI file, webapp.psgi
  use WebApp;
  WebApp-&gt;psgi_app();</code></pre><h2>INTRODUCTION</h2>
<p>CGI::Application makes it easier to create sophisticated, high-performance, reusable web-based applications. CGI::Application helps makes your web applications easier to design, write, and evolve.</p>
<p>CGI::Application judiciously avoids employing technologies and techniques which would bind a developer to any one set of tools, operating system or web server.</p>
<p>It is lightweight in terms of memory usage, making it suitable for common CGI environments, and a high performance choice in persistent environments like FastCGI or mod_perl.</p>
<p>By adding PLUG-INS as your needs grow, you can add advanced and complex features when you need them.</p>
<p>First released in 2000 and used and expanded by a number of professional website developers, CGI::Application is a stable, reliable choice.</p> <h2>USAGE EXAMPLE</h2>
<p>Imagine you have to write an application to search through a database of widgets. Your application has three screens:</p>

<pre>   1. Search form
   2. List of results
   3. Detail of a single record
</pre>
<p>To write this application using CGI::Application you will create two files:</p>

<pre>   1. WidgetView.pm -- Your &quot;Application Module&quot;
   2. widgetview.cgi -- Your &quot;Instance Script&quot;
</pre>
<p>The Application Module contains all the code specific to your application functionality, and it exists outside of your web server's document root, somewhere in the Perl library search path.</p>
<p>The Instance Script is what is actually called by your web server. It is a very small, simple file which simply creates an instance of your application and calls an inherited method, <b>run()</b>. Following is the entirety of &quot;widgetview.cgi&quot;:</p>

<pre>   #!/usr/bin/perl -w
   use WidgetView;
   my $webapp = WidgetView-&gt;new();
   $webapp-&gt;run();
</pre>
<p>As you can see, widgetview.cgi simply &quot;uses&quot; your Application module (which implements a Perl package called &quot;WidgetView&quot;). Your Application Module, &quot;WidgetView.pm&quot;, is somewhat more lengthy:</p>

<pre>   package WidgetView;
   use base 'CGI::Application';
   use strict;
   # Needed for our database connection
   use CGI::Application::Plugin::DBH;
   sub setup {
        my $self = shift;
        $self-&gt;start_mode('mode1');
        $self-&gt;run_modes(
                'mode1' =&gt; 'showform',
                'mode2' =&gt; 'showlist',
                'mode3' =&gt; 'showdetail'
        );
        # Connect to DBI database, with the same args as DBI-&gt;connect();
     $self-&gt;dbh_config();
   }
   sub teardown {
        my $self = shift;
        # Disconnect when we're done, (Although DBI usually does this automatically)
        $self-&gt;dbh-&gt;disconnect();
   }
   sub showform {
        my $self = shift;
        # Get CGI query object
        my $q = $self-&gt;query();
        my $output = '';
        $output .= $q-&gt;start_html(-title =&gt; 'Widget Search Form');
        $output .= $q-&gt;start_form();
        $output .= $q-&gt;textfield(-name =&gt; 'widgetcode');
        $output .= $q-&gt;hidden(-name =&gt; 'rm', -value =&gt; 'mode2');
        $output .= $q-&gt;submit();
        $output .= $q-&gt;end_form();
        $output .= $q-&gt;end_html();
        return $output;
   }
   sub showlist {
        my $self = shift;
        # Get our database connection
        my $dbh = $self-&gt;dbh();
        # Get CGI query object
        my $q = $self-&gt;query();
        my $widgetcode = $q-&gt;param(&quot;widgetcode&quot;);
        my $output = '';
        $output .= $q-&gt;start_html(-title =&gt; 'List of Matching Widgets');
        ## Do a bunch of stuff to select &quot;widgets&quot; from a DBI-connected
        ## database which match the user-supplied value of &quot;widgetcode&quot;
        ## which has been supplied from the previous HTML form via a
        ## CGI.pm query object.
        ##
        ## Each row will contain a link to a &quot;Widget Detail&quot; which
        ## provides an anchor tag, as follows:
        ##
        ##   &quot;widgetview.cgi?rm=mode3&amp;widgetid=XXX&quot;
        ##
        ##  ...Where &quot;XXX&quot; is a unique value referencing the ID of
        ## the particular &quot;widget&quot; upon which the user has clicked.
        $output .= $q-&gt;end_html();
        return $output;
   }
   sub showdetail {
        my $self = shift;
        # Get our database connection
        my $dbh = $self-&gt;dbh();
        # Get CGI query object
        my $q = $self-&gt;query();
        my $widgetid = $q-&gt;param(&quot;widgetid&quot;);
        my $output = '';
        $output .= $q-&gt;start_html(-title =&gt; 'Widget Detail');
        ## Do a bunch of things to select all the properties of
        ## the particular &quot;widget&quot; upon which the user has
        ## clicked.  The key id value of this widget is provided
        ## via the &quot;widgetid&quot; property, accessed via the CGI.pm
        ## query object.
        $output .= $q-&gt;end_html();
        return $output;
   }
   1;  # Perl requires this at the end of all modules
</pre>
<p>CGI::Application takes care of implementing the <b>new()</b> and the <b>run()</b> methods. Notice that at no point do you call <b>print()</b> to send any output to STDOUT. Instead, all output is returned as a scalar.</p>
<p>CGI::Application's most significant contribution is in managing the application state. Notice that all which is needed to push the application forward is to set the value of a HTML form parameter 'rm' to the value of the &quot;run mode&quot; you wish to handle the form submission. This is the key to CGI::Application.</p> <h2>ABSTRACT</h2>
<p>The guiding philosophy behind CGI::Application is that a web-based application can be organized into a specific set of &quot;Run Modes.&quot; Each Run Mode is roughly analogous to a single screen (a form, some output, etc.). All the Run Modes are managed by a single &quot;Application Module&quot; which is a Perl module. In your web server's document space there is an &quot;Instance Script&quot; which is called by the web server as a CGI (or an Apache::Registry script if you're using Apache + mod_perl).</p>
<p>This methodology is an inversion of the &quot;Embedded&quot; philosophy (ASP, JSP, EmbPerl, Mason, etc.) in which there are &quot;pages&quot; for each state of the application, and the page drives functionality. In CGI::Application, form follows function -- the Application Module drives pages, and the code for a single application is in one place; not spread out over multiple &quot;pages&quot;. If you feel that Embedded architectures are confusing, unorganized, difficult to design and difficult to manage, CGI::Application is the methodology for you!</p>
<p>Apache is NOT a requirement for CGI::Application. Web applications based on CGI::Application will run equally well on NT/IIS or any other CGI-compatible environment. CGI::Application-based projects are, however, ripe for use on Apache/mod_perl servers, as they naturally encourage Good Programming Practices and will often work in persistent environments without modification.</p>
<p>For more information on using CGI::Application with mod_perl, please see our website at http://www.cgi-app.org/, as well as CGI::Application::Plugin::Apache, which integrates with Apache::Request.</p> <h2>DESCRIPTION</h2>
<p>It is intended that your Application Module will be implemented as a sub-class of CGI::Application. This is done simply as follows:</p>

<pre>    package My::App;
    use base 'CGI::Application';
</pre>
<p><b>Notation and Conventions</b></p>
<p>For the purpose of this document, we will refer to the following conventions:</p>

<pre>  WebApp.pm   The Perl module which implements your Application Module class.
  WebApp      Your Application Module class; a sub-class of CGI::Application.
  webapp.cgi  The Instance Script which implements your Application Module.
  $webapp     An instance (object) of your Application Module class.
  $c          Same as $webapp, used in instance methods to pass around the
              current object. (Sometimes referred as &quot;$self&quot; in other code)
</pre> <h3>Instance Script Methods</h3>
<p>By inheriting from CGI::Application you have access to a number of built-in methods. The following are those which are expected to be called from your Instance Script.</p>
<p><i></i><b><i>new()</i></b><i></i></p>
<p>The <b>new()</b> method is the constructor for a CGI::Application. It returns a blessed reference to your Application Module package (class). Optionally, <b>new()</b> may take a set of parameters as key =&gt; value pairs:</p>

<pre>    my $webapp = WebApp-&gt;new(
                TMPL_PATH =&gt; 'App/',
                PARAMS =&gt; {
                        'custom_thing_1' =&gt; 'some val',
                        'another_custom_thing' =&gt; [qw/123 456/]
                }
    );
</pre>
<p>This method may take some specific parameters:</p>
<p><b>TMPL_PATH</b> - This optional parameter defines a path to a directory of templates. This is used by the <b>load_tmpl()</b> method (specified below), and may also be used for the same purpose by other template plugins. This run-time parameter allows you to further encapsulate instantiating templates, providing potential for more re-usability. It can be either a scalar or an array reference of multiple paths.</p>
<p><b>QUERY</b> - This optional parameter allows you to specify an already-created CGI.pm query object. Under normal use, CGI::Application will instantiate its own CGI.pm query object. Under certain conditions, it might be useful to be able to use one which has already been created.</p>
<p><b>PARAMS</b> - This parameter, if used, allows you to set a number of custom parameters at run-time. By passing in different values in different instance scripts which use the same application module you can achieve a higher level of re-usability. For instance, imagine an application module, &quot;Mailform.pm&quot;. The application takes the contents of a HTML form and emails it to a specified recipient. You could have multiple instance scripts throughout your site which all use this &quot;Mailform.pm&quot; module, but which set different recipients or different forms.</p>
<p>One common use of instance scripts is to provide a path to a config file. This design allows you to define project wide configuration objects used by many several instance scripts. There are several plugins which simplify the syntax for this and provide lazy loading. Here's an example using CGI::Application::Plugin::ConfigAuto, which uses Config::Auto to support many configuration file formats.</p>

<pre> my $app = WebApp-&gt;new(PARAMS =&gt; { cfg_file =&gt; 'config.pl' });
 # Later in your app:
 my %cfg = $self-&gt;cfg()
 # or ... $self-&gt;cfg('HTML_ROOT_DIR');
</pre>
<p>See the list of plugins below for more config file integration solutions.</p>
<p><i></i><b><i>run()</i></b><i></i></p>
<p>The <b>run()</b> method is called upon your Application Module object, from your Instance Script. When called, it executes the functionality in your Application Module.</p>

<pre>    my $webapp = WebApp-&gt;new();
    $webapp-&gt;run();
</pre>
<p>This method first determines the application state by looking at the value of the CGI parameter specified by <b>mode_param()</b> (defaults to 'rm' for &quot;Run Mode&quot;), which is expected to contain the name of the mode of operation. If not specified, the state defaults to the value of <b>start_mode()</b>.</p>
<p>Once the mode has been determined, <b>run()</b> looks at the dispatch table stored in <b>run_modes()</b> and finds the function pointer which is keyed from the mode name. If found, the function is called and the data returned is <b>print()</b>'ed to STDOUT and to the browser. If the specified mode is not found in the <b>run_modes()</b> table, <b>run()</b> will <b>croak()</b>.</p> <h3>PSGI support</h3>
<p>CGI::Application offers native PSGI support. The default query object for this is CGI::PSGI, which simply wrappers CGI.pm to provide PSGI support to it.</p>
<p><i></i><b><i>psgi_app()</i></b><i></i></p>

<pre> $psgi_coderef = WebApp-&gt;psgi_app({ ... args to new() ... });
</pre>
<p>The simplest way to create and return a PSGI-compatible coderef. Pass in arguments to a hashref just as would to new. This returns a PSGI-compatible coderef, using CGI:::PSGI as the query object. To use a different query object, construct your own object using &quot;run_as_psgi()&quot;, as shown below.</p>
<p>It's possible that we'll change from CGI::PSGI to a different-but-compatible query object for PSGI support in the future, perhaps if CGI.pm adds native PSGI support.</p>
<p><i></i><b><i>run_as_psgi()</i></b><i></i></p>

<pre> my $psgi_aref = $webapp-&gt;run_as_psgi;
</pre>
<p>Just like &quot;run&quot;, but prints no output and returns the data structure required by the PSGI specification. Use this if you want to run the application on top of a PSGI-compatible handler, such as Plack provides.</p>
<p>If you are just getting started, just use &quot;run()&quot;. It's easy to switch to using &quot;run_as_psgi&quot; later.</p>
<p>Why use &quot;run_as_psgi()&quot;? There are already solutions to run CGI::Application-based projects on several web servers with dozens of plugins. Running as a PSGI-compatible application provides the ability to run on additional PSGI-compatible servers, as well as providing access to all of the &quot;Middleware&quot; solutions available through the Plack project.</p>
<p>The structure returned is an arrayref, containing the status code, an arrayref of header key/values and an arrayref containing the body.</p>

<pre> [ 200, [ 'Content-Type' =&gt; 'text/html' ], [ $body ] ]
</pre>
<p>By default the body is a single scalar, but plugins may modify this to return other value PSGI values. See &quot;The Response&quot; in PSGI for details about the response format.</p>
<p>Note that calling &quot;run_as_psgi&quot; only handles the <i>output</i> portion of the PSGI spec. to handle the input, you need to use a CGI.pm-like query object that is PSGI-compliant, such as CGI::PSGI. This query object must provide psgi_header and psgi_redirect methods.</p>
<p>The final result might look like this:</p>

<pre>    use WebApp;
    use CGI::PSGI;
    my $handler = sub {
        my $env = shift;
        my $webapp = WebApp-&gt;new({ QUERY =&gt; CGI::PSGI-&gt;new($env) });
        $webapp-&gt;run_as_psgi;
    };
</pre> <h3>Additional PSGI Return Values</h3>
<p>The PSGI Specification allows for returning a file handle or a subroutine reference instead of byte strings. In PSGI mode this is supported directly by CGI::Application. Have your run mode return a file handle or compatible subref as follows:</p>

<pre>        sub returning_a_file_handle {
            my $self = shift;
            $self-&gt;header_props(-type =&gt; 'text/plain');
        open my $fh, &quot;&lt;&quot;, 'test_file.txt' or die &quot;OOPS! $!&quot;;
            return $fh;
        }
    sub returning_a_subref {
        my $self = shift;
        $self-&gt;header_props(-type =&gt; 'text/plain');
        return sub {
           my $writer = shift;
           foreach my $i (1..10) {
               #sleep 1;
               $writer-&gt;write(&quot;check $i: &quot; . time . &quot;\n&quot;);
                }
        };
    }
</pre> <h3>Methods to possibly override</h3>
<p>CGI::Application implements some methods which are expected to be overridden by implementing them in your sub-class module. These methods are as follows:</p>
<p><i></i><b><i>setup()</i></b><i></i></p>
<p>This method is called by the inherited <b>new()</b> constructor method. The <b>setup()</b> method should be used to define the following property/methods:</p>

<pre>    mode_param() - set the name of the run mode CGI param.
    start_mode() - text scalar containing the default run mode.
    error_mode() - text scalar containing the error mode.
    run_modes() - hash table containing mode =&gt; function mappings.
    tmpl_path() - text scalar or array reference containing path(s) to template files.
</pre>
<p>Your <b>setup()</b> method may call any of the instance methods of your application. This function is a good place to define properties specific to your application via the $webapp-&gt;<b>param()</b> method.</p>
<p>Your <b>setup()</b> method might be implemented something like this:</p>

<pre>        sub setup {
                my $self = shift;
                $self-&gt;tmpl_path('/path/to/my/templates/');
                $self-&gt;start_mode('putform');
                $self-&gt;error_mode('my_error_rm');
                $self-&gt;run_modes({
                        'putform'  =&gt; 'my_putform_func',
                        'postdata' =&gt; 'my_data_func'
                });
                $self-&gt;param('myprop1');
                $self-&gt;param('myprop2', 'prop2value');
                $self-&gt;param('myprop3', ['p3v1', 'p3v2', 'p3v3']);
        }
</pre>
<p>However, often times all that needs to be in <b>setup()</b> is defining your run modes and your start mode. CGI::Application::Plugin::AutoRunmode allows you to do this with a simple syntax, using run mode attributes:</p>

<pre> use CGI::Application::Plugin::AutoRunmode;
 sub show_first : StartRunmode { ... };
 sub do_next : Runmode { ... }
</pre>
<p><i></i><b><i>teardown()</i></b><i></i></p>
<p>If implemented, this method is called automatically after your application runs. It can be used to clean up after your operations. A typical use of the <b>teardown()</b> function is to disconnect a database connection which was established in the <b>setup()</b> function. You could also use the <b>teardown()</b> method to store state information about the application to the server.</p>
<p><i></i><b><i>cgiapp_init()</i></b><i></i></p>
<p>If implemented, this method is called automatically right before the <b>setup()</b> method is called. This method provides an optional initialization hook, which improves the object-oriented characteristics of CGI::Application. The <b>cgiapp_init()</b> method receives, as its parameters, all the arguments which were sent to the <b>new()</b> method.</p>
<p>An example of the benefits provided by utilizing this hook is creating a custom &quot;application super-class&quot; from which all your web applications would inherit, instead of CGI::Application.</p>
<p>Consider the following:</p>

<pre>  # In MySuperclass.pm:
  package MySuperclass;
  use base 'CGI::Application';
  sub cgiapp_init {
        my $self = shift;
        # Perform some project-specific init behavior
        # such as to load settings from a database or file.
  }
  # In MyApplication.pm:
  package MyApplication;
  use base 'MySuperclass';
  sub setup { ... }
  sub teardown { ... }
  # The rest of your CGI::Application-based follows...
</pre>
<p>By using CGI::Application and the <b>cgiapp_init()</b> method as illustrated, a suite of applications could be designed to share certain characteristics. This has the potential for much cleaner code built on object-oriented inheritance.</p>
<p><i></i><b><i>cgiapp_prerun()</i></b><i></i></p>
<p>If implemented, this method is called automatically right before the selected run mode method is called. This method provides an optional pre-runmode hook, which permits functionality to be added at the point right before the run mode method is called. To further leverage this hook, the value of the run mode is passed into <b>cgiapp_prerun()</b>.</p>
<p>Another benefit provided by utilizing this hook is creating a custom &quot;application super-class&quot; from which all your web applications would inherit, instead of CGI::Application.</p>
<p>Consider the following:</p>

<pre>  # In MySuperclass.pm:
  package MySuperclass;
  use base 'CGI::Application';
  sub cgiapp_prerun {
        my $self = shift;
        # Perform some project-specific init behavior
        # such as to implement run mode specific
        # authorization functions.
  }
  # In MyApplication.pm:
  package MyApplication;
  use base 'MySuperclass';
  sub setup { ... }
  sub teardown { ... }
  # The rest of your CGI::Application-based follows...
</pre>
<p>By using CGI::Application and the <b>cgiapp_prerun()</b> method as illustrated, a suite of applications could be designed to share certain characteristics. This has the potential for much cleaner code built on object-oriented inheritance.</p>
<p>It is also possible, within your <b>cgiapp_prerun()</b> method, to change the run mode of your application. This can be done via the <b>prerun_mode()</b> method, which is discussed elsewhere in this POD.</p>
<p><i></i><b><i>cgiapp_postrun()</i></b><i></i></p>
<p>If implemented, this hook will be called after the run mode method has returned its output, but before HTTP headers are generated. This will give you an opportunity to modify the body and headers before they are returned to the web browser.</p>
<p>A typical use for this hook is pipelining the output of a CGI-Application through a series of &quot;filter&quot; processors. For example:</p>

<pre>  * You want to enclose the output of all your CGI-Applications in
    an HTML table in a larger page.
  * Your run modes return structured data (such as XML), which you
    want to transform using a standard mechanism (such as XSLT).
  * You want to post-process CGI-App output through another system,
    such as HTML::Mason.
  * You want to modify HTTP headers in a particular way across all
    run modes, based on particular criteria.
</pre>
<p>The <b>cgiapp_postrun()</b> hook receives a reference to the output from your run mode method, in addition to the CGI-App object. A typical <b>cgiapp_postrun()</b> method might be implemented as follows:</p>

<pre>  sub cgiapp_postrun {
    my $self = shift;
    my $output_ref = shift;
    # Enclose output HTML table
    my $new_output = &quot;&lt;table border=1&gt;&quot;;
    $new_output .= &quot;&lt;tr&gt;&lt;td&gt; Hello, World! &lt;/td&gt;&lt;/tr&gt;&quot;;
    $new_output .= &quot;&lt;tr&gt;&lt;td&gt;&quot;. $$output_ref .&quot;&lt;/td&gt;&lt;/tr&gt;&quot;;
    $new_output .= &quot;&lt;/table&gt;&quot;;
    # Replace old output with new output
    $$output_ref = $new_output;
  }
</pre>
<p>Obviously, with access to the CGI-App object you have full access to use all the methods normally available in a run mode. You could, for example, use &quot;load_tmpl()&quot; to replace the static HTML in this example with HTML::Template. You could change the HTTP headers (via &quot;header_type()&quot; and &quot;header_props()&quot; methods) to set up a redirect. You could also use the objects properties to apply changes only under certain circumstance, such as a in only certain run modes, and when a &quot;param()&quot; is a particular value.</p>
<p><i></i><b><i>cgiapp_get_query()</i></b><i></i></p>

<pre> my $q = $webapp-&gt;cgiapp_get_query;
</pre>
<p>Override this method to retrieve the query object if you wish to use a different query interface instead of CGI.pm.</p>
<p>CGI.pm is only loaded if it is used on a given request.</p>
<p>If you can use an alternative to CGI.pm, it needs to have some compatibility with the CGI.pm API. For normal use, just having a compatible &quot;param&quot; method should be sufficient.</p>
<p>If you use the &quot;path_info&quot; option to the <b>mode_param()</b> method, then we will call the &quot;path_info()&quot; method on the query object.</p>
<p>If you use the &quot;Dump&quot; method in CGI::Application, we will call the &quot;Dump&quot; and &quot;escapeHTML&quot; methods on the query object.</p> <h3>Essential Application Methods</h3>
<p>The following methods are inherited from CGI::Application, and are available to be called by your application within your Application Module. They are called essential because you will use all are most of them to get any application up and running. These functions are listed in alphabetical order.</p>
<p><i></i><b><i>load_tmpl()</i></b><i></i></p>

<pre>    my $tmpl_obj = $webapp-&gt;load_tmpl;
    my $tmpl_obj = $webapp-&gt;load_tmpl('some.html');
    my $tmpl_obj = $webapp-&gt;load_tmpl( \$template_content );
    my $tmpl_obj = $webapp-&gt;load_tmpl( FILEHANDLE );
</pre>
<p>This method takes the name of a template file, a reference to template data or a FILEHANDLE and returns an HTML::Template object. If the filename is undefined or missing, CGI::Application will default to trying to use the current run mode name, plus the extension &quot;.html&quot;.</p>
<p>If you use the default template naming system, you should also use CGI::Application::Plugin::Forward, which simply helps to keep the current name accurate when you pass control from one run mode to another.</p>
<p>( For integration with other template systems and automated template names, see &quot;Alternatives to <b>load_tmpl()</b> below. )</p>
<p>When you pass in a filename, the HTML::Template-&gt;<b>new_file()</b> constructor is used for create the object. When you pass in a reference to the template content, the HTML::Template-&gt;<b>new_scalar_ref()</b> constructor is used and when you pass in a filehandle, the HTML::Template-&gt;<b>new_filehandle()</b> constructor is used.</p>
<p>Refer to HTML::Template for specific usage of HTML::Template.</p>
<p>If <b>tmpl_path()</b> has been specified, <b>load_tmpl()</b> will set the HTML::Template &quot;path&quot; option to the path(s) provided. This further assists in encapsulating template usage.</p>
<p>The <b>load_tmpl()</b> method will pass any extra parameters sent to it directly to HTML::Template-&gt;<b>new_file()</b> (or <b>new_scalar_ref()</b> or <b>new_filehandle()</b>). This will allow the HTML::Template object to be further customized:</p>

<pre>    my $tmpl_obj = $webapp-&gt;load_tmpl('some_other.html',
         die_on_bad_params =&gt; 0,
         cache =&gt; 1
    );
</pre>
<p>Note that if you want to pass extra arguments but use the default template name, you still need to provide a name of &quot;undef&quot;:</p>

<pre>    my $tmpl_obj = $webapp-&gt;load_tmpl(undef,
         die_on_bad_params =&gt; 0,
         cache =&gt; 1
    );
</pre>
<p><b>Alternatives to </b><b>load_tmpl()</b><b></b></p>
<p>If your application requires more specialized behavior than this, you can always replace it by overriding <b>load_tmpl()</b> by implementing your own <b>load_tmpl()</b> in your CGI::Application sub-class application module.</p>
<p>First, you may want to check out the template related plugins.</p>
<p>CGI::Application::Plugin::TT focuses just on Template Toolkit integration, and features pre-and-post features, singleton support and more.</p>
<p>CGI::Application::Plugin::Stream can help if you want to return a stream and not a file. It features a simple syntax and MIME-type detection.</p>
<p><b>specifying the template class with </b><b>html_tmpl_class()</b><b></b></p>
<p>You may specify an API-compatible alternative to HTML::Template by setting a new &quot;html_tmpl_class()&quot;:</p>

<pre>  $self-&gt;html_tmpl_class('HTML::Template::Dumper');
</pre>
<p>The default is &quot;HTML::Template&quot;. The alternate class should provide at least the following parts of the HTML::Template API:</p>

<pre> $t = $class-&gt;new( scalarref =&gt; ... );  # If you use scalarref templates
 $t = $class-&gt;new( filehandle =&gt; ... ); # If you use filehandle templates
 $t = $class-&gt;new( filename =&gt; ... );
 $t-&gt;param(...);
</pre>
<p>Here's an example case allowing you to precisely test what's sent to your templates:</p>

<pre>    $ENV{CGI_APP_RETURN_ONLY} = 1;
    my $webapp = WebApp-&gt;new;
       $webapp-&gt;html_tmpl_class('HTML::Template::Dumper');
    my $out_str = $webapp-&gt;run;
    my $tmpl_href = eval &quot;$out_str&quot;;
    # Now Precisely test what would be set to the template
    is ($tmpl_href-&gt;{pet_name}, 'Daisy', &quot;Daisy is sent template&quot;);
</pre>
<p>This is a powerful technique because HTML::Template::Dumper loads and considers the template file that would actually be used. If the 'pet_name' token was missing in the template, the above test would fail. So, you are testing both your code and your templates in a much more precise way than using simple regular expressions to see if the string &quot;Daisy&quot; appeared somewhere on the page.</p>
<p><b>The </b><b>load_tmpl()</b><b> callback</b></p>
<p>Plugin authors will be interested to know that you can register a callback that will be executed just before <b>load_tmpl()</b> returns:</p>

<pre>  $self-&gt;add_callback('load_tmpl',\&amp;your_method);
</pre>
<p>When &quot;your_method()&quot; is executed, it will be passed three arguments:</p>

<pre> 1. A hash reference of the extra params passed into C&lt;load_tmpl&gt;
 2. Followed by a hash reference to template parameters.
    With both of these, you can modify them by reference to affect
    values that are actually passed to the new() and param() methods of the
    template object.
 3. The name of the template file.
</pre>
<p>Here's an example stub for a <b>load_tmpl()</b> callback:</p>

<pre>    sub my_load_tmpl_callback {
        my ($c, $ht_params, $tmpl_params, $tmpl_file) = @_
        # modify $ht_params or $tmpl_params by reference...
    }
</pre>
<p><i></i><b><i>param()</i></b><i></i></p>

<pre>    $webapp-&gt;param('pname', $somevalue);
</pre>
<p>The <b>param()</b> method provides a facility through which you may set application instance properties which are accessible throughout your application.</p>
<p>The <b>param()</b> method may be used in two basic ways. First, you may use it to get or set the value of a parameter:</p>

<pre>    $webapp-&gt;param('scalar_param', '123');
    my $scalar_param_values = $webapp-&gt;param('some_param');
</pre>
<p>Second, when called in the context of an array, with no parameter name specified, <b>param()</b> returns an array containing all the parameters which currently exist:</p>

<pre>    my @all_params = $webapp-&gt;param();
</pre>
<p>The <b>param()</b> method also allows you to set a bunch of parameters at once by passing in a hash (or hashref):</p>

<pre>    $webapp-&gt;param(
        'key1' =&gt; 'val1',
        'key2' =&gt; 'val2',
        'key3' =&gt; 'val3',
    );
</pre>
<p>The <b>param()</b> method enables a very valuable system for customizing your applications on a per-instance basis. One Application Module might be instantiated by different Instance Scripts. Each Instance Script might set different values for a set of parameters. This allows similar applications to share a common code-base, but behave differently. For example, imagine a mail form application with a single Application Module, but multiple Instance Scripts. Each Instance Script might specify a different recipient. Another example would be a web bulletin boards system. There could be multiple boards, each with a different topic and set of administrators.</p>
<p>The <b>new()</b> method provides a shortcut for specifying a number of run-time parameters at once. Internally, CGI::Application calls the <b>param()</b> method to set these properties. The <b>param()</b> method is a powerful tool for greatly increasing your application's re-usability.</p>
<p><i></i><b><i>query()</i></b><i></i></p>

<pre>    my $q = $webapp-&gt;query();
    my $remote_user = $q-&gt;remote_user();
</pre>
<p>This method retrieves the CGI.pm query object which has been created by instantiating your Application Module. For details on usage of this query object, refer to CGI. CGI::Application is built on the CGI module. Generally speaking, you will want to become very familiar with CGI.pm, as you will use the query object whenever you want to interact with form data.</p>
<p>When the <b>new()</b> method is called, a CGI query object is automatically created. If, for some reason, you want to use your own CGI query object, the <b>new()</b> method supports passing in your existing query object on construction using the QUERY attribute.</p>
<p>There are a few rare situations where you want your own query object to be used after your Application Module has already been constructed. In that case you can pass it to c&lt;<b>query()</b>&gt; like this:</p>

<pre>    $webapp-&gt;query($new_query_object);
    my $q = $webapp-&gt;query(); # now uses $new_query_object
</pre>
<p><i></i><b><i>run_modes()</i></b><i></i></p>

<pre>    # The common usage: an arrayref of run mode names that exactly match subroutine names
    $webapp-&gt;run_modes([qw/
        form_display
        form_process
    /]);
   # With a hashref, use a different name or a code ref
   $webapp-&gt;run_modes(
           'mode1' =&gt; 'some_sub_by_name',
           'mode2' =&gt; \&amp;some_other_sub_by_ref
    );
</pre>
<p>This accessor/mutator specifies the dispatch table for the application states, using the syntax examples above. It returns the dispatch table as a hash.</p>
<p>The <b>run_modes()</b> method may be called more than once. Additional values passed into <b>run_modes()</b> will be added to the run modes table. In the case that an existing run mode is re-defined, the new value will override the existing value. This behavior might be useful for applications which are created via inheritance from another application, or some advanced application which modifies its own capabilities based on user input.</p>
<p>The <b>run()</b> method uses the data in this table to send the application to the correct function as determined by reading the CGI parameter specified by <b>mode_param()</b> (defaults to 'rm' for &quot;Run Mode&quot;). These functions are referred to as &quot;run mode methods&quot;.</p>
<p>The hash table set by this method is expected to contain the mode name as a key. The value should be either a hard reference (a subref) to the run mode method which you want to be called when the application enters the specified run mode, or the name of the run mode method to be called:</p>

<pre>    'mode_name_by_ref'  =&gt; \&amp;mode_function
    'mode_name_by_name' =&gt; 'mode_function'
</pre>
<p>The run mode method specified is expected to return a block of text (e.g.: HTML) which will eventually be sent back to the web browser. The run mode method may return its block of text as a scalar or a scalar-ref.</p>
<p>An advantage of specifying your run mode methods by name instead of by reference is that you can more easily create derivative applications using inheritance. For instance, if you have a new application which is exactly the same as an existing application with the exception of one run mode, you could simply inherit from that other application and override the run mode method which is different. If you specified your run mode method by reference, your child class would still use the function from the parent class.</p>
<p>An advantage of specifying your run mode methods by reference instead of by name is performance. Dereferencing a subref is faster than <b>eval()</b>-ing a code block. If run-time performance is a critical issue, specify your run mode methods by reference and not by name. The speed differences are generally small, however, so specifying by name is preferred.</p>
<p>Specifying the run modes by array reference:</p>

<pre>    $webapp-&gt;run_modes([ 'mode1', 'mode2', 'mode3' ]);
</pre>
<p>This is the same as using a hash, with keys equal to values</p>

<pre>    $webapp-&gt;run_modes(
        'mode1' =&gt; 'mode1',
        'mode2' =&gt; 'mode2',
        'mode3' =&gt; 'mode3'
    );
</pre>
<p>Often, it makes good organizational sense to have your run modes map to methods of the same name. The array-ref interface provides a shortcut to that behavior while reducing verbosity of your code.</p>
<p>Note that another importance of specifying your run modes in either a hash or array-ref is to assure that only those Perl methods which are specifically designated may be called via your application. Application environments which don't specify allowed methods and disallow all others are insecure, potentially opening the door to allowing execution of arbitrary code. CGI::Application maintains a strict &quot;default-deny&quot; stance on all method invocation, thereby allowing secure applications to be built upon it.</p>
<p><b>IMPORTANT NOTE ABOUT RUN MODE METHODS</b></p>
<p>Your application should *NEVER* <b>print()</b> to STDOUT. Using <b>print()</b> to send output to STDOUT (including HTTP headers) is exclusively the domain of the inherited <b>run()</b> method. Breaking this rule is a common source of errors. If your program is erroneously sending content before your HTTP header, you are probably breaking this rule.</p>
<p><b>THE RUN MODE OF LAST RESORT: &quot;AUTOLOAD&quot;</b></p>
<p>If CGI::Application is asked to go to a run mode which doesn't exist it will usually <b>croak()</b> with errors. If this is not your desired behavior, it is possible to catch this exception by implementing a run mode with the reserved name &quot;AUTOLOAD&quot;:</p>

<pre>  $self-&gt;run_modes(
        &quot;AUTOLOAD&quot; =&gt; \&amp;catch_my_exception
  );
</pre>
<p>Before CGI::Application calls <b>croak()</b> it will check for the existence of a run mode called &quot;AUTOLOAD&quot;. If specified, this run mode will in invoked just like a regular run mode, with one exception: It will receive, as an argument, the name of the run mode which invoked it:</p>

<pre>  sub catch_my_exception {
        my $self = shift;
        my $intended_runmode = shift;
        my $output = &quot;Looking for '$intended_runmode', but found 'AUTOLOAD' instead&quot;;
        return $output;
  }
</pre>
<p>This functionality could be used for a simple human-readable error screen, or for more sophisticated application behaviors.</p>
<p><i></i><b><i>start_mode()</i></b><i></i></p>

<pre>    $webapp-&gt;start_mode('mode1');
</pre>
<p>The start_mode contains the name of the mode as specified in the <b>run_modes()</b> table. Default mode is &quot;start&quot;. The mode key specified here will be used whenever the value of the CGI form parameter specified by <b>mode_param()</b> is not defined. Generally, this is the first time your application is executed.</p>
<p><i></i><b><i>tmpl_path()</i></b><i></i></p>

<pre>    $webapp-&gt;tmpl_path('/path/to/some/templates/');
</pre>
<p>This access/mutator method sets the file path to the directory (or directories) where the templates are stored. It is used by <b>load_tmpl()</b> to find the template files, using HTML::Template's &quot;path&quot; option. To set the path you can either pass in a text scalar or an array reference of multiple paths.</p> <h3>More Application Methods</h3>
<p>You can skip this section if you are just getting started.</p>
<p>The following additional methods are inherited from CGI::Application, and are available to be called by your application within your Application Module. These functions are listed in alphabetical order.</p>
<p><i></i><b><i>delete()</i></b><i></i></p>

<pre>    $webapp-&gt;delete('my_param');
</pre>
<p>The <b>delete()</b> method is used to delete a parameter that was previously stored inside of your application either by using the PARAMS hash that was passed in your call to <b>new()</b> or by a call to the <b>param()</b> method. This is similar to the <b>delete()</b> method of CGI.pm. It is useful if your application makes decisions based on the existence of certain params that may have been removed in previous sections of your app or simply to clean-up your <b>param()</b>s.</p>
<p><i></i><b><i>dump()</i></b><i></i></p>

<pre>    print STDERR $webapp-&gt;dump();
</pre>
<p>The <b>dump()</b> method is a debugging function which will return a chunk of text which contains all the environment and web form data of the request, formatted nicely for human readability. Useful for outputting to STDERR.</p>
<p><i></i><b><i>dump_html()</i></b><i></i></p>

<pre>    my $output = $webapp-&gt;dump_html();
</pre>
<p>The <b>dump_html()</b> method is a debugging function which will return a chunk of text which contains all the environment and web form data of the request, formatted nicely for human readability via a web browser. Useful for outputting to a browser. Please consider the security implications of using this in production code.</p>
<p><i></i><b><i>error_mode()</i></b><i></i></p>

<pre>    $webapp-&gt;error_mode('my_error_rm');
</pre>
<p>If the runmode dies for whatever reason, &quot;run() will&quot; see if you have set a value for &quot;error_mode()&quot;. If you have, &quot;run()&quot; will call that method as a run mode, passing $@ as the only parameter.</p>
<p>Plugins authors will be interested to know that just before &quot;error_mode()&quot; is called, the &quot;error&quot; hook will be executed, with the error message passed in as the only parameter.</p>
<p>No &quot;error_mode&quot; is defined by default. The death of your &quot;error_mode()&quot; run mode is not trapped, so you can also use it to die in your own special way.</p>
<p>For a complete integrated logging solution, check out CGI::Application::Plugin::LogDispatch.</p>
<p><i></i><b><i>get_current_runmode()</i></b><i></i></p>

<pre>    $webapp-&gt;get_current_runmode();
</pre>
<p>The &quot;get_current_runmode()&quot; method will return a text scalar containing the name of the run mode which is currently being executed. If the run mode has not yet been determined, such as during <b>setup()</b>, this method will return undef.</p>
<p><i></i><b><i>header_add()</i></b><i></i></p>

<pre>    # add or replace the 'type' header
    $webapp-&gt;header_add( -type =&gt; 'image/png' );
    - or -
    # add an additional cookie
    $webapp-&gt;header_add(-cookie=&gt;[$extra_cookie]);
</pre>
<p>The &quot;header_add()&quot; method is used to add one or more headers to the outgoing response headers. The parameters will eventually be passed on to the CGI.pm <b>header()</b> method, so refer to the CGI docs for exact usage details.</p>
<p>Unlike calling &quot;header_props()&quot;, &quot;header_add()&quot; will preserve any existing headers. If a scalar value is passed to &quot;header_add()&quot; it will replace the existing value for that key.</p>
<p>If an array reference is passed as a value to &quot;header_add()&quot;, values in that array ref will be appended to any existing values for that key. This is primarily useful for setting an additional cookie after one has already been set.</p>
<p><i></i><b><i>header_props()</i></b><i></i></p>

<pre>    # Set a complete set of headers
    %set_headers = $webapp-&gt;header_props(-type=&gt;'image/gif',-expires=&gt;'+3d');
    # clobber / reset all headers
    %set_headers = $webapp-&gt;header_props({});
    # Just retrieve the headers
    %set_headers = $webapp-&gt;header_props();
</pre>
<p>The &quot;header_props()&quot; method expects a hash of CGI.pm-compatible HTTP header properties. These properties will be passed directly to the &quot;header()&quot; or &quot;redirect()&quot; methods of the <b>query()</b> object. Refer to the docs of your query object for details. (Be default, it's CGI.pm).</p>
<p>Calling header_props with an empty hashref clobber any existing headers that have previously set.</p>
<p>&quot;header_props()&quot; returns a hash of all the headers that have currently been set. It can be called with no arguments just to get the hash current headers back.</p>
<p>To add additional headers later without clobbering the old ones, see &quot;header_add()&quot;.</p>
<p><b>IMPORTANT NOTE REGARDING HTTP HEADERS</b></p>
<p>It is through the &quot;header_props()&quot; and &quot;header_add()&quot; method that you may modify the outgoing HTTP headers. This is necessary when you want to set a cookie, set the mime type to something other than &quot;text/html&quot;, or perform a redirect. The <b>header_props()</b> method works in conjunction with the <b>header_type()</b> method. The value contained in <b>header_type()</b> determines if we use <b>CGI::header()</b> or <b>CGI::redirect()</b>. The content of <b>header_props()</b> is passed as an argument to whichever CGI.pm function is called.</p>
<p>Understanding this relationship is important if you wish to manipulate the HTTP header properly.</p>
<p><i></i><b><i>header_type()</i></b><i></i></p>

<pre>    $webapp-&gt;header_type('redirect');
    $webapp-&gt;header_type('none');
</pre>
<p>This method used to declare that you are setting a redirection header, or that you want no header to be returned by the framework.</p>
<p>The value of 'header' is almost never used, as it is the default.</p>
<p><b>Example of redirecting</b>:</p>

<pre>  sub some_redirect_mode {
    my $self = shift;
    # do stuff here....
    $self-&gt;header_type('redirect');
    $self-&gt;header_props(-url=&gt;  &quot;http://site/path/doc.html&quot; );
  }
</pre>
<p>To simplify that further, use CGI::Application::Plugin::Redirect:</p>

<pre>    return $self-&gt;redirect('http://www.example.com/');
</pre>
<p>Setting the header to 'none' may be useful if you are streaming content. In other contexts, it may be more useful to set &quot;$ENV{CGI_APP_RETURN_ONLY} = 1;&quot;, which suppresses all printing, including headers, and returns the output instead.</p>
<p>That's commonly used for testing, or when using CGI::Application as a controller for a cron script!</p>
<p><i></i><b><i>mode_param()</i></b><i></i></p>

<pre> # Name the CGI form parameter that contains the run mode name.
 # This is the default behavior, and is often sufficient.
 $webapp-&gt;mode_param('rm');
 # Set the run mode name directly from a code ref
 $webapp-&gt;mode_param(\&amp;some_method);
 # Alternate interface, which allows you to set the run
 # mode name directly from $ENV{PATH_INFO}.
 $webapp-&gt;mode_param(
        path_info=&gt; 1,
        param =&gt;'rm'
 );
</pre>
<p>This accessor/mutator method is generally called in the <b>setup()</b> method. It is used to help determine the run mode to call. There are three options for calling it.</p>

<pre> $webapp-&gt;mode_param('rm');
</pre>
<p>Here, a CGI form parameter is named that will contain the name of the run mode to use. This is the default behavior, with 'rm' being the parameter named used.</p>

<pre> $webapp-&gt;mode_param(\&amp;some_method);
</pre>
<p>Here a code reference is provided. It will return the name of the run mode to use directly. Example:</p>

<pre> sub some_method {
   my $self = shift;
   return 'run_mode_x';
 }
</pre>
<p>This would allow you to programmatically set the run mode based on arbitrary logic.</p>

<pre> $webapp-&gt;mode_param(
        path_info=&gt; 1,
        param =&gt;'rm'
 );
</pre>
<p>This syntax allows you to easily set the run mode from $ENV{PATH_INFO}. It will try to set the run mode from the first part of $ENV{PATH_INFO} (before the first &quot;/&quot;). To specify that you would rather get the run mode name from the 2nd part of $ENV{PATH_INFO}:</p>

<pre> $webapp-&gt;mode_param( path_info=&gt; 2 );
</pre>
<p>This also demonstrates that you don't need to pass in the &quot;param&quot; hash key. It will still default to &quot;rm&quot;.</p>
<p>You can also set &quot;path_info&quot; to a negative value. This works just like a negative list index: if it is -1 the run mode name will be taken from the last part of $ENV{PATH_INFO}, if it is -2, the one before that, and so on.</p>
<p>If no run mode is found in $ENV{PATH_INFO}, it will fall back to looking in the value of a the CGI form field defined with 'param', as described above. This allows you to use the convenient $ENV{PATH_INFO} trick most of the time, but also supports the edge cases, such as when you don't know what the run mode will be ahead of time and want to define it with JavaScript.</p>
<p><b>More about </b><b>$ENV</b><b>{PATH_INFO}</b>.</p>
<p>Using $ENV{PATH_INFO} to name your run mode creates a clean separation between the form variables you submit and how you determine the processing run mode. It also creates URLs that are more search engine friendly. Let's look at an example form submission using this syntax:</p>

<pre>        &lt;form action=&quot;/cgi-bin/instance.cgi/edit_form&quot; method=post&gt;
                &lt;input type=&quot;hidden&quot; name=&quot;breed_id&quot; value=&quot;4&quot;&gt;
</pre>
<p>Here the run mode would be set to &quot;edit_form&quot;. Here's another example with a query string:</p>

<pre>        /cgi-bin/instance.cgi/edit_form?breed_id=2
</pre>
<p>This demonstrates that you can use $ENV{PATH_INFO} and a query string together without problems. $ENV{PATH_INFO} is defined as part of the CGI specification should be supported by any web server that supports CGI scripts.</p>
<p><i></i><b><i>prerun_mode()</i></b><i></i></p>

<pre>    $webapp-&gt;prerun_mode('new_run_mode');
</pre>
<p>The <b>prerun_mode()</b> method is an accessor/mutator which can be used within your <b>cgiapp_prerun()</b> method to change the run mode which is about to be executed. For example, consider:</p>

<pre>  # In WebApp.pm:
  package WebApp;
  use base 'CGI::Application';
  sub cgiapp_prerun {
        my $self = shift;
        # Get the web user name, if any
        my $q = $self-&gt;query();
        my $user = $q-&gt;remote_user();
        # Redirect to login, if necessary
        unless ($user) {
                $self-&gt;prerun_mode('login');
        }
  }
</pre>
<p>In this example, the web user will be forced into the &quot;login&quot; run mode unless they have already logged in. The <b>prerun_mode()</b> method permits a scalar text string to be set which overrides whatever the run mode would otherwise be.</p>
<p>The use of <b>prerun_mode()</b> within <b>cgiapp_prerun()</b> differs from setting <b>mode_param()</b> to use a call-back via subroutine reference. It differs because <b>cgiapp_prerun()</b> allows you to selectively set the run mode based on some logic in your <b>cgiapp_prerun()</b> method. The call-back facility of <b>mode_param()</b> forces you to entirely replace CGI::Application's mechanism for determining the run mode with your own method. The <b>prerun_mode()</b> method should be used in cases where you want to use CGI::Application's normal run mode switching facility, but you want to make selective changes to the mode under specific conditions.</p>
<p><b>Note:</b> The <b>prerun_mode()</b> method may ONLY be called in the context of a <b>cgiapp_prerun()</b> method. Your application will <b>die()</b> if you call <b>prerun_mode()</b> elsewhere, such as in <b>setup()</b> or a run mode method.</p> <h3>Dispatching Clean URIs to run modes</h3>
<p>Modern web frameworks dispense with cruft in URIs, providing in clean URIs instead. Instead of:</p>

<pre> /cgi-bin/item.cgi?rm=view&amp;id=15
</pre>
<p>A clean URI to describe the same resource might be:</p>

<pre> /item/15/view
</pre>
<p>The process of mapping these URIs to run modes is called dispatching and is handled by CGI::Application::Dispatch. Dispatching is not required and is a layer you can fairly easily add to an application later.</p> <h3>Offline website development</h3>
<p>You can work on your CGI::Application project on your desktop or laptop without installing a full-featured web-server like Apache. Instead, install CGI::Application::Server from CPAN. After a few minutes of setup, you'll have your own private application server up and running.</p> <h3>Automated Testing</h3>
<p>Test::WWW::Mechanize::CGIApp allows functional testing of a CGI::App-based project without starting a web server. Test::WWW::Mechanize could be used to test the app through a real web server.</p>
<p>Direct testing is also easy. CGI::Application will normally print the output of it's run modes directly to STDOUT. This can be suppressed with an environment variable, CGI_APP_RETURN_ONLY. For example:</p>

<pre>  $ENV{CGI_APP_RETURN_ONLY} = 1;
  $output = $webapp-&gt;run();
  like($output, qr/good/, &quot;output is good&quot;);
</pre>
<p>Examples of this style can be seen in our own test suite.</p> <h2>PLUG-INS</h2>
<p>CGI::Application has a plug-in architecture that is easy to use and easy to develop new plug-ins for.</p> <h3>Recommended Plug-ins</h3>
<p>The following plugins are recommended for general purpose web/db development:</p>
<ul> <li>CGI::Application::Plugin::Redirect - is a simple plugin to provide a shorter syntax for executing a redirect.</li> <li>CGI::Application::Plugin::ConfigAuto - Keeping your config details in a separate file is recommended for every project. This one integrates with Config::Auto. Several more config plugin options are listed below.</li> <li>CGI::Application::Plugin::DBH - Provides easy management of one or more database handles and can delay making the database connection until the moment it is actually used.</li> <li>CGI::Application::Plugin::FillInForm - makes it a breeze to fill in an HTML form from data originating from a CGI query or a database record.</li> <li>CGI::Application::Plugin::Session - For a project that requires session management, this plugin provides a useful wrapper around CGI::Session</li> <li>CGI::Application::Plugin::ValidateRM - Integration with Data::FormValidator and HTML::FillInForm</li>
</ul> <h3>More plug-ins</h3>
<p>Many more plugins are available as alternatives and for specific uses. For a current complete list, please consult CPAN:</p>
<p>http://search.cpan.org/search?m=dist&amp;q=CGI%2DApplication%2DPlugin</p>
<ul> <li>CGI::Application::Plugin::AnyTemplate - Use any templating system from within CGI::Application using a unified interface</li> <li>CGI::Application::Plugin::Apache - Use Apache::* modules without interference</li> <li>CGI::Application::Plugin::AutoRunmode - Automatically register runmodes</li> <li>CGI::Application::Plugin::Config::Context - Integration with Config::Context.</li> <li>CGI::Application::Plugin::Config::General - Integration with Config::General.</li> <li>CGI::Application::Plugin::Config::Simple - Integration with Config::Simple.</li> <li>CGI::Application::Plugin::CompressGzip - Add Gzip compression</li> <li>CGI::Application::Plugin::LogDispatch - Integration with Log::Dispatch</li> <li>CGI::Application::Plugin::Stream - Help stream files to the browser</li> <li>CGI::Application::Plugin::TemplateRunner - Allows for more of an ASP-style code structure, with the difference that code and HTML for each screen are in separate files.</li> <li>CGI::Application::Plugin::TT - Use Template::Toolkit as an alternative to HTML::Template.</li>
</ul>
<p>Consult each plug-in for the exact usage syntax.</p> <h3>Writing Plug-ins</h3>
<p>Writing plug-ins is simple. Simply create a new package, and export the methods that you want to become part of a CGI::Application project. See CGI::Application::Plugin::ValidateRM for an example.</p>
<p>In order to avoid namespace conflicts within a CGI::Application object, plugin developers are recommended to use a unique prefix, such as the name of plugin package, when storing information. For instance:</p>

<pre> $app-&gt;{__PARAM} = 'foo'; # BAD! Could conflict.
 $app-&gt;{'MyPlugin::Module::__PARAM'} = 'foo'; # Good.
 $app-&gt;{'MyPlugin::Module'}{__PARAM} = 'foo'; # Good.
</pre> <h3>Writing Advanced Plug-ins - Using callbacks</h3>
<p>When writing a plug-in, you may want some action to happen automatically at a particular stage, such as setting up a database connection or initializing a session. By using these 'callback' methods, you can register a subroutine to run at a particular phase, accomplishing this goal.</p>
<p><b>Callback Examples</b></p>

<pre>  # register a callback to the standard CGI::Application hooks
  #   one of 'init', 'prerun', 'postrun', 'teardown' or 'load_tmpl'
  # As a plug-in author, this is probably the only method you need.
  # Class-based: callback will persist for all runs of the application
  $class-&gt;add_callback('init', \&amp;some_other_method);
  # Object-based: callback will only last for lifetime of this object
  $self-&gt;add_callback('prerun', \&amp;some_method);
  # If you want to create a new hook location in your application,
  # You'll need to know about the following two methods to create
  # the hook and call it.
  # Create a new hook
  $self-&gt;new_hook('pretemplate');
  # Then later execute all the callbacks registered at this hook
  $self-&gt;call_hook('pretemplate');
</pre>
<p><b>Callback Methods</b></p>
<p><i></i><b><i>add_callback()</i></b><i></i></p>

<pre>        $self-&gt;add_callback ('teardown', \&amp;callback);
        $class-&gt;add_callback('teardown', 'method');
</pre>
<p>The add_callback method allows you to register a callback function that is to be called at the given stage of execution. Valid hooks include 'init', 'prerun', 'postrun' and 'teardown', 'load_tmpl', and any other hooks defined using the &quot;new_hook&quot; method.</p>
<p>The callback should be a reference to a subroutine or the name of a method.</p>
<p>If multiple callbacks are added to the same hook, they will all be executed one after the other. The exact order depends on which class installed each callback, as described below under <b>Callback Ordering</b>.</p>
<p>Callbacks can either be <i>object-based</i> or <i>class-based</i>, depending upon whether you call &quot;add_callback&quot; as an object method or a class method:</p>

<pre>        # add object-based callback
        $self-&gt;add_callback('teardown', \&amp;callback);
        # add class-based callbacks
        $class-&gt;add_callback('teardown', \&amp;callback);
        My::Project-&gt;add_callback('teardown', \&amp;callback);
</pre>
<p>Object-based callbacks are stored in your web application's $c object; at the end of the request when the $c object goes out of scope, the callbacks are gone too.</p>
<p>Object-based callbacks are useful for one-time tasks that apply only to the current running application. For instance you could install a &quot;teardown&quot; callback to trigger a long-running process to execute at the end of the current request, after all the HTML has been sent to the browser.</p>
<p>Class-based callbacks survive for the duration of the running Perl process. (In a persistent environment such as &quot;mod_perl&quot; or &quot;PersistentPerl&quot;, a single Perl process can serve many web requests.)</p>
<p>Class-based callbacks are useful for plugins to add features to all web applications.</p>
<p>Another feature of class-based callbacks is that your plugin can create hooks and add callbacks at any time - even before the web application's $c object has been initialized. A good place to do this is in your plugin's &quot;import&quot; subroutine:</p>

<pre>        package CGI::Application::Plugin::MyPlugin;
        use base 'Exporter';
        sub import {
                my $caller = scalar(caller);
                $caller-&gt;add_callback('init', 'my_setup');
                goto &amp;Exporter::import;
        }
</pre>
<p>Notice that &quot;$caller-&gt;add_callback&quot; installs the callback on behalf of the module that contained the line:</p>

<pre>        use CGI::Application::Plugin::MyPlugin;
</pre>
<p><i>new_hook(HOOK)</i></p>

<pre>    $self-&gt;new_hook('pretemplate');
</pre>
<p>The &quot;new_hook()&quot; method can be used to create a new location for developers to register callbacks. It takes one argument, a hook name. The hook location is created if it does not already exist. A true value is always returned.</p>
<p>For an example, CGI::Application::Plugin::TT adds hooks before and after every template is processed.</p>
<p>See &quot;call_hook(HOOK)&quot; for more details about how hooks are called.</p>
<p><i>call_hook(HOOK)</i></p>

<pre>    $self-&gt;call_hook('pretemplate', @args);
</pre>
<p>The &quot;call_hook&quot; method is used to executed the callbacks that have been registered at the given hook. It is used in conjunction with the &quot;new_hook&quot; method which allows you to create a new hook location.</p>
<p>The first argument to &quot;call_hook&quot; is the hook name. Any remaining arguments are passed to every callback executed at the hook location. So, a stub for a callback at the 'pretemplate' hook would look like this:</p>

<pre> sub my_hook {
    my ($c,@args) = @_;
    # ....
 }
</pre>
<p>Note that hooks are semi-public locations. Calling a hook means executing callbacks that were registered to that hook by the current object and also those registered by any of the current object's parent classes. See below for the exact ordering.</p>
<p><b>Callback Ordering</b></p>
<p>Object-based callbacks are run before class-based callbacks.</p>
<p>The order of class-based callbacks is determined by the inheritance tree of the running application. The built-in methods of &quot;cgiapp_init&quot;, &quot;cgiapp_prerun&quot;, &quot;cgiapp_postrun&quot;, and &quot;teardown&quot; are also executed this way, according to the ordering below.</p>
<p>In a persistent environment, there might be a lot of applications in memory at the same time. For instance:</p>

<pre>        CGI::Application
          Other::Project   # uses CGI::Application::Plugin::Baz
                 Other::App    # uses CGI::Application::Plugin::Bam
          My::Project      # uses CGI::Application::Plugin::Foo
                 My::App       # uses CGI::Application::Plugin::Bar
</pre>
<p>Suppose that each of the above plugins each added a callback to be run at the 'init' stage:</p>

<pre>        Plugin                           init callback
        ------                           -------------
        CGI::Application::Plugin::Baz    baz_startup
        CGI::Application::Plugin::Bam    bam_startup
        CGI::Application::Plugin::Foo    foo_startup
        CGI::Application::Plugin::Bar    bar_startup
</pre>
<p>When &quot;My::App&quot; runs, only &quot;foo_callback&quot; and &quot;bar_callback&quot; will run. The other callbacks are skipped.</p>
<p>The @ISA list of &quot;My::App&quot; is:</p>

<pre>        My::App
        My::Project
        CGI::Application
</pre>
<p>This order determines the order of callbacks run.</p>
<p>When &quot;call_hook('init')&quot; is run on a &quot;My::App&quot; application, callbacks installed by these modules are run in order, resulting in: &quot;bar_startup&quot;, &quot;foo_startup&quot;, and then finally &quot;cgiapp_init&quot;.</p>
<p>If a single class installs more than one callback at the same hook, then these callbacks are run in the order they were registered (FIFO).</p> <h2>COMMUNITY</h2>
<p>Therese are primary resources available for those who wish to learn more about CGI::Application and discuss it with others.</p>
<p><b>Wiki</b></p>
<p>This is a community built and maintained resource that anyone is welcome to contribute to. It contains a number of articles of its own and links to many other CGI::Application related pages:</p>
<p>&lt;http://www.cgi-app.org&gt;</p>
<p><b>Support Mailing List</b></p>
<p>If you have any questions, comments, bug reports or feature suggestions, post them to the support mailing list! To join the mailing list, visit http://lists.openlib.org/mailman/listinfo/cgiapp</p>
<p><b>Source Code</b></p>
<p>This project is managed using git and is available on Github:</p>
<p>&lt;https://github.com/MartinMcGrath/CGI--Application&gt;</p> <h2>SEE ALSO</h2>
<dl> 
<dt>o</dt> 
<dd>CGI</dd> 
<dt>o</dt> 
<dd>HTML::Template</dd> 
<dt>o</dt> 
<dd><b>CGI::Application::Framework</b> - A full-featured web application based on CGI::Application. http://www.cafweb.org/</dd>
</dl> <h2>MORE READING</h2>
<p>If you're interested in finding out more about CGI::Application, the following articles are available on Perl.com:</p>

<pre>    Using CGI::Application
    http://www.perl.com/pub/a/2001/06/05/cgi.html
    Rapid Website Development with CGI::Application
    http://www.perl.com/pub/a/2006/10/19/cgi_application.html
</pre>
<p>Thanks to O'Reilly for publishing these articles, and for the incredible value they provide to the Perl community!</p> <h2>AUTHOR</h2>
<p>Jesse Erlbaum &lt;jesse@erlbaum.net&gt;</p>
<p>Mark Stosberg has served as a co-maintainer since version 3.2, Martin McGrath became a co-maintainer as of version 4.51, with the help of the numerous contributors documented in the Changes file.</p> <h2>CREDITS</h2>
<p>CGI::Application was originally developed by The Erlbaum Group, a software engineering and consulting firm in New York City.</p>
<p>Thanks to Vanguard Media (http://www.vm.com) for funding the initial development of this library and for encouraging Jesse Erlbaum to release it to the world.</p>
<p>Many thanks to Sam Tregar (author of the most excellent HTML::Template module!) for his innumerable contributions to this module over the years, and most of all for getting me off my ass to finally get this thing up on CPAN!</p>
<p>Many other people have contributed specific suggestions or patches, which are documented in the &quot;Changes&quot; file.</p>
<p>Thanks also to all the members of the CGI-App mailing list! Your ideas, suggestions, insights (and criticism!) have helped shape this module immeasurably. (To join the mailing list, visit http://lists.openlib.org/mailman/listinfo/cgiapp )</p> <h2>LICENSE</h2>
<p>CGI::Application : Framework for building reusable web-applications Copyright (C) 2000-2003 Jesse Erlbaum &lt;jesse@erlbaum.net&gt;</p>
<p>This module is free software; you can redistribute it and/or modify it under the terms of either:</p>
<p>a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version,</p>
<p>or</p>
<p>b) the &quot;Artistic License&quot; which comes with this module.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See either the GNU General Public License or the Artistic License for more details.</p>
<p>You should have received a copy of the Artistic License with this module, in the file ARTISTIC. If not, I'll be glad to provide one.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
