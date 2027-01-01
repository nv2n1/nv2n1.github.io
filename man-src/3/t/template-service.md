---
title: "Template::Service(3)"
name: "template-service"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-service/"
description: "Template::Service – General purpose template processing service"
---

<p>Template::Service – General purpose template processing service</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template::Service;
    my $service = Template::Service-&gt;new({
        PRE_PROCESS  =&gt; [ 'config', 'header' ],
        POST_PROCESS =&gt; 'footer',
        ERROR        =&gt; {
            user     =&gt; 'user/index.html',
            dbi      =&gt; 'error/database',
            default  =&gt; 'error/default',
        },
    });
    my $output = $service-&gt;process($template_name, \%replace)
        || die $service-&gt;error(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Template::Service&quot; module implements an object class for providing a consistent template processing service.</p>
<p>Standard header (PRE_PROCESS) and footer (POST_PROCESS) templates may be specified which are prepended and appended to all templates processed by the service (but not any other templates or blocks &quot;INCLUDE&quot;d or &quot;PROCESS&quot;ed from within). An ERROR hash may be specified which redirects the service to an alternate template file in the case of uncaught exceptions being thrown. This allows errors to be automatically handled by the service and a guaranteed valid response to be generated regardless of any processing problems encountered.</p>
<p>A default &quot;Template::Service&quot; object is created by the Template module. Any &quot;Template::Service&quot; options may be passed to the Template <b>new()</b> constructor method and will be forwarded to the Template::Service constructor.</p>

<pre>    use Template;
    my $template = Template-&gt;new({
        PRE_PROCESS  =&gt; 'header',
        POST_PROCESS =&gt; 'footer',
    });
</pre>
<p>Similarly, the &quot;Template::Service&quot; constructor will forward all configuration parameters onto other default objects (e.g. Template::Context) that it may need to instantiate.</p>
<p>A &quot;Template::Service&quot; object (or subclass) can be explicitly instantiated and passed to the Template <b>new()</b> constructor method as the SERVICE item.</p>

<pre>    use Template;
    use Template::Service;
    my $service = Template::Service-&gt;new({
        PRE_PROCESS  =&gt; 'header',
        POST_PROCESS =&gt; 'footer',
    });
    my $template = Template-&gt;new({
        SERVICE =&gt; $service,
    });
</pre>
<p>The &quot;Template::Service&quot; module can be sub-classed to create custom service handlers.</p>

<pre>    use Template;
    use MyOrg::Template::Service;
    my $service = MyOrg::Template::Service-&gt;new({
        PRE_PROCESS  =&gt; 'header',
        POST_PROCESS =&gt; 'footer',
        COOL_OPTION  =&gt; 'enabled in spades',
    });
    my $template = Template-&gt;new({
        SERVICE =&gt; $service,
    });
</pre>
<p>The Template module uses the Template::Config <b>service()</b> factory method to create a default service object when required. The $Template::Config::SERVICE package variable may be set to specify an alternate service module. This will be loaded automatically and its <b>new()</b> constructor method called by the <b>service()</b> factory method when a default service object is required. Thus the previous example could be written as:</p>

<pre>    use Template;
    $Template::Config::SERVICE = 'MyOrg::Template::Service';
    my $template = Template-&gt;new({
        PRE_PROCESS  =&gt; 'header',
        POST_PROCESS =&gt; 'footer',
        COOL_OPTION  =&gt; 'enabled in spades',
    });
</pre> <h2>METHODS</h2> <h3>new(\%config)</h3>
<p>The new() constructor method is called to instantiate a &quot;Template::Service&quot; object. Configuration parameters may be specified as a HASH reference or as a list of &quot;name =&gt; value&quot; pairs.</p>

<pre>    my $service1 = Template::Service-&gt;new({
        PRE_PROCESS  =&gt; 'header',
        POST_PROCESS =&gt; 'footer',
    });
    my $service2 = Template::Service-&gt;new( ERROR =&gt; 'error.html' );
</pre>
<p>The new() method returns a &quot;Template::Service&quot; object or &quot;undef&quot; on error. In the latter case, a relevant error message can be retrieved by the <b>error()</b> class method or directly from the $Template::Service::ERROR package variable.</p>

<pre>    my $service = Template::Service-&gt;new(\%config)
        || die Template::Service-&gt;error();
    my $service = Template::Service-&gt;new(\%config)
        || die $Template::Service::ERROR;
</pre> <h3>process($input, \%replace)</h3>
<p>The process() method is called to process a template specified as the first parameter, $input. This may be a file name, file handle (e.g. &quot;GLOB&quot; or &quot;IO::Handle&quot;) or a reference to a text string containing the template text. An additional hash reference may be passed containing template variable definitions.</p>
<p>The method processes the template, adding any PRE_PROCESS or POST_PROCESS templates defined, and returns the output text. An uncaught exception thrown by the template will be handled by a relevant ERROR handler if defined. Errors that occur in the PRE_PROCESS or POST_PROCESS templates, or those that occur in the main input template and aren't handled, cause the method to return &quot;undef&quot; to indicate failure. The appropriate error message can be retrieved via the <b>error()</b> method.</p>

<pre>    $service-&gt;process('myfile.html', { title =&gt; 'My Test File' })
        || die $service-&gt;error();
</pre> <h3><b>context()</b></h3>
<p>Returns a reference to the internal context object which is, by default, an instance of the Template::Context class.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>The following list summarises the configuration options that can be provided to the &quot;Template::Service&quot; <b>new()</b> constructor. Please consult Template::Manual::Config for further details and examples of each configuration option in use.</p> <h3>PRE_PROCESS, POST_PROCESS</h3>
<p>The PRE_PROCESS and POST_PROCESS options may be set to contain the name(s) of template files which should be processed immediately before and/or after each template. These do not get added to templates processed into a document via directives such as &quot;INCLUDE&quot; &quot;PROCESS&quot;, &quot;WRAPPER&quot;, etc.</p>

<pre>    my $service = Template::Service-&gt;new({
        PRE_PROCESS  =&gt; 'header',
        POST_PROCESS =&gt; 'footer',
    };
</pre>
<p>Multiple templates may be specified as a reference to a list. Each is processed in the order defined.</p>

<pre>    my $service = Template::Service-&gt;new({
        PRE_PROCESS  =&gt; [ 'config', 'header' ],
        POST_PROCESS =&gt; 'footer',
    };
</pre> <h3>PROCESS</h3>
<p>The PROCESS option may be set to contain the name(s) of template files which should be processed instead of the main template passed to the &quot;Template::Service&quot; <b>process()</b> method. This can be used to apply consistent wrappers around all templates, similar to the use of PRE_PROCESS and POST_PROCESS templates.</p>

<pre>    my $service = Template::Service-&gt;new({
        PROCESS  =&gt; 'content',
    };
    # processes 'content' instead of 'foo.html'
    $service-&gt;process('foo.html');
</pre>
<p>A reference to the original template is available in the &quot;template&quot; variable. Metadata items can be inspected and the template can be processed by specifying it as a variable reference (i.e. prefixed by '&quot;$&quot;') to an &quot;INCLUDE&quot;, &quot;PROCESS&quot; or &quot;WRAPPER&quot; directive.</p>
<p>Example &quot;PROCESS&quot; template:</p>

<pre>    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;[% template.title %]&lt;/title&gt;
      &lt;/head&gt;
      &lt;body&gt;
      [% PROCESS $template %]
      &lt;/body&gt;
    &lt;/html&gt;
</pre> <h3>ERROR</h3>
<p>The ERROR (or &quot;ERRORS&quot; if you prefer) configuration item can be used to name a single template or specify a hash array mapping exception types to templates which should be used for error handling. If an uncaught exception is raised from within a template then the appropriate error template will instead be processed.</p>
<p>If specified as a single value then that template will be processed for all uncaught exceptions.</p>

<pre>    my $service = Template::Service-&gt;new({
        ERROR =&gt; 'error.html'
    });
</pre>
<p>If the ERROR or ERRORS item is a hash reference the keys are assumed to be exception types and the relevant template for a given exception will be selected. A &quot;default&quot; template may be provided for the general case.</p>

<pre>    my $service = Template::Service-&gt;new({
        ERRORS =&gt; {
            user     =&gt; 'user/index.html',
            dbi      =&gt; 'error/database',
            default  =&gt; 'error/default',
        },
    });
</pre> <h3>AUTO_RESET</h3>
<p>The AUTO_RESET option is set by default and causes the local &quot;BLOCKS&quot; cache for the Template::Context object to be reset on each call to the Template <b>process()</b> method. This ensures that any &quot;BLOCK&quot;s defined within a template will only persist until that template is finished processing.</p> <h3>DEBUG</h3>
<p>The DEBUG option can be used to enable debugging messages from the &quot;Template::Service&quot; module by setting it to include the &quot;DEBUG_SERVICE&quot; value.</p>

<pre>    use Template::Constants qw( :debug );
    my $template = Template-&gt;new({
        DEBUG =&gt; DEBUG_SERVICE,
    });
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template, Template::Context</p>
