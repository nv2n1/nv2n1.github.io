---
title: "Dancer::ModuleLoader(3)"
name: "dancer-moduleloader"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-moduleloader/"
description: "Dancer::ModuleLoader – dynamic module loading helpers for Dancer core components"
---

<p>Dancer::ModuleLoader – dynamic module loading helpers for Dancer core components</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<p>Taken directly from Dancer::Template::TemplateToolkit (which is core):</p><pre><code>    die "Template is needed by Dancer::Template::TemplateToolkit"
      unless Dancer::ModuleLoader-&gt;load('Template');
    # we now have Template loaded</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes in Dancer core we need to use modules, but we don't want to declare them all in advance in compile-time. These could be because the specific modules provide extra features which depend on code that isn't (and shouldn't) be in core, or perhaps because we only want these components loaded in lazy style, saving loading time a bit. For example, why load Template (which isn't required by Dancer) when you don't use Dancer::Template::TemplateToolkit?</p>
<p>To do such things takes a bit of code for localizing $@ and &quot;eval&quot;ing. That code has been refactored into this module to help Dancer core developers.</p>
<p><b>Please only use this for Dancer core modules</b>. If you're writing an external Dancer module (Dancer::Template::Tiny, Dancer::Session::Cookie, etc.), please simply &quot;&quot;use ModuleYouNeed&quot;&quot; in your code and don't use this module.</p> <h2>METHODS/SUBROUTINES</h2> <h3>load</h3>
<p>Runs something like &quot;&quot;use ModuleYouNeed&quot;&quot; at runtime.</p>

<pre>    use Dancer::ModuleLoader;
    ...
    Dancer::ModuleLoader-&gt;load('Something')
        or die &quot;Couldn't load Something\n&quot;;
    # load version 5.0 or more
    Dancer::ModuleLoader-&gt;load('Something', '5.0')
        or die &quot;Couldn't load Something\n&quot;;
    # load version 5.0 or more
    my ($res, $error) = Dancer::ModuleLoader-&gt;load('Something', '5.0');
    $res or die &quot;Couldn't load Something : '$error'\n&quot;;
</pre>
<p>Takes in arguments the module name, and optionally the minimum version number required.</p>
<p>In scalar context, returns 1 if successful, 0 if not. In list context, returns 1 if successful, &quot;(0, &quot;error message&quot;)&quot; if not.</p>
<p>If you need to give argument to the loading module, please use the method &quot;load_with_params&quot;</p> <h3>require</h3>
<p>Runs a &quot;&quot;require ModuleYouNeed&quot;&quot;.</p>

<pre>    use Dancer::ModuleLoader;
    ...
    Dancer::ModuleLoader-&gt;require('Something')
        or die &quot;Couldn't require Something\n&quot;;
    my ($res, $error) = Dancer::ModuleLoader-&gt;require('Something');
    $res or die &quot;Couldn't require Something : '$error'\n&quot;;
</pre>
<p>If you are unsure what you need (&quot;require&quot; or &quot;load&quot;), learn the differences between &quot;require&quot; and &quot;use&quot;.</p>
<p>Takes in arguments the module name.</p>
<p>In scalar context, returns 1 if successful, 0 if not. In list context, returns 1 if successful, &quot;(0, &quot;error message&quot;)&quot; if not.</p> <h3>load_with_params</h3>
<p>Runs a &quot;&quot;use ModuleYouNeed qw(param1 param2 ...)&quot;&quot;.</p>

<pre>    use Dancer::ModuleLoader;
    ...
    Dancer::ModuleLoader-&gt;load_with_params('Something', qw(param1 param2) )
        or die &quot;Couldn't load Something with param1 and param2\n&quot;;
    my ($res, $error) = Dancer::ModuleLoader-&gt;load_with_params('Something', @params);
    $res or die &quot;Couldn't load Something with @params: '$error'\n&quot;;
</pre>
<p>Takes in arguments the module name, and optionally parameters to pass to the import internal method.</p>
<p>In scalar context, returns 1 if successful, 0 if not. In list context, returns 1 if successful, &quot;(0, &quot;error message&quot;)&quot; if not.</p> <h3>use_lib</h3>
<p>Runs a &quot;&quot;use lib qw(path1 path2)&quot;&quot; at run time instead of compile time.</p>

<pre>    use Dancer::ModuleLoader;
    ...
    Dancer::ModuleLoader-&gt;use_lib('path1', @other_paths)
        or die &quot;Couldn't perform use lib\n&quot;;
    my ($res, $error) = Dancer::ModuleLoader-&gt;use_lib('path1', @other_paths);
    $res or die &quot;Couldn't perform use lib : '$error'\n&quot;;
</pre>
<p>Takes in arguments a list of path to be prepended to @INC, in a similar way than &quot;use lib&quot;. However, this is performed at run time, so the list of paths can be generated and dynamic.</p>
<p>In scalar context, returns 1 if successful, 0 if not. In list context, returns 1 if successful, &quot;(0, &quot;error message&quot;)&quot; if not.</p> <h3>class_from_setting</h3>
<p>Given a setting in Dancer::Config, composes the class it should be.</p>
<p>This is the function that translates:</p>

<pre>    # in config.yaml
    template: &quot;template_toolkit&quot;
</pre>
<p>To the class:</p>

<pre>    Dancer::Template::TemplateToolkit
</pre>
<p>Example:</p>

<pre>    use Dancer::ModuleLoader;
    my $class = Dancer::ModuleLoader-&gt;class_from_setting(
        'Dancer::Template' =&gt; 'template_toolkit',
    );
    # $class == 'Dancer::Template::TemplateToolkit
    $class = Dancer::ModuleLoader-&gt;class_from_setting(
        'Dancer::Template' =&gt; 'tiny',
    );
    # class == 'Dancer::Template::Tiny
</pre> <h2>SEE ALSO</h2>
<p>Module::Load, Module::New::Loader</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
