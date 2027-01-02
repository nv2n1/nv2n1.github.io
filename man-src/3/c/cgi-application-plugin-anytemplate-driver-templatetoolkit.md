---
title: "CGI::Application::Plugin::AnyTemplate::Driver::TemplateToolkit(3)"
name: "cgi-application-plugin-anytemplate-driver-templatetoolkit"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-anytemplate-driver-templatetoolkit/"
description: "CGI::Application::Plugin::AnyTemplate::Driver::TemplateToolkit – Template::Toolkit plugin to AnyTemplate"
---

<p>CGI::Application::Plugin::AnyTemplate::Driver::TemplateToolkit – Template::Toolkit plugin to AnyTemplate</p> <h2>DESCRIPTION</h2>
<p>This is a driver for CGI::Application::Plugin::AnyTemplate, which provides the implementation details specific to rendering templates via the Template::Toolkit templating system.</p>
<p>All &quot;AnyTemplate&quot; drivers are designed to be used the same way. For general usage instructions, see the documentation of CGI::Application::Plugin::AnyTemplate.</p> <h2>EMBEDDED COMPONENT SYNTAX (Template::Toolkit)</h2>
<p>The Template::Toolkit syntax for embedding components is:</p>

<pre>    [% CGIAPP.embed(&quot;some_run_mode&quot;, param1, param2, 'literal string3') %]
</pre>
<p>This can be overridden by the following configuration variables:</p>

<pre>    embed_tag_name       # default 'CGIAPP'
</pre>
<p>For instance by setting the following values in your configuration file:</p>

<pre>    embed_tag_name       'MYAPP'
</pre>
<p>Then the embedded component tag will look like:</p>

<pre>    [% MYAPP.embed(&quot;some_run_mode&quot;) %]
</pre> <h2>TT OBJECT CACHING (singleton support)</h2> <h3>Introduction</h3>
<p>In a persistent environment, rather than creating a Template::Toolkit object each time you fill a template, it is much more efficient to load a single Template::Toolkit object and use this object to render all of your templates.</p>
<p>However, in a persistent environment, you may have several different applications running, and they all might need to set different Template::Toolkit options (such as &quot;POST_CHOMP&quot;, etc.).</p>
<p>By default, when the &quot;TemplateToolkit&quot; driver creates a Template::Toolkit object, it caches it. From that point on, whenever the same application needs a Template::Toolkit object, the driver uses the cached object rather than creating a new one.</p> <h3>Multiple Applications in a Shared Persistent Environment</h3>
<p>An attempt is made to prevent different applications from sharing the same TT object.</p>
<p>Internally, the TT objects are stored in a private hash keyed by the web application's class name.</p>
<p>You can explicitly specify the class name when you call &quot;config&quot;:</p>

<pre>        $self-&gt;template-&gt;config(
            type          =&gt; 'TemplateToolkit',
            TemplateToolkit =&gt; {
                storage_class =&gt; 'My::Project',
            },
        );
</pre>
<p>If you don't specify the class name, then the package containing the subroutine that called &quot;config&quot; is used. For instance:</p>

<pre>    package My::Project;
    sub setup {
        my $self = shift;
        $self-&gt;template-&gt;config(                 # My::Project is used to store
            type          =&gt; 'TemplateToolkit',  # cached TT object
        );
    }
</pre>
<p>A typical &quot;CGI::Application&quot; module hierarchy looks like this:</p>

<pre>    CGI::Application
        My::Project
            My::Webapp
</pre>
<p>In this hierarchy, it makes sense to store the cached TT object in &quot;My::Project&quot;. To make this happen, either call &quot;$self-&gt;template-&gt;config&quot; from within &quot;My::Project&quot;, or explicitly name the &quot;storage_class&quot; when you call &quot;$self-&gt;template-&gt;config&quot;.</p> <h3>Disabling TT Object Caching</h3>
<p>You can disable Template::Toolkit object caching entirely by providing a false value to the &quot;object_caching&quot; driver config parameter:</p>

<pre>        $self-&gt;template-&gt;config(
            type          =&gt; 'TemplateToolkit',
            TemplateToolkit =&gt; {
                object_caching =&gt; 0,
            },
        );
</pre> <h3>TT Object Caching and Include Paths</h3>
<p>The &quot;include_paths&quot; driver config parameter is not cached; it is set every time you call &quot;$self-&gt;template-&gt;load&quot;. So you can safely used cached TT objects even if the applications sharing the TT object need different &quot;include_paths&quot;.</p> <h2>CONFIGURATION</h2>
<p>The CGI::Application::Plugin::AnyTemplate::Driver::TemplateToolkit driver accepts the following config parameters:</p>
<dl> 
<dt>embed_tag_name</dt> 
<dd>The name of the tag used for embedding components. Defaults to &quot;CGIAPP&quot;.</dd> 
<dt>template_extension</dt> 
<dd>If &quot;auto_add_template_extension&quot; is true, then CGI::Application::Plugin::AnyTemplate will append the value of &quot;template_extension&quot; to &quot;filename&quot;. By default the &quot;template_extension&quot; is &quot;.xhtml&quot;.</dd> 
<dt>emulate_associate_query</dt> 
<dd><b>This feature is now deprecated and will be removed in a future release.</b> <p>If this config parameter is true, then CGI::Application::Plugin::AnyTemplate::Driver::TemplateToolkit will copy all of the webapp's query params into the template.</p> <p>This is similar to what would happen if you used HTML::Template's &quot;associate&quot; feature with the webapp's query object:</p>  <pre>    my $driver = HTML::Template-&gt;new(
        associate =&gt; $self-&gt;query,
    );
    </pre> <p>By default &quot;emulate_associate_query&quot; is false.</p> </dd> 
