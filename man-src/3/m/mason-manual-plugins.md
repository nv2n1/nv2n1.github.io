---
title: "Mason::Manual::Plugins(3)"
name: "mason-manual-plugins"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-manual-plugins/"
description: "Mason::Manual::Plugins – Mason plugins"
---

<p>Mason::Manual::Plugins – Mason plugins</p> <h2>DESCRIPTION</h2>
<p>A Mason plugin modifies behavior in one or more of Mason's main classes simultaneously, using Moose roles. Many Mason features, even some that might be considered &quot;core&quot;, are implemented with plugins.</p> <h2>FINDING PLUGINS</h2>
<p>By convention plugins live in the &quot;Mason::Plugin::*&quot; namespace, and plugin bundles live in the &quot;Mason::PluginBundle::*&quot; namespace. You can find both with this search:</p>

<pre>    http://search.cpan.org/search?query=Mason%3A%3APlugin&amp;mode=all
</pre> <h2>USING PLUGINS</h2>
<p>Pass a list of plugin specs to the Mason constructor:</p>

<pre>    Mason-&gt;new(plugins =&gt;
            [
             'OnePlugin', 
             'AnotherPlugin',
             '+My::Mason::Plugin::AThirdPlugin',
             '@APluginBundle',
             '+My::Mason::PluginBundle::AnotherBundle',
             '-PluginIDontLike',
            ]);
</pre>
<p>Each plugin spec can be one of the following;</p>
<ul> <li>A simple name, which will have &quot;Mason::Plugin::&quot; prepended to it.</li> <li>A bundle name, prefixed with '@', which will have &quot;Mason::PluginBundle::&quot; prepended to it.</li> <li>A full plugin or bundle class name prefixed with '+'.</li> <li>Any spec prefixed with '-', which means do not include these plugin(s) in the final list.</li>
</ul>
<p>See Mason::t::Plugins::test_plugin_specs in the Mason distribution for some examples.</p> <h2>DEFAULT PLUGINS</h2>
<p>Mason will always add the @Default bundle regardless of whether you pass your own list. You can remove individual default plugins that you don't like:</p>

<pre>    plugins =&gt; ['-DollarDot', ...]
</pre>
<p>or the whole list:</p>

<pre>    plugins =&gt; ['-@Default', ...]
</pre> <h2>CREATING PLUGINS</h2>
<p>Note: If you want to modify behavior for a particular application only, it might be more convenient to create subclasses.</p>
<p>A plugin consists of the main plugin class and one or more roles. The main class currently looks like this:</p>

<pre>    package Mason::Plugin::MyPlugin;
    use Moose;
    with 'Mason::Plugin';
    # Optional: declare other plugin dependencies
    method requires_plugins { qw(A @D) }
    1;
    __END__
    =pod
    =head1 NAME
    Mason::Plugin::MyPlugin - My plugin
    ....
</pre>
<p>Its main responsibilities are to include the role 'Mason::Plugin' and document itself. It may also specify a &quot;requires_plugins&quot; that returns a list of dependencies with the same syntax as the &quot;plugins&quot; parameter to &quot;Mason-&quot;new&gt;.</p>
<p>The real action is in the role classes, which live underneath, and each modify a single Mason class:</p>

<pre>    package Mason::Plugin::MyPlugin::Interp;
    use Mason::PluginRole;
    # Modify Mason::Interp
    ...
    package Mason::Plugin::MyPlugin::Compilation;
    use Mason::PluginRole;
    # Modify Mason::Compilation
    ...
</pre>
<p>When a plugin is applied, each of its roles will be automatically applied to the appropriate Mason class. For example, in the example above &quot;Mason::Plugin::MyPlugin::Interp&quot; and &quot;Mason::Plugin::MyPlugin::Compilation&quot; will be applied to Mason::Interp and Mason::Compilation respectively.</p> <h3>Pluggable Mason classes</h3>
<p>As of this writing the following Mason classes can be modified with plugins:</p>

<pre>    Mason::CodeCache
    Mason::Compilation
    Mason::Component
    Mason::Component::ClassMeta
    Mason::Component::Import
    Mason::Component::Moose
    Mason::Interp
    Mason::Request
    Mason::Result
</pre> <h3>Extra classes in plugin</h3>
<p>If you have extra classes in your plugin that aren't automatically providing a role to a Mason class, put them in &quot;Extra.pm&quot; or the &quot;Extra&quot; subdirectory, e.g.</p>

<pre>   package Mason::Plugin::MyPlugin::Extra::Utils;
   ...
</pre>
<p>That will ensure that your classname will not conflict with a future Mason class name.</p> <h2>CREATING PLUGIN BUNDLES</h2>
<p>A plugin bundle just collects one or more plugins and/or other bundles. It looks like this:</p>

<pre>    package Mason::PluginBundle::MyBundle
    use Moose;
    with 'Mason::PluginBundle';
    
    sub requires_plugins {
        return (
            'A',
            'B',
            '+My::Plugin::C',
            '@D',
            '+My::PluginBundle::E',
            );
    }
    
    1;
    
    __END__
    
    =pod
    
    =head1 NAME
    
    Mason::PluginBundle::MyBundle - My plugin bundle
    
    =head1 INCLUDED PLUGINS
    
    =over
    
    =item A
    =item B
    =item +My::Plugin::C
    =item @D
    =item +My::PluginBundle::E
    
    =back
    
    ....
</pre>
<p>The &quot;requires_plugins&quot; method returns a list of entries, with the same syntax as the &quot;plugins&quot; parameter to &quot;Mason-&quot;new&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Ricardo Signes &lt;rjbs@cpan.org&gt; for Dist::Zilla and Pod::Weaver, which got me thinking in plugins and lent the plugin and bundle name syntax.</p> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
