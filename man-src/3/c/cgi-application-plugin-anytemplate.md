---
title: "CGI::Application::Plugin::AnyTemplate(3)"
name: "cgi-application-plugin-anytemplate"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-anytemplate/"
description: "CGI::Application::Plugin::AnyTemplate – Use any templating system from within CGI::Application using a unified interface"
---

<p>CGI::Application::Plugin::AnyTemplate – Use any templating system from within CGI::Application using a unified interface</p> <h2>VERSION</h2>
<p>Version 0.18</p> <h2>SYNOPSIS</h2>
<p>In your CGI::Application-based webapp:</p><pre><code>    use base 'CGI::Application';
    use CGI::Application::Plugin::AnyTemplate;
    sub cgiapp_init {
        my $self = shift;
        # Set template options
        $self-&gt;template-&gt;config(
            default_type =&gt; 'TemplateToolkit',
        );
    }</code></pre><p>Later on, in a runmode:</p><pre><code>    sub my_runmode {
        my $self = shift;
        my %template_params = (
            name     =&gt; 'Winston Churchill',
            age      =&gt; 7,
        );
        $self-&gt;template-&gt;fill('some_template', \%template_params);
    }</code></pre><h2>DESCRIPTION</h2> <h3>Template-Independence</h3>
<p>&quot;CGI::Application::Plugin::AnyTemplate&quot; allows you to use any supported Perl templating system using a single consistent interface.</p>
<p>Currently supported templating systems include HTML::Template, HTML::Template::Expr, HTML::Template::Pluggable, Template::Toolkit and Petal.</p>
<p>You can access any of these templating systems using the same interface. In this way, you can use the same code and switch templating systems on the fly.</p>
<p>This approach has many uses. For instance, it can be useful in migrating your application from one templating system to another.</p> <h3>Embedded Components</h3>
<p>In addition to template abstraction, &quot;AnyTemplate&quot; also provides a <i>embedded component mechanism</i>. For instance, you might include a <i>header</i> component at the top of every page and a <i>footer</i> component at the bottom of every page.</p>
<p>These components are actually full CGI::Application run modes, and can do anything normal run mode can do, including processing form parameters and filling in their own templates. See below under &quot;EMBEDDED COMPONENTS&quot; for details.</p> <h3>Multiple Named Template Configurations</h3>
<p>You can set up multiple named template configurations and select between them at run time.</p>

<pre>    sub cgiapp_init {
        my $self = shift;
        # Can't use Template::Toolkit any more -
        # The boss wants everything has to be XML,
        # so we switch to Petal
        # Set old-style template options (legacy scripts)
        $self-&gt;template('oldstyle')-&gt;config(
            default_type =&gt; 'TemplateToolkit',
            TemplateToolkit =&gt; {
                POST_CHOMP =&gt; 1,
            }
        );
        # Set new-style template options as default
        $self-&gt;template-&gt;config(
            default_type =&gt; 'Petal',
            auto_add_template_extension =&gt; 0,
        );
    }
    sub old_style_runmode {
        my $self = shift;
        # ...
        # use TemplateToolkit to fill template edit_user.tmpl
        $self-&gt;template('oldstyle')-&gt;fill('edit_user', \%params);
    }
    sub new_style_runmode {
        my $self = shift;
        # ...
        # use Petal to fill template edit_user.xhml
        $self-&gt;template-&gt;fill('edit_user.xhtml', \%params);
    }
</pre> <h3>Flexible Syntax</h3>
<p>The syntax is pretty flexible. Pick a style that's most comfortable for you.</p>
<p><i>CGI::Application::Plugin::TT style syntax</i></p>

<pre>    $self-&gt;template-&gt;process('edit_user', \%params);
</pre>
<p>or (with slightly less typing):</p>

<pre>    $self-&gt;template-&gt;fill('edit_user', \%params);
</pre>
<p><i>CGI::Application load_tmpl style syntax</i></p>

<pre>    my $template = $self-&gt;template-&gt;load('edit_user');
    $template-&gt;param('foo' =&gt; 'bar');
    $template-&gt;output;
</pre>
<p><i>Verbose syntax (for complete control)</i></p>

<pre>    my $template = $self-&gt;template('named_config')-&gt;load(
        file              =&gt; 'edit_user'
        type              =&gt; 'TemplateToolkit'
        add_include_paths =&gt; '.',
    );
    $template-&gt;param('foo' =&gt; 'bar');
    $template-&gt;output;
</pre>
<p>See also below under &quot;CHANGING THE NAME OF THE 'template' METHOD&quot;.</p> <h2>METHODS</h2> <h3>config</h3>
<p>Initialize the &quot;AnyTemplate&quot; system and provide the default configuration.</p>

<pre>    $self-&gt;template-&gt;config(
        default_type =&gt; 'HTMLTemplate',
    );
</pre>
<p>You can keep multiple configurations handy at the same time by passing a value to &quot;template&quot;:</p>

<pre>    $self-&gt;template('oldstyle')-&gt;config(
        default_type =&gt; 'HTML::Template',
    );
    $self-&gt;template('newstyle')-&gt;config(
        default_type =&gt; 'HTML::Template::Expr',
    );
