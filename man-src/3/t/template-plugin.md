---
title: "Template::Plugin(3)"
name: "template-plugin"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin/"
description: "Template::Plugin – Base class for Template Toolkit plugins"
---

<p>Template::Plugin – Base class for Template Toolkit plugins</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyOrg::Template::Plugin::MyPlugin;
    use base qw( Template::Plugin );
    use Template::Plugin;
    use MyModule;
    sub new {
        my $class   = shift;
        my $context = shift;
        bless {
            ...
        }, $class;
    }</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;plugin&quot; for the Template Toolkit is simply a Perl module which exists in a known package location (e.g. &quot;Template::Plugin::*&quot;) and conforms to a regular standard, allowing it to be loaded and used automatically.</p>
<p>The &quot;Template::Plugin&quot; module defines a base class from which other plugin modules can be derived. A plugin does not have to be derived from Template::Plugin but should at least conform to its object-oriented interface.</p>
<p>It is recommended that you create plugins in your own package namespace to avoid conflict with toolkit plugins. e.g.</p>

<pre>    package MyOrg::Template::Plugin::FooBar;
</pre>
<p>Use the PLUGIN_BASE option to specify the namespace that you use. e.g.</p>

<pre>    use Template;
    my $template = Template-&gt;new({
        PLUGIN_BASE =&gt; 'MyOrg::Template::Plugin',
    });
</pre> <h2>METHODS</h2>
<p>The following methods form the basic interface between the Template Toolkit and plugin modules.</p> <h3>load($context)</h3>
<p>This method is called by the Template Toolkit when the plugin module is first loaded. It is called as a package method and thus implicitly receives the package name as the first parameter. A reference to the Template::Context object loading the plugin is also passed. The default behaviour for the load() method is to simply return the class name. The calling context then uses this class name to call the new() package method.</p>

<pre>    package MyPlugin;
    sub load {               # called as MyPlugin-&gt;load($context)
        my ($class, $context) = @_;
        return $class;       # returns 'MyPlugin'
    }
</pre> <h3>new($context, @params)</h3>
<p>This method is called to instantiate a new plugin object for the &quot;USE&quot; directive. It is called as a package method against the class name returned by <b>load()</b>. A reference to the Template::Context object creating the plugin is passed, along with any additional parameters specified in the &quot;USE&quot; directive.</p>

<pre>    sub new {                # called as MyPlugin-&gt;new($context)
        my ($class, $context, @params) = @_;
        bless {
            _CONTEXT =&gt; $context,
        }, $class;           # returns blessed MyPlugin object
    }
</pre> <h3>error($error)</h3>
<p>This method, inherited from the Template::Base module, is used for reporting and returning errors. It can be called as a package method to set/return the $ERROR package variable, or as an object method to set/return the object &quot;_ERROR&quot; member. When called with an argument, it sets the relevant variable and returns &quot;undef.&quot; When called without an argument, it returns the value of the variable.</p>

<pre>    package MyPlugin;
    use base 'Template::Plugin';
    sub new {
        my ($class, $context, $dsn) = @_;
        return $class-&gt;error('No data source specified')
            unless $dsn;
        bless {
            _DSN =&gt; $dsn,
        }, $class;
    }
    package main;
    my $something = MyPlugin-&gt;new()
        || die MyPlugin-&gt;error(), &quot;\n&quot;;
    $something-&gt;do_something()
        || die $something-&gt;error(), &quot;\n&quot;;
</pre> <h2>DEEPER MAGIC</h2>
<p>The Template::Context object that handles the loading and use of plugins calls the <b>new()</b> and <b>error()</b> methods against the package name returned by the <b>load()</b> method. In pseudo-code terms looks something like this:</p>

<pre>    $class  = MyPlugin-&gt;load($context);       # returns 'MyPlugin'
    $object = $class-&gt;new($context, @params)  # MyPlugin-&gt;new(...)
        || die $class-&gt;error();               # MyPlugin-&gt;error()
</pre>
<p>The <b>load()</b> method may alternately return a blessed reference to an object instance. In this case, <b>new()</b> and <b>error()</b> are then called as <i>object</i> methods against that prototype instance.</p>

<pre>    package YourPlugin;
    sub load {
        my ($class, $context) = @_;
        bless {
            _CONTEXT =&gt; $context,
        }, $class;
    }
    sub new {
        my ($self, $context, @params) = @_;
        return $self;
    }
</pre>
<p>In this example, we have implemented a 'Singleton' plugin. One object gets created when <b>load()</b> is called and this simply returns itself for each call to <b>new()</b>.</p>
<p>Another implementation might require individual objects to be created for every call to <b>new()</b>, but with each object sharing a reference to some other object to maintain cached data, database handles, etc. This pseudo-code example demonstrates the principle.</p>

<pre>    package MyServer;
    sub load {
        my ($class, $context) = @_;
        bless {
            _CONTEXT =&gt; $context,
            _CACHE   =&gt; { },
        }, $class;
    }
    sub new {
        my ($self, $context, @params) = @_;
        MyClient-&gt;new($self, @params);
    }
    sub add_to_cache   { ... }
    sub get_from_cache { ... }
    package MyClient;
    sub new {
        my ($class, $server, $blah) = @_;
        bless {
            _SERVER =&gt; $server,
            _BLAH   =&gt; $blah,
        }, $class;
    }
    sub get {
        my $self = shift;
        $self-&gt;{ _SERVER }-&gt;get_from_cache(@_);
    }
    sub put {
        my $self = shift;
        $self-&gt;{ _SERVER }-&gt;add_to_cache(@_);
    }
</pre>
<p>When the plugin is loaded, a &quot;MyServer&quot; instance is created. The <b>new()</b> method is called against this object which instantiates and returns a &quot;MyClient&quot; object, primed to communicate with the creating &quot;MyServer&quot;.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template, Template::Plugins, Template::Context</p>
