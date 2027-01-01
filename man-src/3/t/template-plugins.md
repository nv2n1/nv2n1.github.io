---
title: "Template::Plugins(3)"
name: "template-plugins"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugins/"
description: "Template::Plugins – Plugin provider module"
---

<p>Template::Plugins – Plugin provider module</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template::Plugins;
    $plugin_provider = Template::Plugins-&gt;new(\%options);
    ($plugin, $error) = $plugin_provider-&gt;fetch($name, @args);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Template::Plugins&quot; module defines a provider class which can be used to load and instantiate Template Toolkit plugin modules.</p> <h2>METHODS</h2> <h3>new(\%params)</h3>
<p>Constructor method which instantiates and returns a reference to a &quot;Template::Plugins&quot; object. A reference to a hash array of configuration items may be passed as a parameter. These are described below.</p>
<p>Note that the Template front-end module creates a &quot;Template::Plugins&quot; provider, passing all configuration items. Thus, the examples shown below in the form:</p>

<pre>    $plugprov = Template::Plugins-&gt;new({
        PLUGIN_BASE =&gt; 'MyTemplate::Plugin',
        LOAD_PERL   =&gt; 1,
        ...
    });
</pre>
<p>can also be used via the Template module as:</p>

<pre>    $ttengine = Template-&gt;new({
        PLUGIN_BASE =&gt; 'MyTemplate::Plugin',
        LOAD_PERL   =&gt; 1,
        ...
    });
</pre>
<p>as well as the more explicit form of:</p>

<pre>    $plugprov = Template::Plugins-&gt;new({
        PLUGIN_BASE =&gt; 'MyTemplate::Plugin',
        LOAD_PERL   =&gt; 1,
        ...
    });
    $ttengine = Template-&gt;new({
        LOAD_PLUGINS =&gt; [ $plugprov ],
    });
</pre> <h3>fetch($name, @args)</h3>
<p>Called to request that a plugin of a given name be provided. The relevant module is first loaded (if necessary) and the <b>load()</b> class method called to return the factory class name (usually the same package name) or a factory object (a prototype). The <b>new()</b> method is then called as a class or object method against the factory, passing all remaining parameters.</p>
<p>Returns a reference to a new plugin object or &quot;($error, STATUS_ERROR)&quot; on error. May also return &quot;(undef, STATUS_DECLINED)&quot; to decline to serve the request. If &quot;TOLERANT&quot; is set then all errors will be returned as declines.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>The following list summarises the configuration options that can be provided to the &quot;Template::Plugins&quot; <b>new()</b> constructor. Please consult Template::Manual::Config for further details and examples of each configuration option in use.</p> <h3>PLUGINS</h3>
<p>The PLUGINS option can be used to provide a reference to a hash array that maps plugin names to Perl module names.</p>

<pre>    my $plugins = Template::Plugins-&gt;new({
        PLUGINS =&gt; {
            cgi =&gt; 'MyOrg::Template::Plugin::CGI',
            foo =&gt; 'MyOrg::Template::Plugin::Foo',
            bar =&gt; 'MyOrg::Template::Plugin::Bar',
        },
    });
</pre> <h3>PLUGIN_BASE</h3>
<p>If a plugin is not defined in the PLUGINS hash then the PLUGIN_BASE is used to attempt to construct a correct Perl module name which can be successfully loaded.</p>

<pre>    # single value PLUGIN_BASE
    my $plugins = Template::Plugins-&gt;new({
        PLUGIN_BASE =&gt; 'MyOrg::Template::Plugin',
    });
    # multiple value PLUGIN_BASE
    my $plugins = Template::Plugins-&gt;new({
        PLUGIN_BASE =&gt; [   'MyOrg::Template::Plugin',
                           'YourOrg::Template::Plugin'  ],
    });
</pre> <h3>LOAD_PERL</h3>
<p>The LOAD_PERL option can be set to allow you to load regular Perl modules (i.e. those that don't reside in the &quot;Template::Plugin&quot; or another user-defined namespace) as plugins.</p>
<p>If a plugin cannot be loaded using the PLUGINS or PLUGIN_BASE approaches then, if the LOAD_PERL is set, the provider will make a final attempt to load the module without prepending any prefix to the module path.</p>
<p>Unlike regular plugins, modules loaded using LOAD_PERL do not receive a Template::Context reference as the first argument to the new() constructor method.</p> <h3>TOLERANT</h3>
<p>The TOLERANT flag can be set to indicate that the &quot;Template::Plugins&quot; module should ignore any errors encountered while loading a plugin and instead return &quot;STATUS_DECLINED&quot;.</p> <h3>DEBUG</h3>
<p>The DEBUG option can be used to enable debugging messages for the &quot;Template::Plugins&quot; module by setting it to include the &quot;DEBUG_PLUGINS&quot; value.</p>

<pre>    use Template::Constants qw( :debug );
    my $template = Template-&gt;new({
        DEBUG =&gt; DEBUG_FILTERS | DEBUG_PLUGINS,
    });
</pre> <h2>TEMPLATE TOOLKIT PLUGINS</h2>
<p>Please see Template::Manual::Plugins For a complete list of all the plugin modules distributed with the Template Toolkit.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Manual::Plugins, Template::Plugin, Template::Context, Template.</p>