</pre>
<p>Then in a runmode you can mix and match configurations:</p>

<pre>    $self-&gt;template('oldstyle')-&gt;load  # loads an HTML::Template driver object
    $self-&gt;template('newstyle')-&gt;load  # loads an HTML::Template::Expr driver object
</pre>
<p>The configuration passed to &quot;config&quot; is divided into three areas: <i>plugin configuration</i>, <i>driver configuration</i>, and <i>native</i> <i>configuration</i>:</p>

<pre>    Config Type       What it Configures
    -----------       ------------------
    Plugin Config     AnyTemplate itself
    Driver Config     AnyTemplate Driver (e.g. HTMLTemplate)
    Native Config     Actual template module (e.g. HTML::Template)
</pre>
<p>These are described in more detail below.</p>
<p><i>Plugin Configuration</i></p>
<p>These configuration params are specific to the &quot;CGI::Application::Plugin::AnyTemplate&quot; itself. They are included at the top level of the configuration hash passed to &quot;config&quot;. For instance:</p>

<pre>    $self-&gt;template-&gt;config(
        default_type                =&gt; 'HTMLTemplate',
        auto_add_template_extension =&gt; 0,
    );
</pre>
<p>The <i>plugin configuration</i> parameters and their defaults are as follows:</p>
<dl> 
<dt>default_type</dt> 
 
<dt>type</dt> 
<dd>The default type of template for this named configuration. Should be the name of a driver in the &quot;CGI::Application::Plugin::AnyTemplate::Driver&quot; namespace:  <pre>    Type                Driver
    ----                ------
    HTMLTemplate        CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplate
    HTMLTemplateExpr    CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplateExpr
    TemplateToolkit     CGI::Application::Plugin::AnyTemplate::Driver::TemplateToolkit
    Petal               CGI::Application::Plugin::AnyTemplate::Driver::Petal
    </pre> </dd> 
<dt>include_paths</dt> 
<dd>Include Paths (sometimes called search paths) are used by the various template backends to find filenames that aren't fully qualified by an absolute path. Each directory is searched in turn until the template file is found. <p>Can be a single string or a reference to a list.</p> </dd> 
<dt>auto_add_template_extension</dt> 
<dd>Add a template-system specific extension to template filenames. <p>So, if this feature is enabled and you provide the filename &quot;myfile&quot;, then the actual filename will depend on the current template driver:</p>  <pre>    Driver                 Template
    ------                 --------
    HTMLTemplate           myfile.html
    HTMLTemplateExpr       myfile.html
    TemplateToolkit        myfile.tmpl
    Petal                  myfile.xhtml
    </pre> <p>The per-type extension is controlled by the driver config for each &quot;AnyTemplate&quot; driver (see below under &quot;Driver and Native Configuration&quot; for how to set this).</p> <p>The &quot;auto_add_template_extension&quot; feature is on by default. To disable it, pass a value of zero:</p>  <pre>    $self-&gt;template-&gt;config(
        auto_add_template_extension =&gt; 0,
    );
    </pre> <p>The automatic extension feature is not just there to save typing - it's actually there so you can have templates of different types sitting in the same directory.</p>  <pre>    sub my_runmode {
        my $self = shift;
        $self-&gt;template-&gt;fill;
    }
    </pre> <p>Then in your template path you can have three files:</p>  <pre>    my_runmode.html
    my_runmode.tmpl
    my_runmode.xhtml
    </pre> <p>Then you can change which templates is used by changing the value of &quot;type&quot; that you pass to &quot;$self-&gt;template-&gt;config&quot;.</p> <p>For applications that want to dynamically choose their template system without changing app code, it's a cleaner solution to use the extensions than trying to swap template paths at runtime. Even if you keep each type of template in its own directory, it's simpler to include all the directories all the time and use different extensions for different template types.</p> </dd> 
<dt>template_filename_generator</dt> 
<dd>If you don't pass a filename to &quot;load&quot;, one will be generated for you based on the current run mode. If you want to customize this process, you can pass a reference to a subroutine to do the translation. This subroutine will be passed a reference to the CGI::Application $self object. <p>Here is a subroutine that emulates the built-in behaviour of &quot;AnyTemplate&quot;:</p>  <pre>    $self-&gt;template-&gt;config(
        template_filename_generator =&gt; sub {
            my ($self, $calling_method_name) = @_;
                return $self-&gt;get_current_runmode;
            }
        }
    );
    </pre> <p>Here is an example of using a template filename generator to make full templates with full paths based on the module name as well as the current run mode (this is similar to how CGI::Application::Plugin::TT generates its template filenames):</p>  <pre>    package My::WebApp;
    use File::Spec;
    sub cgiapp_init {
        my $self = shift;
        $self-&gt;template-&gt;config(
            template_filename_generator =&gt; sub {
                my $self     = shift;
                my $run_mode = $self-&gt;get_current_runmode;
                my $module   = ref $self;
                my @segments = split /::/, $module;
                return File::Spec-&gt;catfile(@segments, $run_mode);
            }
        );
    }
    sub run_mode {
        my $self = shift;
        $self-&gt;template-&gt;load;  # loads My/WebApp/run_mode.html
    }
    sub other_run_mode {
        my $self = shift;
        $self-&gt;template-&gt;load;  # loads My/WebApp/other_run_mode.html
    }
    </pre> <p>Note that if the &quot;auto_add_template_extension&quot; option is on (which it is by default), then the extension will be added to your generated filename after you return it. If you do not want this to happen, then set &quot;auto_add_template_extension&quot; to a false value.</p> </dd> 
