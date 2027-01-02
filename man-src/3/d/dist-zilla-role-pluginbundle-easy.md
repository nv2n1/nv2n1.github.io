---
title: "Dist::Zilla::Role::PluginBundle::Easy(3)"
name: "dist-zilla-role-pluginbundle-easy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-pluginbundle-easy/"
description: "Dist::Zilla::Role::PluginBundle::Easy – something that bundles a bunch of plugins easily"
---

<p>Dist::Zilla::Role::PluginBundle::Easy – something that bundles a bunch of plugins easily</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<pre><code>  package Dist::Zilla::PluginBundle::Example;
  use Moose;
  with 'Dist::Zilla::Role::PluginBundle::Easy';
  sub configure {
    my $self = shift;
    $self-&gt;add_plugins('VersionFromModule');
    $self-&gt;add_bundle('Basic');
  }</code></pre><h2>DESCRIPTION</h2>
<p>This role builds upon the PluginBundle role, adding methods to take most of the grunt work out of creating a bundle. It supplies the &quot;bundle_config&quot; method for you. In exchange, you must supply a &quot;configure&quot; method, which will store the bundle's configuration in the &quot;plugins&quot; attribute by calling &quot;add_plugins&quot; and/or &quot;add_bundle&quot;.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>This is the bundle name, taken from the Section passed to &quot;bundle_config&quot;.</p> <h3>payload</h3>
<p>This hashref contains the bundle's parameters (if any), taken from the Section passed to &quot;bundle_config&quot;.</p> <h3>plugins</h3>
<p>This arrayref contains the configuration that will be returned by &quot;bundle_config&quot;. You normally modify this by using the &quot;add_plugins&quot; and &quot;add_bundle&quot; methods.</p> <h2>METHODS</h2> <h3>add_plugins</h3>
<pre>  $self-&gt;add_plugins('Plugin1', [ Plugin2 =&gt; \%plugin2config ])
</pre>
<p>Use this method to add plugins to your bundle.</p>
<p>It is passed a list of plugin specifiers, which can be one of a few things:</p>
<ul> <li>a plugin moniker (like you might provide in your config file)</li> <li>an arrayref of: &quot;[ $moniker, $plugin_name, \%plugin_config ]&quot;</li>
</ul>
<p>In the case of an arrayref, both $plugin_name and &quot;\%plugin_config&quot; are optional.</p>
<p>The plugins are added to the config in the order given.</p> <h3>add_bundle</h3>
<pre>  $self-&gt;add_bundle(BundleName =&gt; \%bundle_config)
</pre>
<p>Use this method to add all the plugins from another bundle to your bundle. If you omit %bundle_config, an empty hashref will be supplied.</p> <h3>config_slice</h3>
<pre>  $hash_ref = $self-&gt;config_slice(arg1, { arg2 =&gt; 'plugin_arg2' })
</pre>
<p>Use this method to extract parameters from your bundle's &quot;payload&quot; so that you can pass them to a plugin or subsidiary bundle. It supports easy renaming of parameters, since a plugin may expect a parameter name that's too generic to be suitable for a bundle.</p>
<p>Each arg is either a key in &quot;payload&quot;, or a hashref that maps keys in &quot;payload&quot; to keys in the hash being constructed. If any specified key does not exist in &quot;payload&quot;, then it is omitted from the result.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