<dt>object_caching</dt> 
<dd>Whether or not to cache the Template::Toolkit object in a persistent environment <p>By default, &quot;object_caching&quot; is enabled.</p> <p>See &quot;TT OBJECT CACHING (singleton support)&quot;, above.</p> </dd> 
<dt>storage_class</dt> 
<dd>What class to use as the storage key when object caching is enabled. <p>By default, &quot;storage_class&quot; defaults to the package containing the subroutine that called &quot;$self-&gt;template-&gt;config&quot;.</p> <p>See &quot;TT OBJECT CACHING (singleton support)&quot;, above.</p> </dd>
</dl>
<p>All other configuration parameters are passed on unchanged to Template::Toolkit.</p> <h2>CONFIGURING UTF-8 TEMPLATES</h2>
<p>&quot;AnyTemplate&quot; does NOT support Template::Toolkit's &quot;binmode&quot; option at runtime:</p>

<pre>    # not possible with AnyTemplate
    $tt-&gt;process($infile, $vars, $outfile, { binmode =&gt; 1 })
        || die $tt-&gt;error(), &quot;\n&quot;;
    
    # not possible with AnyTemplate
    $tt-&gt;process($infile, $vars, $outfile, binmode =&gt; 1)
        || die $tt-&gt;error(), &quot;\n&quot;;
    
    # not possible with AnyTemplate
    $tt-&gt;process($infile, $vars, $outfile, binmode =&gt; ':utf8')
        || die $tt-&gt;error(), &quot;\n&quot;;
</pre>
<p>Instead, use the &quot;ENCODING&quot; option in the initial config:</p>

<pre>    $self-&gt;template-&gt;config(
        default_type =&gt; 'TemplateToolkit',
        TemplateToolkit =&gt; { 
            ENCODING =&gt; 'UTF-8' 
        }
    );
</pre>
<p>If you have a mix of encodings in your templates, use a separate &quot;AnyTemplate&quot; configuration for each encoding:</p>

<pre>    $self-&gt;template('ascii')-&gt;config(
        default_type =&gt; 'TemplateToolkit',
    );
    $self-&gt;template('utf-8')-&gt;config(
        default_type =&gt; 'TemplateToolkit',
        TemplateToolkit =&gt; { 
            ENCODING =&gt; 'UTF-8' 
        }
    );
</pre> <h3>required_modules</h3>
<p>The &quot;required_modules&quot; function returns the modules required for this driver to operate. In this case: &quot;Template&quot;.</p> <h2>DRIVER METHODS</h2>
<dl> 
<dt>initialize</dt> 
<dd>Initializes the &quot;TemplateToolkit&quot; driver. See the docs for CGI::Application::Plugin::AnyTemplate::Base for details.</dd> 
<dt>render_template</dt> 
<dd>Fills the Template::Toolkit object with &quot;$self-&gt;param&quot; <p>If the param &quot;emulate_associate_query&quot; is true, then set params for each of $self-&gt;{'webapp'}-&gt;query, mimicking HTML::Template's associate mechanism.</p> <p>Also set up a CGI::Application::Plugin::AnyTemplate::ComponentHandler object so that the &quot;CGIAPP.embed&quot; callback will work.</p> <p>Returns the output of the filled template as a string reference.</p> <p>See the docs for CGI::Application::Plugin::AnyTemplate::Base for details.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<pre>    CGI::Application::Plugin::AnyTemplate
    CGI::Application::Plugin::AnyTemplate::Base
    CGI::Application::Plugin::AnyTemplate::ComponentHandler
    CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplate
    CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplateExpr
    CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplatePluggable
    CGI::Application::Plugin::AnyTemplate::Driver::Petal
    CGI::Application
    Template::Toolkit
    HTML::Template
    HTML::Template::Pluggable
    HTML::Template::Plugin::Dot
    Petal
    Exporter::Renaming
    CGI::Application::Plugin::TT
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Cees Hek for discussing the issues of caching in a persistent environment. And also for his excellent CGI::Application::Plugin::TT module, from which I stole ideas and some code: especially the bit about how to change the include path in a TT object after you've initialized it.</p> <h2>AUTHOR</h2>
<p>Michael Graham, &quot;&lt;mgraham@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005 Michael Graham, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