<dt>component_handler_class</dt> 
<dd>Normally, component embedding is handled by CGI::Application::Plugin::AnyTemplate::ComponentHandler. If you want to use a different class for this purpose, specify the class name as the value of this parameter. <p>It still has to provide the same interface as CGI::Application::Plugin::AnyTemplate::ComponentHandler. See the source code of that module for details.</p> </dd> 
<dt>return_references</dt> 
<dd>When true (the default), &quot;output&quot; will return a reference to a string rather than a copy. Normally this won't matter. For instance, &quot;CGI::Application&quot; doesn't care whether you return a string or a reference to a string from your run modes. <p>However, if you want to manipulate the output of the $html returned from the template, you may find it convenient to make &quot;output&quot; return a string instead of a reference. Especially if you are converting old code based on HTML::Template which expects &quot;output&quot; to return a string.</p> </dd>
</dl>
<p><i>Driver and Native Configuration</i></p>
<p>You can configure all the drivers at once with a single call to &quot;config&quot;, by including subsections for each driver type:</p>

<pre>    $self-&gt;template-&gt;config(
        default_type =&gt; 'HTMLTemplate',
        HTMLTemplate =&gt; {
            cache              =&gt; 1,
            global_vars        =&gt; 1,
            die_on_bad_params  =&gt; 0,
            template_extension =&gt; '.html',
        },
        HTMLTemplateExpr =&gt; {
            cache              =&gt; 1,
            global_vars        =&gt; 1,
            die_on_bad_params  =&gt; 0,
            template_extension =&gt; '.html',
        },
        HTMLTemplatePluggable =&gt; {
            cache              =&gt; 1,
            global_vars        =&gt; 1,
            die_on_bad_params  =&gt; 0,
            template_extension =&gt; '.html',
        },
        TemplateToolkit =&gt; {
            POST_CHOMP         =&gt; 1,
            template_extension =&gt; '.tmpl',
        },
        Petal =&gt; {
            error_on_undef     =&gt; 0,
            template_extension =&gt; '.xhtml',
        },
    );
</pre>
<p>Each driver knows how to separate its own configuration from the configuration belonging to the underlying template system.</p>
<p>For instance in the example above, the &quot;HTMLTemplate&quot; driver knows that &quot;template_extension&quot; is a driver config parameter, but &quot;cache_global_vars&quot; and &quot;die_on_bad_params&quot; are all HTML::Template configuration parameters.</p>
<p>Similarly, The &quot;TemplateToolkit&quot; driver knows that template_extension is a driver config parameter, but &quot;POST_CHOMP&quot; is a &quot;Template::Toolkit&quot; configuration parameter.</p>
<p>For details on driver configuration, see the docs for the individual drivers:</p>
<dl> 
<dt>CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplate</dt> 
 
<dt>CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplateExpr</dt> 
 
<dt>CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplatePluggable</dt> 
 
<dt>CGI::Application::Plugin::AnyTemplate::Driver::TemplateToolkit</dt> 
 
<dt>CGI::Application::Plugin::AnyTemplate::Driver::Petal</dt> 

</dl>
<p><i>Copying Query data into Templates</i></p>
<p><b>This feature is now deprecated and will be removed in a future release.</b></p>
<p>When you enable this feature all data in &quot;$self-&gt;query&quot; are copied into the template object before the template is processed.</p>
<p>For the &quot;HTMLTemplate&quot;, &quot;HTMLTemplateExpr&quot; and &quot;HTMLTemplatePluggable&quot; drivers this is done with the &quot;associate&quot; feature of HTML::Template and HTML::Template::Expr, respectively:</p>

<pre>    my $template = HTML::Template-&gt;new(
        associate =&gt; $self-&gt;query,
    );
</pre>
<p>For the other systems, this feature is emulated, by copying the query params into the template params before the template is processed.</p>
<p>To enable this feature, pass a true value to &quot;associate_query&quot; or &quot;emulate_associate_query&quot; (depending on the template system): <br/> $self-&gt;template-&gt;config( <br/> default_type =&gt; 'HTMLTemplate', <br/> HTMLTemplate =&gt; { <br/> associate_query =&gt; 1, <br/> }, <br/> HTMLTemplateExpr =&gt; { <br/> associate_query =&gt; 1, <br/> }, <br/> HTMLTemplatePluggable =&gt; { <br/> associate_query =&gt; 1, <br/> }, <br/> TemplateToolkit =&gt; { <br/> emulate_associate_query =&gt; 1, <br/> }, <br/> Petal =&gt; { <br/> emulate_associate_query =&gt; 1, <br/> }, <br/> );</p>
<p>The reason this feature is now disabled by default is that it poses a potential XSS (Cross Site Scripting) security risk.</p>
<p>The reason this feature is now deprecated is that in an ideal world developers shouldn't have to flatten objects and hashes in order to make them available to their templates. They should be able to pass the query object (or another object such as a config object) directly into the template:</p>

