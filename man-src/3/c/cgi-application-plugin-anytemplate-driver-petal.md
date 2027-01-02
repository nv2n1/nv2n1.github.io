---
title: "CGI::Application::Plugin::AnyTemplate::Driver::Petal(3)"
name: "cgi-application-plugin-anytemplate-driver-petal"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-anytemplate-driver-petal/"
description: "CGI::Application::Plugin::AnyTemplate::Driver::Petal – Petal plugin to AnyTemplate"
---

<p>CGI::Application::Plugin::AnyTemplate::Driver::Petal – Petal plugin to AnyTemplate</p> <h2>DESCRIPTION</h2>
<p>This is a driver for CGI::Application::Plugin::AnyTemplate, which provides the implementation details specific to rendering templates via the Petal templating system.</p>
<p>All &quot;AnyTemplate&quot; drivers are designed to be used the same way. For general usage instructions, see the documentation of CGI::Application::Plugin::AnyTemplate.</p> <h2>EMBEDDED COMPONENT SYNTAX (Petal)</h2>
<p><b>Note that for embedding component to work properly in Petal, you need to enclose</b> <b>the contents of the included file in tags, such as </b><b>&quot;&lt;span&gt;&quot;</b><b> tags.</b></p>

<pre>    &lt;span&gt;
    var: &lt;span petal:replace=&quot;var&quot;&gt;&lt;/span&gt;
    &lt;/span&gt;
</pre>
<p>The &quot;Petal&quot; syntax for embedding components is:</p>

<pre>    &lt;span tal:replace=&quot;structure CGIAPP/embed 'some_run_mode' some_param1 some_param2 'some literal string 3'&quot;&gt;
        this text gets replaced by the output of some_run_mode
    &lt;/span&gt;
</pre>
<p>This can be overridden by the following configuration variables:</p>

<pre>    embed_tag_name       # default 'CGIAPP'
</pre>
<p>For instance by setting the following values in your configuration file:</p>

<pre>    embed_tag_name       'MYAPP'
</pre>
<p>Then the embedded component tag will look like:</p>

<pre>    &lt;span tal:replace=&quot;structure MYAPP/embed 'some_run_mode'&quot;&gt;
        this text gets replaced by the output of some_run_mode
    &lt;/span&gt;
</pre>
<p>Note that when creating documents to be included as components, they must be complete XML documents.</p> <h2>CONFIGURATION</h2>
<p>The CGI::Application::Plugin::AnyTemplate::Driver::Petal driver accepts the following config parameters:</p>
<dl> 
<dt>embed_tag_name</dt> 
<dd>The name of the tag used for embedding components. Defaults to &quot;CGIAPP&quot;.</dd> 
<dt>template_extension</dt> 
<dd>If &quot;auto_add_template_extension&quot; is true, then CGI::Application::Plugin::AnyTemplate will append the value of &quot;template_extension&quot; to &quot;filename&quot;. By default the &quot;template_extension&quot; is &quot;.xhtml&quot;.</dd> 
<dt>emulate_associate_query</dt> 
<dd><b>This feature is now deprecated and will be removed in a future release.</b> <p>If this config parameter is true, then CGI::Application::Plugin::AnyTemplate::Driver::Petal will copy all of the webapp's query params into the template.</p> <p>This is similar to what would happen if you used HTML::Template's &quot;associate&quot; feature with the webapp's query object:</p>  <pre>    my $driver = HTML::Template-&gt;new(
        associate =&gt; $self-&gt;query,
    );
    </pre> <p>By default &quot;emulate_associate_query&quot; is false.</p> </dd>
</dl>
<p>All other configuration parameters are passed on unchanged to Petal.</p> <h3>required_modules</h3>
<p>The &quot;required_modules&quot; function returns the modules required for this driver to operate. In this case: &quot;Petal&quot;.</p> <h2>DRIVER METHODS</h2>
<dl> 
<dt>initialize</dt> 
<dd>Initializes the Petal driver. See the docs for CGI::Application::Plugin::AnyTemplate::Base for details.</dd> 
<dt>render_template</dt> 
<dd>Fills the Petal object with &quot;$self-&gt;param&quot; <p>If the param &quot;emulate_associate_query&quot; is true, then set params for each of $self-&gt;{'webapp'}-&gt;query, mimicking HTML::Template's associate mechanism.</p> <p>Also set up a CGI::Application::Plugin::AnyTemplate::ComponentHandler object so that the &quot;CGIAPP.embed&quot; callback will work.</p> <p>Returns the output of the filled template as a string reference.</p> <p>See the docs for CGI::Application::Plugin::AnyTemplate::Base for details.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<pre>    CGI::Application::Plugin::AnyTemplate
    CGI::Application::Plugin::AnyTemplate::Base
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
</pre> <h2>AUTHOR</h2>
<p>Michael Graham, &quot;&lt;mgraham@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005 Michael Graham, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
