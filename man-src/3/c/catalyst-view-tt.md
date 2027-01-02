---
title: "Catalyst::View::TT(3)"
name: "catalyst-view-tt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-tt/"
description: "Catalyst::View::TT – Template View Class"
---

<p>Catalyst::View::TT – Template View Class</p> <h2>SYNOPSIS</h2>
<p># use the helper to create your View</p><pre><code>    myapp_create.pl view Web TT</code></pre><p># add custom configuration in View/Web.pm</p><pre><code>    __PACKAGE__-&gt;config(
        # any TT configuration items go here
        TEMPLATE_EXTENSION =&gt; '.tt',
        CATALYST_VAR =&gt; 'c',
        TIMER        =&gt; 0,
        ENCODING     =&gt; 'utf-8'
        # Not set by default
        PRE_PROCESS        =&gt; 'config/main',
        WRAPPER            =&gt; 'site/wrapper',
        render_die =&gt; 1, # Default for new apps, see render method docs
        expose_methods =&gt; [qw/method_in_view_class/],
    );</code></pre><p># add include path configuration in MyApp.pm</p><pre><code>    __PACKAGE__-&gt;config(
        'View::Web' =&gt; {
            INCLUDE_PATH =&gt; [
                __PACKAGE__-&gt;path_to( 'root', 'src' ),
                __PACKAGE__-&gt;path_to( 'root', 'lib' ),
            ],
        },
    );</code></pre><p># render view from lib/MyApp.pm or lib/MyApp::Controller::SomeController.pm</p><pre><code>    sub message : Global {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{template} = 'message.tt2';
        $c-&gt;stash-&gt;{message}  = 'Hello World!';
        $c-&gt;forward( $c-&gt;view('Web') );
    }</code></pre><p># access variables from template</p><pre><code>    The message is: [% message %].
    # example when CATALYST_VAR is set to 'Catalyst'
    Context is [% Catalyst %]
    The base is [% Catalyst.req.base %]
    The name is [% Catalyst.config.name %]
    # example when CATALYST_VAR isn't set
    Context is [% c %]
    The base is [% base %]
    The name is [% name %]</code></pre><h2>DESCRIPTION</h2>
<p>This is the Catalyst view class for the Template Toolkit. Your application should defined a view class which is a subclass of this module. Throughout this manual it will be assumed that your application is named <i>MyApp</i> and you are creating a TT view named <i>Web</i>; these names are placeholders and should always be replaced with whatever name you've chosen for your application and your view. The easiest way to create a TT view class is through the <i>myapp_create.pl</i> script that is created along with the application:</p>

<pre>    $ script/myapp_create.pl view Web TT
</pre>
<p>This creates a <i>MyApp::View::Web.pm</i> module in the <i>lib</i> directory (again, replacing &quot;MyApp&quot; with the name of your application) which looks something like this:</p>

<pre>    package FooBar::View::Web;
    use Moose;
    extends 'Catalyst::View::TT';
    __PACKAGE__-&gt;config(DEBUG =&gt; 'all');
</pre>
<p>Now you can modify your action handlers in the main application and/or controllers to forward to your view class. You might choose to do this in the <b>end()</b> method, for example, to automatically forward all actions to the TT view class.</p>

<pre>    # In MyApp or MyApp::Controller::SomeController
    sub end : Private {
        my( $self, $c ) = @_;
        $c-&gt;forward( $c-&gt;view('Web') );
    }
</pre>
<p>But if you are using the standard auto-generated end action, you don't even need to do this!</p>

<pre>    # in MyApp::Controller::Root
    sub end : ActionClass('RenderView') {} # no need to change this line
    # in MyApp.pm
    __PACKAGE__-&gt;config(
        ...
        default_view =&gt; 'Web',
    );