<pre>    $template-&gt;param(
        'query' =&gt; $self-&gt;query,
        'cfg'   =&gt; $self-&gt;cfg,
        'ENV'   =&gt; $ENV,
    );
</pre>
<p>And in the template retrieve parameters directly:</p>

<pre>    your username: [% query.param('username') %]
    administrator: [% cfg.admin %]
    hostname:      [% ENV.SERVER_NAME %]
</pre>
<p>This approach works with Template::Toolkit, Petal, and HTML::Template::Pluggable (via the HTML::Template::Plugin::Dot plugin).</p>
<p>Note that &quot;associate&quot; and &quot;associate_query&quot; are not compatible. So if you want to associate the query and an additional object, pass a list to &quot;associate&quot;:</p>

<pre>    $template-&gt;config(
        HTMLTemplate =&gt; {
            associate =&gt; [$self-&gt;query, $self-&gt;conf]
        }
    );
</pre> <h3>load</h3>
<p>Create a new template object and configure it.</p>
<p>This can be as simple (and magical) as:</p>

<pre>    my $template = $self-&gt;template-&gt;load;
</pre>
<p>When you call &quot;load&quot; with no parameters, it uses the default template type, the default template configuration, and it determines the name of the template based on the name of the current run mode. It determines the current run mode by calling &quot;$self-&gt;get_current_runmode&quot;.</p>
<p>If you want to have the current runmode updated when you pass control to another runmode, use the CGI::Application::Plugin::Forward module:</p>

<pre>    use CGI::Application::Plugin::Forward;
    sub first_runmode {
        my $self = shift;
        return $self-&gt;forward('second_runmode');
    }
    sub second_runmode {
        my $self = shift;
        my $template = $self-&gt;template-&gt;load;  # loads 'second_runmode.html'
    }
</pre>
<p>If instead you call &quot;$self-&gt;other_method&quot; directly, the value of &quot;$self-&gt;get_current_runmode&quot; will not be updated:</p>

<pre>    sub first_runmode {
        my $self = shift;
        return $self-&gt;other_method;
    }
    sub other_method {
        my $self = shift;
        my $template = $self-&gt;template-&gt;load;  # loads 'first_runmode.html'
    }
</pre>
<p>If you want to override the way the default template filename is generated, you can do so with the &quot;template_filename_generator&quot; configuration parameter.</p>
<p>If you call &quot;load&quot; with one parameter, it is taken to be either the filename or a reference to a string containing the template text:</p>

<pre>    my $template = $self-&gt;template-&gt;load('somefile');
    my $template = $self-&gt;template-&gt;load(\$some_text);
</pre>
<p>If the parameter &quot;auto_add_template_exension&quot; is true, then the appropriate extension will be added for this template type.</p>
<p>If you call &quot;load&quot; with more than one parameter, then you can specify filename and configuration parameters directly:</p>

<pre>    my $template = $self-&gt;template-&gt;load(
        file                        =&gt; 'some_file.tmpl',
        type                        =&gt; 'HTMLTemplate',
        auto_add_template_extension =&gt; 0,
        add_include_paths           =&gt; '..',
        HTMLTemplate =&gt; {
            die_on_bad_params =&gt; 1,
        },
    );
</pre>
<p>To initialize the template from a string rather than a file, use:</p>

<pre>    my $template = $self-&gt;template-&gt;load(
        string =&gt;  \$some_text,
    );
</pre>
<p>The configuration parameters you pass to &quot;load&quot; are merged with the configuration that was passed to &quot;config&quot;.</p>
<p>You can include any of the configuration parameters that you can pass to config, plus the following extra parameters:</p>
<dl> 
<dt>file</dt> 
<dd>If you are loading the template from a file, then the &quot;file&quot; parameter contains the template's filename.</dd> 
<dt>string</dt> 
<dd>If you are loading the template from a string, then the &quot;string&quot; parameter contains the text of the template. It can be either a scalar or a reference to a scalar. Both of the following will work:  <pre>    # passing a string
    my $template = $self-&gt;template-&gt;load(
        string =&gt; $some_text,
    );
    # passing a reference to a string
    my $template = $self-&gt;template-&gt;load(
        string =&gt; \$some_text,
    );
    </pre> </dd> 
<dt>add_include_paths</dt> 
<dd>Additional include paths. These will be merged with &quot;include_paths&quot; before being passed to the template driver.</dd>
</dl>
<p>The &quot;load&quot; method returns a template driver object. See below under &quot;DRIVER METHODS&quot;, for how to use this object.</p> <h3>fill</h3>
<p>Fill is a convenience method which in a single step creates the template, fills it with the template parameters and returns its output.</p>
<p>You can call it with or without a filename (or string ref).</p>
<p>The code:</p>

