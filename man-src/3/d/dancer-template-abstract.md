---
title: "Dancer::Template::Abstract(3)"
name: "dancer-template-abstract"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-template-abstract/"
description: "Dancer::Template::Abstract – abstract class for Dancer's template engines"
---

<p>Dancer::Template::Abstract – abstract class for Dancer's template engines</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This class is provided as a base class for each template engine. Any template engine must inherit from it and provide a set of methods described below.</p> <h2>TEMPLATE TOKENS</h2>
<p>By default Dancer injects some tokens (or variables) to templates. The available tokens are:</p>
<dl> 
<dt>&quot;perl_version&quot;</dt> 
<dd>The current running Perl version.</dd> 
<dt>&quot;dancer_version&quot;</dt> 
<dd>The current running Dancer version.</dd> 
<dt>&quot;settings&quot;</dt> 
<dd>Hash to access current application settings.</dd> 
<dt>&quot;request&quot;</dt> 
<dd>Hash to access your current request.</dd> 
<dt>&quot;params&quot;</dt> 
<dd>Hash to access your request parameters.</dd> 
<dt>&quot;vars&quot;</dt> 
<dd>Hash to access your defined variables (using &quot;vars&quot;).</dd> 
<dt>&quot;session&quot;</dt> 
<dd>Hash to access your session (if you have session enabled)</dd>
</dl> <h2>INTERFACE</h2>
<dl> 
<dt><b>init()</b></dt> 
<dd>The template engine can overload this method if some initialization stuff has to be done before the template engine is used. <p>The base class provides a plain <b>init()</b> method that only returns true.</p> </dd> 
<dt><b>default_tmpl_ext()</b></dt> 
<dd>Template class that inherits this class should override this method to return a default template extension, example: for Template::Toolkit it returns &quot;tt&quot; and for HTML::Mason it returns &quot;mason&quot;. So when you call &quot;template 'index';&quot; in your dispatch code, Dancer will look for a file 'index.tt' or 'index.mason' based on the template you use. <p>Note 1: when returning the extension string, please do not add a dot in front of the extension as Dancer will do that.</p> <p>Note 2: for backwards compatibility abstract class returns &quot;tt&quot; instead of throwing an exception 'method not implemented'.</p> <p>User would be able to change the default extension using the &quot;&lt;extension&quot;&gt; configuration variable on the template configuration. For example, for the default (&quot;Simple&quot;) engine:</p>  <pre>     template: &quot;simple&quot;
     engines:
       simple:
         extension: 'tmpl'
    </pre> </dd> 
<dt><b>view($view)</b></dt> 
<dd>The default behavior of this method is to return the path of the given view, appending the default template extension (either the value of the &quot;extension&quot; setting in the configuration, or the value returned by &quot;default_tmpl_ext&quot;) if it is not present in the view name given and no layout template with that exact name existed. (In other words, given a layout name &quot;main&quot;, if &quot;main&quot; exists in the layouts dir, it will be used; if not, &quot;main.tmpl&quot; (where &quot;tmpl&quot; is the value of the &quot;extension&quot; setting, or the value returned by &quot;default_tmpl_ext&quot;) will be looked for.)</dd> 
<dt><b>view_exists($view_path)</b></dt> 
<dd>By default, Dancer::Template::Abstract checks to see if it can find the view file calling view_exists($path_to_file). If not, it will generate a nice error message for the user. <p>If you are using extending Dancer::Template::Abstract to use a template system with multiple document roots (like Text::XSlate or Template), you can override this method to always return true, and therefore skip this check.</p> </dd> 
<dt><b>layout($layout, </b><b>$tokens</b><b>, </b><b>$content</b><b>)</b></dt> 
<dd>The default behavior of this method is to merge a content with a layout. The layout file is looked for with similar logic as per &quot;view&quot; - an exact match first, then attempting to append the default template extension, if the view name given did not already end with it.</dd> 
<dt><b>render($self, </b><b>$template</b><b>, </b><b>$tokens</b><b>)</b></dt> 
<dd>This method must be implemented by the template engine. Given a template and a set of tokens, it returns a processed string. <p>If $template is a reference, it's assumed to be a reference to a string that contains the template itself. If it's not a reference, it's assumed to be the path to template file, as a string. The render method will then have to open it and read its content (Dancer::FileUtils::read_file_content does that job).</p> <p>This method's return value must be a string which is the result of the interpolation of $tokens in $template.</p> <p>If an error occurs, the method should trigger an exception with die().</p> <p>Examples :</p>  <pre>    # with a template as a file
    $content = $engine-&gt;render('/my/template.txt', { var =&gt; 42 };
    # with a template as a scalar
    my $template = &quot;here is &lt;% var %&gt;&quot;;
    $content = $engine-&gt;render(\$template, { var =&gt; 42 });
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>This module has been written by Alexis Sukrieh, see Dancer for details.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