</pre>
<p>This will Just Work. And it has the advantages that:</p>
<ul> <li>If you want to use a different view for a given request, just set &lt;&lt; $c-&gt;stash-&gt;{current_view} &gt;&gt;. (See Catalyst's &quot;$c-&gt;view&quot; method for details.</li> <li>&lt;&lt; $c-&gt;res-&gt;redirect &gt;&gt; is handled by default. If you just forward to &quot;View::Web&quot; in your &quot;end&quot; routine, you could break this by sending additional content.</li>
</ul>
<p>See Catalyst::Action::RenderView for more details.</p> <h3>CONFIGURATION</h3>
<p>There are a three different ways to configure your view class. The first way is to call the &quot;config()&quot; method in the view subclass. This happens when the module is first loaded.</p>

<pre>    package MyApp::View::Web;
    use Moose;
    extends 'Catalyst::View::TT';
    __PACKAGE__-&gt;config({
        PRE_PROCESS  =&gt; 'config/main',
        WRAPPER      =&gt; 'site/wrapper',
    });
</pre>
<p>You may also override the configuration provided in the view class by adding a 'View::Web' section to your application config.</p>
<p>This should generally be used to inject the include paths into the view to avoid the view trying to load the application to resolve paths.</p>

<pre>    .. inside MyApp.pm ..
    __PACKAGE__-&gt;config(
        'View::Web' =&gt; {
            INCLUDE_PATH =&gt; [
                __PACKAGE__-&gt;path_to( 'root', 'templates', 'lib' ),
                __PACKAGE__-&gt;path_to( 'root', 'templates', 'src' ),
            ],
        },
    );
</pre>
<p>You can also configure your view from within your config file if you're using Catalyst::Plugin::ConfigLoader. This should be reserved for deployment-specific concerns. For example:</p>

<pre>    # MyApp_local.conf (Config::General format)
    &lt;View Web&gt;
      WRAPPER &quot;custom_wrapper&quot;
      INCLUDE_PATH __path_to('root/templates/custom_site')__
      INCLUDE_PATH __path_to('root/templates')__
    &lt;/View&gt;
</pre>
<p>might be used as part of a simple way to deploy different instances of the same application with different themes.</p> <h3>DYNAMIC INCLUDE_PATH</h3>
<p>Sometimes it is desirable to modify INCLUDE_PATH for your templates at run time.</p>
<p>Additional paths can be added to the start of INCLUDE_PATH via the stash as follows:</p>

<pre>    $c-&gt;stash-&gt;{additional_template_paths} =
        [$c-&gt;config-&gt;{root} . '/test_include_path'];
</pre>
<p>If you need to add paths to the end of INCLUDE_PATH, there is also an <b>include_path()</b> accessor available:</p>

<pre>    push( @{ $c-&gt;view('Web')-&gt;include_path }, qw/path/ );
</pre>
<p>Note that if you use <b>include_path()</b> to add extra paths to INCLUDE_PATH, you MUST check for duplicate paths. Without such checking, the above code will add &quot;path&quot; to INCLUDE_PATH at every request, causing a memory leak.</p>
<p>A safer approach is to use <b>include_path()</b> to overwrite the array of paths rather than adding to it. This eliminates both the need to perform duplicate checking and the chance of a memory leak:</p>

<pre>    @{ $c-&gt;view('Web')-&gt;include_path } = qw/path another_path/;
</pre>
<p>If you are calling &quot;render&quot; directly then you can specify dynamic paths by having a &quot;additional_template_paths&quot; key with a value of additional directories to search. See &quot;CAPTURING TEMPLATE OUTPUT&quot; for an example showing this.</p> <h3>Unicode (pre Catalyst v5.90080)</h3>
<p><b>NOTE</b> Starting with Catalyst v5.90080 unicode and encoding has been baked into core, and the default encoding is UTF-8. The following advice is for older versions of Catalyst.</p>
<p>Be sure to set &quot;ENCODING =&gt; 'utf-8'&quot; and use Catalyst::Plugin::Unicode::Encoding if you want to use non-ascii characters (encoded as utf-8) in your templates. This is only needed if you actually have UTF8 literals in your templates and the BOM is not properly set. Setting encoding here does not magically encode your template output. If you are using this version of Catalyst you need to all the Unicode plugin, or upgrade (preferred)</p> <h3>Unicode (Catalyst v5.90080+)</h3>
<p>This version of Catalyst will automatically encode your body output to UTF8. This means if your variables contain multibyte characters you don't need top do anything else to get UTF8 output. <b>However</b> if your templates contain UTF8 literals (like, multibyte characters actually in the template text), then you do need to either set the BOM mark on the template file or instruct TT to decode the templates at load time via the ENCODING configuration setting. Most of the time you can just do:</p>

<pre>    MyApp::View::HTML-&gt;config(
        ENCODING =&gt; 'UTF-8');
</pre>
<p>and that will just take care of everything. This configuration setting will force Template to decode all files correctly, so that when you hit the finalize_encoding step we can properly encode the body as UTF8. If you fail to do this you will get double encoding issues in your output (but again, only for the UTF8 literals in your actual template text.)</p>
<p>Again, this ENCODING configuration setting only instructs template toolkit how (and if) to decode the contents of your template files when reading them from disk. It has no other effect.</p> <h3>RENDERING VIEWS</h3>
<p>The view plugin renders the template specified in the &quot;template&quot; item in the stash.</p>

<pre>    sub message : Global {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{template} = 'message.tt2';
        $c-&gt;forward( $c-&gt;view('Web') );
    }
</pre>
<p>If a stash item isn't defined, then it instead uses the stringification of the action dispatched to (as defined by $c-&gt;action) in the above example, this would be &quot;message&quot;, but because the default is to append '.tt', it would load &quot;root/message.tt&quot;.</p>
<p>The items defined in the stash are passed to the Template Toolkit for use as template variables.</p>

<pre>    sub default : Private {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{template} = 'message.tt2';
        $c-&gt;stash-&gt;{message}  = 'Hello World!';
        $c-&gt;forward( $c-&gt;view('Web') );
    }
</pre>
<p>A number of other template variables are also added:</p>

<pre>    c      A reference to the context object, $c
    base   The URL base, from $c-&gt;req-&gt;base()
    name   The application name, from $c-&gt;config-&gt;{ name }
</pre>
<p>These can be accessed from the template in the usual way:</p>
<p>&lt;message.tt2&gt;:</p>

<pre>    The message is: [% message %]
    The base is [% base %]
    The name is [% name %]
</pre>
<p>The output generated by the template is stored in &quot;$c-&gt;response-&gt;body&quot;.</p> <h3>CAPTURING TEMPLATE OUTPUT</h3>
<p>If you wish to use the output of a template for some other purpose than displaying in the response, e.g. for sending an email, this is possible using other views, such as Catalyst::View::Email::Template.</p> <h3>TEMPLATE PROFILING</h3>
<p>See &quot;&quot;TIMER&quot;&quot; property of the &quot;config&quot; method.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor for the TT view. Sets up the template provider, and reads the application config.</p> <h3>process($c)</h3>
<p>Renders the template specified in &quot;$c-&gt;stash-&gt;{template}&quot; or &quot;$c-&gt;action&quot; (the private name of the matched action). Calls render to perform actual rendering. Output is stored in &quot;$c-&gt;response-&gt;body&quot;.</p>
<p>It is possible to forward to the process method of a TT view from inside Catalyst like this:</p>

<pre>    $c-&gt;forward('View::Web');
</pre>
<p>N.B. This is usually done automatically by Catalyst::Action::RenderView.</p> <h3>render($c, $template, \%args)</h3>
<p>Renders the given template and returns output. Throws a Template::Exception object upon error.</p>
<p>The template variables are set to %$args if $args is a hashref, or &quot;$c-&gt;stash&quot; otherwise. In either case the variables are augmented with &quot;base&quot; set to &quot;$c-&gt;req-&gt;base&quot;, &quot;c&quot; to $c, and &quot;name&quot; to &quot;$c-&gt;config-&gt;{name}&quot;. Alternately, the &quot;CATALYST_VAR&quot; configuration item can be defined to specify the name of a template variable through which the context reference ($c) can be accessed. In this case, the &quot;c&quot;, &quot;base&quot;, and &quot;name&quot; variables are omitted.</p>
<p>$template can be anything that Template::process understands how to process, including the name of a template file or a reference to a test string. See Template::process for a full list of supported formats.</p>
<p>To use the render method outside of your Catalyst app, just pass a undef context. This can be useful for tests, for instance.</p>
<p>It is possible to forward to the render method of a TT view from inside Catalyst to render page fragments like this:</p>

<pre>    my $fragment = $c-&gt;forward(&quot;View::Web&quot;, &quot;render&quot;, $template_name, $c-&gt;stash-&gt;{fragment_data});
</pre>
<p><i>Backwards compatibility note</i></p>
<p>The render method used to just return the Template::Exception object, rather than just throwing it. This is now deprecated and instead the render method will throw an exception for new applications.</p>
<p>This behaviour can be activated (and is activated in the default skeleton configuration) by using &quot;render_die =&gt; 1&quot;. If you rely on the legacy behaviour then a warning will be issued.</p>
<p>To silence this warning, set &quot;render_die =&gt; 0&quot;, but it is recommended you adjust your code so that it works with &quot;render_die =&gt; 1&quot;.</p>
<p>In a future release, &quot;render_die =&gt; 1&quot; will become the default if unspecified.</p> <h3>template_vars</h3>
<p>Returns a list of keys/values to be used as the catalyst variables in the template.</p> <h3>config</h3>
<p>This method allows your view subclass to pass additional settings to the TT configuration hash, or to set the options as below:</p> <h3>paths</h3>
<p>The list of paths TT will look for templates in.</p> <h3>expose_methods</h3>
<p>The list of methods in your View class which should be made available to the templates.</p>
<p>For example:</p>

<pre>  expose_methods =&gt; [qw/uri_for_css/],
  ...
  sub uri_for_css {
    my ($self, $c, $filename) = @_;
    # additional complexity like checking file exists here
    return $c-&gt;uri_for('/static/css/' . $filename);
  }
</pre>
<p>Then in the template:</p>

<pre>  [% uri_for_css('home.css') %]
</pre> <h3>content_type</h3>
<p>This lets you override the default content type for the response. If you do not set this and if you do not set the content type in your controllers, the default is &quot;text/html; charset=utf-8&quot;.</p>
<p>Use this if you are creating alternative view responses, such as text or JSON and want a global setting.</p>
<p>Any content type set in your controllers before calling this view are respected and have priority.</p> <h3>&quot;CATALYST_VAR&quot;</h3>
<p>Allows you to change the name of the Catalyst context object. If set, it will also remove the base and name aliases, so you will have access them through &lt;context&gt;.</p>
<p>For example, if CATALYST_VAR has been set to &quot;Catalyst&quot;, a template might contain:</p>

<pre>    The base is [% Catalyst.req.base %]
    The name is [% Catalyst.config.name %]
</pre> <h3>&quot;TIMER&quot;</h3>
<p>If you have configured Catalyst for debug output, and turned on the TIMER setting, &quot;Catalyst::View::TT&quot; will enable profiling of template processing (using Template::Timer). This will embed HTML comments in the output from your templates, such as:</p>

<pre>    &lt;!-- TIMER START: process mainmenu/mainmenu.ttml --&gt;
    &lt;!-- TIMER START: include mainmenu/cssindex.tt --&gt;
    &lt;!-- TIMER START: process mainmenu/cssindex.tt --&gt;
    &lt;!-- TIMER END: process mainmenu/cssindex.tt (0.017279 seconds) --&gt;
    &lt;!-- TIMER END: include mainmenu/cssindex.tt (0.017401 seconds) --&gt;
    ....
    &lt;!-- TIMER END: process mainmenu/footer.tt (0.003016 seconds) --&gt;
</pre> <h3>&quot;TEMPLATE_EXTENSION&quot;</h3>
<p>a suffix to add when looking for templates bases on the &quot;match&quot; method in Catalyst::Request.</p>
<p>For example:</p>

<pre>  package MyApp::Controller::Test;
  sub test : Local { .. }
</pre>
<p>Would by default look for a template in &lt;root&gt;/test/test. If you set TEMPLATE_EXTENSION to '.tt', it will look for &lt;root&gt;/test/test.tt.</p> <h3>&quot;PROVIDERS&quot;</h3>
<p>Allows you to specify the template providers that TT will use.</p>

<pre>    MyApp-&gt;config(
        name     =&gt; 'MyApp',
        root     =&gt; MyApp-&gt;path_to('root'),
        'View::Web' =&gt; {
            PROVIDERS =&gt; [
                {
                    name    =&gt; 'DBI',
                    args    =&gt; {
                        DBI_DSN =&gt; 'dbi:DB2:books',
                        DBI_USER=&gt; 'foo'
                    }
                }, {
                    name    =&gt; '_file_',
                    args    =&gt; {}
                }
            ]
        },
    );
</pre>
<p>The 'name' key should correspond to the class name of the provider you want to use. The _file_ name is a special case that represents the default TT file-based provider. By default the name is will be prefixed with 'Template::Provider::'. You can fully qualify the name by using a unary plus:</p>

<pre>    name =&gt; '+MyApp::Provider::Foo'
</pre>
<p>You can also specify the 'copy_config' key as an arrayref, to copy those keys from the general config, into the config for the provider:</p>

<pre>    DEFAULT_ENCODING    =&gt; 'utf-8',
    PROVIDERS =&gt; [
        {
            name    =&gt; 'Encoding',
            copy_config =&gt; [qw(DEFAULT_ENCODING INCLUDE_PATH)]
        }
    ]
</pre>
<p>This can prove useful when you want to use the additional_template_paths hack in your own provider, or if you need to use Template::Provider::Encoding</p> <h3>&quot;CLASS&quot;</h3>
<p>Allows you to specify a custom class to use as the template class instead of Template.</p>

<pre>    package MyApp::View::Web;
    use Moose;
    extends 'Catalyst::View::TT';
    use Template::AutoFilter;
    __PACKAGE__-&gt;config({
        CLASS =&gt; 'Template::AutoFilter',
    });
</pre>
<p>This is useful if you want to use your own subclasses of Template, so you can, for example, prevent XSS by automatically filtering all output through &quot;| html&quot;.</p> <h3>HELPERS</h3>
<p>The Catalyst::Helper::View::TT and Catalyst::Helper::View::TTSite helper modules are provided to create your view module. There are invoked by the <i>myapp_create.pl</i> script:</p>

<pre>    $ script/myapp_create.pl view Web TT
    $ script/myapp_create.pl view Web TTSite
</pre>
<p>The Catalyst::Helper::View::TT module creates a basic TT view module. The Catalyst::Helper::View::TTSite module goes a little further. It also creates a default set of templates to get you started. It also configures the view module to locate the templates automatically.</p> <h2>NOTES</h2>
<p>If you are using the CGI module inside your templates, you will experience that the Catalyst server appears to hang while rendering the web page. This is due to the debug mode of CGI (which is waiting for input in the terminal window). Turning off the debug mode using the &quot;-no_debug&quot; option solves the problem, eg.:</p>

<pre>    [% USE CGI('-no_debug') %]
</pre> <h2>SEE ALSO</h2>
<p>Catalyst, Catalyst::Helper::View::TT, Catalyst::Helper::View::TTSite, Template::Manual</p> <h2>AUTHORS</h2>
<p>Sebastian Riedel, &quot;sri@cpan.org&quot;</p>
<p>Marcus Ramberg, &quot;mramberg@cpan.org&quot;</p>
<p>Jesse Sheidlower, &quot;jester@panix.com&quot;</p>
<p>Andy Wardley, &quot;abw@cpan.org&quot;</p>
<p>Luke Saunders, &quot;luke.saunders@gmail.com&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