<pre>    $self-&gt;template-&gt;fill('filename', \%params);
</pre>
<p>is equivalent to:</p>

<pre>    my $template = $self-&gt;template-&gt;load('filename');
    $template-&gt;output(\%params);
</pre>
<p>And the code:</p>

<pre>    $self-&gt;template-&gt;fill(\$some_text, \%params);
</pre>
<p>is equivalent to:</p>

<pre>    my $template = $self-&gt;template-&gt;load(\$some_text);
    $template-&gt;output(\%params);
</pre>
<p>And the code:</p>

<pre>    $self-&gt;template-&gt;fill(\%params);
</pre>
<p>is equivalent to:</p>

<pre>    my $template = $self-&gt;template-&gt;load;
    $template-&gt;output(\%params);
</pre>
<p>And the code:</p>

<pre>    $self-&gt;template-&gt;fill('filename');
</pre>
<p>is equivalent to:</p>

<pre>    my $template = $self-&gt;template-&gt;load('filename');
    $template-&gt;output;
</pre>
<p>And the code:</p>

<pre>    $self-&gt;template-&gt;fill(\$some_text);
</pre>
<p>is equivalent to:</p>

<pre>    my $template = $self-&gt;template-&gt;load(\$some_text);
    $template-&gt;output;
</pre>
<p>And the code:</p>

<pre>    $self-&gt;template-&gt;fill;
</pre>
<p>is equivalent to:</p>

<pre>    my $template = $self-&gt;template-&gt;load;
    $template-&gt;output;
</pre> <h3>process</h3>
<p>&quot;process&quot; is an alias for &quot;fill&quot;.</p> <h2>APPLICATION METHODS</h2>
<p>These methods are called directly on your application's $self object.</p> <h3>load_tmpl</h3>
<p>This is an emulation of CGI::Application's built-in &quot;load_tmpl&quot; method. For instance:</p>

<pre>    $self-&gt;load_tmpl('some_template.html');
</pre>
<p>It is not exported by default. To enable it, use:</p>

<pre>    use CGI::Application::Plugin::AnyTemplate qw/:load_tmpl/;
</pre>
<p>You can call it the same way as documented in &quot;CGI::Application&quot; and it will have the same effect. However, it will respect the current template &quot;type&quot;, so you can still use it to fill templates of different backends.</p>
<p>The idea is that you can take an existing CGI::Application-based webapp which uses &quot;HTML::Template&quot; templates, and add the following code to it:</p>

<pre>    use CGI::Application::Plugin::AnyTemplate qw/:load_tmpl/;
    sub setup {
        my $self = shift;
        $self-&gt;template-&gt;config(type =&gt; TemplateToolkit);
    }
</pre>
<p>This will change all existing calls to load_tmpl within your application to use Template::Toolkit based templates.</p>
<p>Calling:</p>

<pre>    my $template = $self-&gt;load_tmpl('some_template.html');
</pre>
<p>It is the equivalent of calling:</p>

<pre>    my $template = $self-&gt;template-&gt;load(
        file =&gt; 'some_template.html',
        auto_add_template_extension =&gt; 0,
    );
</pre>
<p>If you add extra options to &quot;load_tmpl&quot;, these will be assumed to be HTML::Template specific options, with the exception of the &quot;path&quot; option, which will be extracted and used as 'add_include_paths':</p>

<pre>    my $template = $self-&gt;load_tmpl('some_template.html',
        cache =&gt; 0,
        path  =&gt; '/path/to/templates',
    );
</pre>
<p>This will get translated into:</p>

<pre>    my $template = $self-&gt;template-&gt;load(
        file =&gt; 'some_template.html',
        auto_add_template_extension =&gt; 0,
        add_include_paths =&gt; '/path/to/templates',
        HTMLTemplate =&gt; {
            cache =&gt; 0,
        }
    );
</pre>
<p>Note that if you specify any HTML::Template-specific options here, they will completely overwrite any options that you passed to config.</p>
<p>Some notes and caveats about using the &quot;load_tmpl&quot; method:</p>
<ul> <li>This method only works for the default template configuration (i.e. &quot;$self-&gt;template()&quot;). If you set up a named configuration (e.g. &quot;$self-&gt;template('myconfig')&quot;) there is no way to access it with &quot;load_tmpl&quot;. Since plugins should be using named configurations, this means that the &quot;load_tmpl&quot; method should not be used by plugins. See &quot;NOTES FOR AUTHORS OF PLUGINS AND REUSABLE APPLICATIONS&quot;, below.</li> <li>The &quot;load_tmpl&quot; method does not automatically add an extension to the filename you pass to it, even if you have &quot;auto_add_template_extension&quot; set to a true value in your call to &quot;$self-&gt;template-&gt;config&quot;.</li> <li>The &quot;load_tmpl&quot; method ignores always returns a string, not a reference to a string. It ignores the setting of the &quot;returns_references&quot; option.</li>
</ul> <h3>tmpl_path</h3>
<p>You can set the template &quot;include_paths&quot; by calling &quot;$self-&gt;tmpl_path('/path/to/templates')&quot;.</p>
<p>You can also do so by passing a value to the &quot;TMPL_PATH&quot; parameter to your application's &quot;new&quot; method:</p>

