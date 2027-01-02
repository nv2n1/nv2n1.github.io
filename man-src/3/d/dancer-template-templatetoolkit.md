---
title: "Dancer::Template::TemplateToolkit(3)"
name: "dancer-template-templatetoolkit"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-template-templatetoolkit/"
description: "Dancer::Template::TemplateToolkit – Template Toolkit wrapper for Dancer"
---

<p>Dancer::Template::TemplateToolkit – Template Toolkit wrapper for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This class is an interface between Dancer's template engine abstraction layer and the Template module.</p>
<p>This template engine is recommended for production purposes, but depends on the Template module.</p>
<p>In order to use this engine, use the template setting:</p>

<pre>    template: template_toolkit
</pre>
<p>This can be done in your config.yml file or directly in your app code with the <b>set</b> keyword.</p>
<p>Note that by default, Dancer configures the Template::Toolkit engine to use &lt;% %&gt; brackets instead of its default [% %] brackets. This can be changed within your config file - for example:</p>

<pre>    template: template_toolkit
    engines:
        template_toolkit:
            start_tag: '[%'
            stop_tag: '%]'
</pre>
<p>You can also add any options you would normally add to the Template module's initialization. You could, for instance, enable saving the compiled templates:</p>

<pre>    engines:
        template_toolkit:
            COMPILE_DIR: 'caches/templates'
            COMPILE_EXT: '.ttc'
</pre>
<p>Note though that unless you change them, Dancer sets both of the Template options &quot;ANYCASE&quot; and &quot;ABSOLUTE&quot; on, as well as pointing &quot;INCLUDE_PATH&quot; to your <b>views</b> directory and setting &quot;ENCODING&quot; to your <b>charset</b> setting.</p> <h2>SUBCLASSING</h2>
<p>By default, Template is used, but you can configure Dancer to use a subclass of Template with the &quot;subclass&quot; option.</p>

<pre>    engines:
        template_toolkit:
            subclass: My::Template
</pre>
<p>When used like this, Dancer skips the defaults mentioned above. Only those included in your config file are sent to the subclass.</p> <h2>WRAPPER, META variables, SETs</h2>
<p>Dancer already provides a WRAPPER-like ability, which we call a &quot;layout&quot;. The reason we do not use TT's WRAPPER (which also makes it incompatible with it) is because not all template systems support it. Actually, most don't.</p>
<p>However, you might want to use it, and be able to define META variables and regular Template::Toolkit variables.</p>
<p>These few steps will get you there:</p>
<ul> <li>Disable the layout in Dancer <p>You can do this by simply commenting (or removing) the &quot;layout&quot; configuration in the <i>config.yml</i> file.</p> </li> <li>Use Template Toolkit template engine <p>Change the configuration of the template to Template Toolkit:</p>  <pre>    # in config.yml
    template: &quot;template_toolkit&quot;
    </pre> </li> <li>Tell the Template Toolkit engine who's your wrapper  <pre>    # in config.yml
    # ...
    engines:
        template_toolkit:
            WRAPPER: layouts/main.tt
    </pre> </li>
</ul>
<p>Done! Everything will work fine out of the box, including variables and META variables.</p> <h2>EMBEDDED TEMPLATES</h2>
<p>You can embed your templates in your script file, to get a self-contained dancer application in one file (inspired by &lt;http://advent.perldancer.org/2011/3&gt;).</p>
<p>To enable this:</p>

<pre>    # in app.pl
    # ...
    set engines =&gt; {
        template_toolkit =&gt; {
            embedded_templates =&gt; 1,
        },
    };
    set template =&gt; 'template_toolkit';
</pre>
<p>This feature requires Template::Provider::FromDATA. Put your templates in the __DATA__ section, and start every template with __${templatename}__.</p> <h2>USING TT'S WRAPPER STACK</h2>
<p>This engine provides three additional methods to access the WRAPPER stack of TemplateToolkit.</p> <h3>set_wrapper</h3>
<p>Synopsis:</p>

<pre>    engine('template')-&gt;set_wrapper( inner =&gt; 'inner_layout.tt' );
    engine('template')-&gt;set_wrapper( outer =&gt; 'outer_layout.tt' );
    engine('template')-&gt;set_wrapper( 'only_layout.tt' );
</pre>
<p>The first two lines pushes/unshifts layout files to the wrapper array. The third line overwrites the wrapper array with a single element.</p> <h3>unset_wrapper</h3>
<p>Synopsis:</p>

<pre>    engine('template')-&gt;unset_wrapper('inner') # returns 'inner_layout.tt';
    engine('template')-&gt;unset_wrapper('outer') # returns 'outer_layout.tt';
</pre>
<p>These lines pops/shifts layout files from the wrapper array and returns the removed elements.</p> <h3>reset_wrapper</h3>
<p>Synopsis:</p>

<pre>    engine('template')-&gt;reset_wrapper;
</pre>
<p>This method restores the wrapper array after a set_wrapper call.</p> <h2>SEE ALSO</h2>
<p>Dancer, Template</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
