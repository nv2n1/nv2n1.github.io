---
title: "Dancer2::Template::TemplateToolkit(3)"
name: "dancer2-template-templatetoolkit"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-template-templatetoolkit/"
description: "Dancer2::Template::TemplateToolkit – Template toolkit engine for Dancer2"
---

<p>Dancer2::Template::TemplateToolkit – Template toolkit engine for Dancer2</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<p>To use this engine, you may configure Dancer2 via "config.yaml":</p><pre><code>    template:   "template_toolkit"</code></pre><p>Or you may also change the rendering engine on a per-route basis by setting it manually with "set":</p><pre><code>    # code code code
    set template =&gt; 'template_toolkit';</code></pre><p>Most configuration variables available when creating a new instance of a Template::Toolkit object can be declared inside the template toolkit section on the engines configuration in your config.yml file. For example:</p><pre><code>  engines:
    template:
      template_toolkit:
        start_tag: '&lt;%'
        end_tag:   '%&gt;'</code></pre><p>(Note: "start_tag" and "end_tag" are regexes. If you want to use PHP-style tags, you will need to list them as "&lt;\?" and "\?&gt;".) See Template::Manual::Config for the configuration variables.</p><p>In addition to the standard configuration variables, the option "show_private_variables" is also available. Template::Toolkit, by default, does not render private variables (the ones starting with an underscore). If in your project it gets easier to disable this feature than changing variable names, add this option to your configuration.</p><pre><code>        show_private_variables: true</code></pre><p>Warning: Given the way Template::Toolkit implements this option, different Dancer2 applications running within the same interpreter will share this option!</p><h2>DESCRIPTION</h2>
<p>This template engine allows you to use Template::Toolkit in Dancer2.</p> <h2>METHODS</h2> <h3>render($template, \%tokens)</h3>
<p>Renders the template. The first arg is a filename for the template file or a reference to a string that contains the template. The second arg is a hashref for the tokens that you wish to pass to Template::Toolkit for rendering.</p> <h2>ADVANCED CUSTOMIZATION</h2>
<p>Template::Toolkit allows you to replace certain parts, like the internal STASH (Template::Stash). In order to do that, one usually passes an object of another implementation such as Template::Stash::AutoEscaping into the constructor.</p>
<p>Unfortunately that is not possible when you configure Template::Toolkit from your Dancer2 configuration file. You cannot instantiate a Perl object in a yaml file. Instead, you need to subclass this module, and use the subclass in your configuration file.</p>
<p>A subclass to use the aforementioned Template::Stash::AutoEscaping might look like this:</p>

<pre>    package Dancer2::Template::TemplateToolkit::AutoEscaping;
    # or MyApp::
    
    use Moo;
    use Template::Stash::AutoEscaping;
    
    extends 'Dancer2::Template::TemplateToolkit';
    
    around '_build_engine' =&gt; sub {
        my $orig = shift;
        my $self = shift;
    
        my $tt = $self-&gt;$orig(@_);
    
        # replace the stash object
        $tt-&gt;service-&gt;context-&gt;{STASH} = Template::Stash::AutoEscaping-&gt;new(
            $self-&gt;config-&gt;{STASH}
        );
    
        return $tt;
    };
    
    1;
</pre>
<p>You can then use this new subclass in your config file instead of &quot;template_toolkit&quot;.</p>

<pre>    # in config.yml
    engines:
      template:
        TemplateToolkit::AutoEscaping:
          start_tag: '&lt;%'
          end_tag:   '%&gt;'
          # optional arguments here
          STASH:
</pre>
<p>The same approach should work for SERVICE (Template::Service), CONTEXT (Template::Context), PARSER (Template::Parser) and GRAMMAR (Template::Grammar). If you intend to replace several of these components in your app, it is suggested to create an app-specific subclass that handles all of them at the same time.</p> <h3>Custom Template::Toolkit class</h3>
<p>When subclassing this module it is possible to use a different Template::Toolkit class (for example if you have also subclassed that). To do that simply define a different &quot;template_class&quot; property:</p>

<pre>    package Dancer2::Template::TemplateToolkit::FooBar;
    
    use Moo;
    
    extends 'Dancer2::Template::TemplateToolkit';
    
    has '+template_class' =&gt; ( default =&gt; 'TemplateFooBar' );
    
    1;
</pre> <h3>Template Caching</h3>
<p>Template::Tookit templates can be cached by adding the &quot;COMPILE_EXT&quot; property to your template configuration settings:</p>

<pre>    # in config.yml
    engines:
      template:
        template_toolkit:
          start_tag: '&lt;%'
          end_tag:   '%&gt;'
          COMPILE_EXT: '.tcc' # cached file extension
</pre>
<p>Template caching will avoid the need to re-parse template files or blocks each time they are used. Cached templates are automatically updated when you update the original template file.</p>
<p>By default, cached templates are saved in the same directory as your template. To save cached templates in a different directory, you can set the &quot;COMPILE_DIR&quot; property in your Dancer2 configuration file.</p>
<p>Please see &quot;Caching_and_Compiling_Options&quot; in Template::Manual::Config for further details and more caching options.</p> <h2>SEE ALSO</h2>
<p>Dancer2, Dancer2::Core::Role::Template, Template::Toolkit.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