<pre>    my $webapp = App-&gt;new(
        TMPL_PATH =&gt; '/path/to/templates',
    );
</pre>
<p>Paths that you set via &quot;tmpl_path&quot;/&quot;TMPL_PATH&quot; will be put <b>last</b> in the list of include paths, after &quot;add_include_paths&quot; and &quot;include_paths&quot;.</p> <h2>DRIVER METHODS</h2>
<p>These are the most commonly used methods of the &quot;AnyTemplate&quot; driver object. The driver is what you get back from calling &quot;$self-&gt;template-&gt;load&quot;.</p> <h3>param</h3>
<p>The &quot;param&quot; method gets and sets values within the template.</p>

<pre>    my $template = $self-&gt;template-&gt;load;
    my @param_names = $template-&gt;param();
    my $value = $template-&gt;param('name');
    $template-&gt;param('name' =&gt; 'value');
    $template-&gt;param(
        'name1' =&gt; 'value1',
        'name2' =&gt; 'value2'
    );
</pre>
<p>It is designed to behave similarly to the &quot;param&quot; method in other modules like CGI and HTML::Template.</p> <h3>get_param_hash</h3>
<p>Returns the template variables as a hash of names and values.</p>

<pre>    my %params     = $self-&gt;template-&gt;get_param_hash;
</pre>
<p>In a scalar context, returns a reference to the hash used internally to contain the values:</p>

<pre>    my $params_ref = $self-&gt;template-&gt;get_param_hash;
    $params_ref-&gt;{'foo'} = 'bar';  # directly change parameter 'foo'
</pre> <h3>output</h3>
<p>Returns the template with all the values filled in.</p>

<pre>    return $template-&gt;output;
</pre>
<p>You can also supply names and values to the template at this stage:</p>

<pre>    return $template-&gt;output('name' =&gt; 'value', 'name2' =&gt; 'value2');
</pre>
<p>If &quot;return_references&quot; option is set to true, then the return value of &quot;output&quot; will be a reference to a string. If the &quot;return_references&quot; option is false, then a copy of the string will be returned. By default &quot;return_references&quot; is true.</p>
<p>When you call the &quot;output&quot; method, any components embedded in the template are run. See &quot;EMBEDDED COMPONENTS&quot;, below.</p> <h2>PRE- AND POST- PROCESS</h2>
<p>There are several ways to customize the template process. You can modify the template parameters before the template is filled, and you can modify the output of the template after it has been filled.</p>
<p>Multiple applications and plugins can hook into the template process pipeline, each making changes to the template input and output.</p>
<p>For instance, it will be possible to make a general-purpose &quot;CGI::Application&quot; plugin that adds arbitrary data to each new template (such as query parameters or configuration data).</p>
<p>Note that the API has changed for version 0.10 in a non-backwards-compatible way in order to use the new hook system provided by recent versions of &quot;CGI::Application&quot;.</p> <h3>The load_tmpl hook</h3>
<p>The &quot;load_tmpl&quot; hook is designed to be compatible with the &quot;load_tmpl&quot; hook defined by &quot;CGI::Application&quot; itself.</p>
<p>The &quot;load_tmpl&quot; hook is called before the template object is created. Any callbacks that you register to this hook will be called before each template is loaded. Register a &quot;load_tmpl&quot; callback with:</p>

<pre>   $self-&gt;add_callback('load_tmpl',\&amp;my_load_tmpl);
</pre>
<p>When the &quot;load_tmpl&quot; callback is executed it will be passed three arguments (<i>adapted from the</i> CGI::Application <i>docs</i>):</p>

<pre> 1. A hash reference of the extra params passed into C&lt;load_tmpl&gt;
    (ignored by AnyTemplate with the exception of 'path')
 2. Followed by a hash reference to template parameters.
    You can modify this hash by reference to affect values that are
    actually passed to the param() method of the template object.
 3. The name of the template file.
</pre>
<p>Here's an example stub for a <b>load_tmpl()</b> callback:</p>

<pre>    sub my_load_tmpl_callback {
        my ($self, $ht_params, $tmpl_params, $tmpl_file) = @_;
        # modify $tmpl_params by reference...
    }
</pre>
<p>Currently, of all the params in $ht_params, all but 'path' are ignored, because these are specific to &quot;HTML::Template&quot;. If you want to write a generic callback that needs to be able to access or modify &quot;HTML::Template&quot; parameters then let me know, or add a feature request on &lt;http://rt.cpan.org&gt;.</p>
<p>The &quot;path&quot; param of $ht_params is initially set to the value of &quot;add_include_paths&quot; (if set). Your callback can modify the &quot;path&quot; param, and &quot;add_include_param&quot; will be set to the result.</p>
<p>Plugin authors who want to provide template processing features are encouraged to use the 'load_tmpl' hook when possible, since it will work both with AnyTemplate and with CGI::Application's built-in &quot;load_tmpl&quot;.</p> <h3>The template_pre_process and template_post_process hooks</h3>
<p>Before the template output is generated, the &quot;template_pre_process&quot; hook is called. Any callbacks that you register to this hook will be called before each template is processed. Register a &quot;template_pre_process&quot; callback as follows:</p>

