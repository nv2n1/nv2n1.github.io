---
title: "CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplateExpr(3)"
name: "cgi-application-plugin-anytemplate-driver-htmltemplateexpr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-anytemplate-driver-htmltemplateexpr/"
description: "CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplateExpr – HTML::Template::Expr driver to AnyTemplate"
---

<p>CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplateExpr – HTML::Template::Expr driver to AnyTemplate</p> <h2>DESCRIPTION</h2>
<p>This is a driver for CGI::Application::Plugin::AnyTemplate, which provides the implementation details specific to rendering templates via the HTML::Template::Expr templating system.</p>
<p>All &quot;AnyTemplate&quot; drivers are designed to be used the same way. For general usage instructions, see the documentation of CGI::Application::Plugin::AnyTemplate.</p> <h2>EMBEDDED COMPONENT SYNTAX (HTML::Template::Expr)</h2> <h3>Syntax</h3>
<p>The HTML::Template::Expr syntax for embedding components is:</p>

<pre>    &lt;TMPL_VAR EXPR=&quot;CGIAPP_embed('some_run_mode', param1, param2, 'literal string3')&quot;&gt;
</pre>
<p>This can be overridden by the following configuration variables:</p>

<pre>    embed_tag_name       # default 'CGIAPP_embed'
</pre>
<p>For instance by setting the following value in your configuration file:</p>

<pre>    embed_tag_name       '__ACME_render'
</pre>
<p>Then the embedded component tag will look like:</p>

<pre>    &lt;TMPL_VAR EXPR=&quot;__ACME_render('some_run_mode')&quot;&gt;
</pre>
<p>The value of &quot;embed_tag_name&quot; must consist of numbers, letters and underscores (&quot;_&quot;), and must not begin with a number.</p> <h2>CONFIGURATION</h2>
<p>The CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplateExpr driver accepts the following config parameters:</p>
<dl> 
<dt>embed_tag_name</dt> 
<dd>The name of the tag used for embedding components. Defaults to &quot;CGIAPP_embed&quot;.</dd> 
<dt>template_extension</dt> 
<dd>If &quot;auto_add_template_extension&quot; is true, then CGI::Application::Plugin::AnyTemplate will append the value of &quot;template_extension&quot; to &quot;filename&quot;. By default the &quot;template_extension&quot; is &quot;.html&quot;.</dd> 
<dt>associate_query</dt> 
<dd><b>This feature is now deprecated and will be removed in a future release.</b> <p>If this config parameter is true, then CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplateExpr will copy all of the webapp's query params into the template using HTML::Template::Expr's &quot;associate&quot; mechanism:</p>  <pre>    my $driver = HTML::Template::Expr-&gt;new(
        associate =&gt; $self-&gt;query,
    );
    </pre> <p>By default &quot;associate_query&quot; is false.</p> <p>If you provide an &quot;associate&quot; config parameter of your own, that will disable the &quot;associate_query&quot; functionality.</p> </dd>
</dl>
<p>All other configuration parameters are passed on unchanged to HTML::Template::Expr.</p> <h3>required_modules</h3>
<p>The &quot;required_modules&quot; function returns the modules required for this driver to operate. In this case: &quot;HTML::Template::Expr&quot;.</p> <h2>DRIVER METHODS</h2>
<dl> 
<dt>initialize</dt> 
<dd>Initializes the &quot;HTMLTemplateExpr&quot; driver. See the docs for CGI::Application::Plugin::AnyTemplate::Base for details.</dd> 
<dt>render_template</dt> 
<dd>Fills the HTML::Template::Expr object with &quot;$self-&gt;param&quot;, and returns the output (as a string reference). <p>See the docs for CGI::Application::Plugin::AnyTemplate::Base for details.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<pre>    CGI::Application::Plugin::AnyTemplate
    CGI::Application::Plugin::AnyTemplate::Base
    CGI::Application::Plugin::AnyTemplate::ComponentHandler
    CGI::Application::Plugin::AnyTemplate::Driver::HTMLTemplate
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
</pre> <h2>AUTHOR</h2>
<p>Michael Graham, &quot;&lt;mgraham@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005 Michael Graham, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