<pre>    $self-&gt;add_callback('template_pre_process', \&amp;my_tmpl_pre_process);
</pre>
<p>Pre-process callbacks will be passed a reference to the $template object, and can can modify the parameters passed into the template by using the &quot;param&quot; method:</p>

<pre>    sub my_tmpl_pre_process {
        my ($self, $template) = @_;
        # Change the internal template parameters by reference
        my $params = $template-&gt;get_param_hash;
        foreach my $key (keys %$params) {
            $params{$key} = to_piglatin($params{$key});
        }
        # Can also set values using the param method
        $template-&gt;param('foo', 'bar');
    }
</pre>
<p>After the template output is generated, the &quot;template_post_process&quot; hook is called. You can register a &quot;template_post_process&quot; callback as follows:</p>

<pre>    $self-&gt;add_callback('template_post_process', \&amp;my_tmpl_post_process);
</pre>
<p>Any callbacks that you register to this hook will be called after each template is processed, and will be passed both a reference to the template object and a reference to the output generated by the template. This allows you to modify the output of the template:</p>

<pre>    sub my_tmpl_post_process {
        my ($self, $template, $output_ref) = @_;
        $$output_ref =~ s/foo/bar/;
    }
</pre> <h2>EMBEDDED COMPONENTS</h2> <h3>Introduction</h3>
<p>&quot;CGI::Application::Plugin::AnyTemplate&quot; allows you to include application components within your templates.</p>
<p>For instance, you might include a <i>header</i> component a the top of every page and a <i>footer</i> component at the bottom of every page.</p>
<p>These componenets are actually first-class run modes. When the template engine finds a special tag marking an embedded component, it passes control to the run mode of that name. That run mode can then do whatever a normal run mode could do. But typically it will load its own template and return the template's output.</p>
<p>This output returned from the embedded run mode is inserted into the containing template.</p>
<p>The syntax for embed components is specific to each type of template driver.</p> <h3>Syntax</h3>
<p>HTML::Template syntax:</p>

<pre>    &lt;TMPL_VAR NAME=&quot;CGIAPP_embed('some_run_mode')&quot;&gt;
</pre>
<p>HTML::Template::Expr syntax:</p>

<pre>    &lt;TMPL_VAR EXPR=&quot;CGIAPP_embed('some_run_mode')&quot;&gt;
</pre>
<p>HTML::Template::Pluggable syntax:</p>

<pre>    &lt;TMPL_VAR EXPR=&quot;cgiapp.embed('some_run_mode')&quot;&gt;
</pre>
<p>Template::Toolkit syntax:</p>

<pre>    [% CGIAPP.embed(&quot;some_run_mode&quot;) %]
</pre>
<p>Petal syntax:</p>

<pre>    &lt;span tal:replace=&quot;structure CGIAPP/embed 'some_run_mode'&quot;&gt;
        this text gets replaced by the output of some_run_mode
    &lt;/span&gt;
</pre> <h3>Getting Template Variables from the Containing Template</h3>
<p>The component run mode is passed a reference to the template object that contained the component. The component run mode can use this object to access the params that were passed to the containing template.</p>
<p>For instance:</p>

<pre>    sub header {
        my ($self, $containing_template, @other_params) = @_;
        my %tmplvars = (
            'title' =&gt; 'My glorious home page',
        );
        my $template = $self-&gt;template-&gt;load;
        $template-&gt;param(%tmplvars, $containing_template-&gt;get_param_hash);
        return $template-&gt;output;
    }
</pre>
<p>In this example, the template values of the enclosing template would override any values set by the embedded component.</p> <h3>Passing Parameters</h3>
<p>The template can pass parameters to the target run mode. These are passed in after the reference to the containing template object.</p>
<p>Parameters can either be literal strings, specified within the template text, or they can be keys that will be looked up in the template's params.</p>
<p>Literal strings are enclosed in double or single quotes. Param keys are barewords.</p>
<p>HTML::Template syntax:</p>

<pre>    &lt;TMPL_VAR NAME=&quot;CGIAPP_embed('some_run_mode', param1, 'literal string2')&quot;&gt;
</pre>
<p><i>Note that HTML::Template doesn't support this type of callback natively</i> <i>and that this behaviour is emulated by the HTMLTemplate driver</i> <i>see the docs to</i> CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplate <i>for limitations to the emulation</i>.</p>
<p>HTML::Template::Expr syntax:</p>

<pre>    &lt;TMPL_VAR EXPR=&quot;CGIAPP_embed('some_run_mode', param1, 'literal string2')&quot;&gt;
</pre>
<p>HTML::Template::Pluggable syntax:</p>

<pre>    &lt;TMPL_VAR EXPR=&quot;cgiapp.embed('some_run_mode', param1, 'literal string2')&quot;&gt;
</pre>
<p>Template::Toolkit syntax:</p>

<pre>    [% CGIAPP.embed(&quot;some_run_mode&quot;, param1, 'literal string2' ) %]
</pre>
<p>Petal syntax:</p>

<pre>    &lt;span tal:replace=&quot;structure CGIAPP/embed 'some_run_mode' param1 'literal string2' &quot;&gt;
        this text gets replaced by the output of some_run_mode
    &lt;/span&gt;
</pre> <h2>NOTES FOR AUTHORS OF PLUGINS AND REUSABLE APPLICATIONS</h2>
<p>If you are writing a CGI::Application plugin module, or you are writing a &quot;CGI::Application&quot; program that will be distributed to other people (e.g. on CPAN), then it's important to take steps to prevent your application's use of CGI::Application::Plugin::AnyTemplate from conflicting with other plugins or with your end users.</p>
<p>When a plugin that uses CGI::Application::Plugin::AnyTemplate calls:</p>

<pre>   $self-&gt;template-&gt;config(...)
</pre>
<p>It overwrites any existing template configuration with the new settings. So if two plugins do that, they probably clobber each other.</p>
<p>However, CGI::Application::Plugin::AnyTemplate has the feature of named independent configs:</p>

<pre>   $self-&gt;template('your_module')-&gt;config(...)
   $self-&gt;template('my_plugin')-&gt;config(...)
</pre>
<p>These configs remain separate from each other. However, you have to keep using these names throughout your module, even when you load and fill the template. For instance:</p>

<pre>   sub my_runmode {
       my $self = shift;
       my $template = $self-&gt;template('my_plugin')-&gt;load;
       $template-&gt;output;
   }
   sub your_runmode {
       my $self = shift;
       my %params;
       $self-&gt;template('your_module')-&gt;fill(\%params);
   }
</pre>
<p>It's uglier and more verbose, but it also prevents plugins from stepping on each other's toes.</p>
<p>CGI::Application plugins that use CGI::Application::Plugin::AnyTemplate should default to using their own package name for the AnyTemplate config name:</p>

<pre>   $self-&gt;template(__PACKAGE__)-&gt;config(...);
   $self-&gt;template(__PACKAGE__)-&gt;fill(...);
</pre> <h2>CHANGING THE NAME OF THE 'template' METHOD</h2>
<p>If you want to access the features of this module using a method other than &quot;template&quot;, you can do so via Anno Siegel's Exporter::Renaming module (available on CPAN).</p>
<p>For instance, to use syntax similar to CGI::Application::Plugin::TT:</p>

<pre>    use Exporter::Renaming;
    use CGI::Application::Plugin::AnyTemplate Renaming =&gt; [ template =&gt; tt];
    sub cgiapp_init {
        my $self = shift;
        my %params = ( ... );
        # Set config file and other options
        $self-&gt;tt-&gt;config(
            default_type =&gt; 'TemplateToolkit',
        );
    }
    sub my_runmode {
        my $self = shift;
        $self-&gt;tt-&gt;process('file', \%params);
    }
</pre>
<p>And to use syntax similar to CGI::Application's &quot;load_tmpl&quot; mechanism:</p>

<pre>    use Exporter::Renaming;
    use CGI::Application::Plugin::AnyTemplate Renaming =&gt; [ template =&gt; tmpl];
    sub cgiapp_init {
        my $self = shift;
        # Set config file and other options
        $self-&gt;tmpl-&gt;config(
            default_type =&gt; 'HTMLTemplate',
        );
    }
    sub my_runmode {
        my $self = shift;
        my %params = ( ... );
        my $template = $self-&gt;tmpl-&gt;load('file');
        $template-&gt;param(\%params);
        $template-&gt;output;
    }
</pre> <h2>AUTHOR</h2>
<p>Michael Graham, &quot;&lt;mgraham@cpan.org&gt;&quot;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>I originally wrote this to be a subsystem in Richard Dice's CGI::Application-based framework, before I moved it into its own module.</p>
<p>Various ideas taken from CGI::Application (Jesse Erlbaum), CGI::Application::Plugin::TT (Cees Hek) and &quot;Text::Boilerplate&quot; (Stephen Nelson).</p>
<p>&quot;Template::Toolkit&quot; singleton support code stolen from CGI::Application::Plugin::TT.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-cgi-application-plugin-anytemplate@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SOURCE</h2>
<p>The source code repository for this module can be found at http://github.com/mgraham/CAP-AnyTemplate/</p> <h2>SEE ALSO</h2>
<pre>    CGI::Application::Plugin::AnyTemplate::Base
    CGI::Application::Plugin::AnyTemplate::ComponentHandler
    CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplate
    CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplateExpr
    CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplatePluggable
    CGI::Application::Plugin::AnyTemplate::Driver::TemplateToolkit
    CGI::Application::Plugin::AnyTemplate::Driver::Petal
    CGI::Application
    Template::Toolkit
    HTML::Template
    HTML::Template::Pluggable
    HTML::Template::Plugin::Dot
    Petal
    Exporter::Renaming
    CGI::Application::Plugin::TT
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005 Michael Graham, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
