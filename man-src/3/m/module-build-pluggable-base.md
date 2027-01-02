---
title: "Module::Build::Pluggable::Base(3)"
name: "module-build-pluggable-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-build-pluggable-base/"
description: "Module::Build::Pluggable::Base – Base object for plugins"
---

<p>Module::Build::Pluggable::Base – Base object for plugins</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Module::Build::Plugin;
    use parent qw/Module::Build::Pluggable::Base/;</code></pre><h2>DESCRIPTION</h2>
<p>This is a abstract base class for Module::Build::Pluggable.</p> <h2>METHODS</h2>
<dl> 
<dt>$self-&gt;<b>builder_class()</b> : Str</dt> 
<dd>Get a class name for Module::Build's subclass. <p>You cannot call this method in &quot;HOOK_prepare&quot; and <b>HOOK_configure</b> phase.</p> </dd> 
<dt>$self-&gt;add_before_action_modifier($action_name: Str, $callback: Code)</dt> 
<dd> <pre>    $self-&gt;add_before_action_modifier('build' =&gt; \&amp;code);
    </pre> <p>Add a 'before' action method modifier.</p> <p>You need to call this method in &quot;HOOK_build&quot; phase.</p> </dd> 
<dt>$self-&gt;add_around_action_modifier($action_name: Str, $callback: Code)</dt> 
<dd> <pre>    $self-&gt;add_around_action_modifier('build' =&gt; \&amp;code);
    </pre> <p>Add a 'around' action method modifier.</p> <p>You need to call this method in &quot;HOOK_build&quot; phase.</p> </dd> 
<dt>$self-&gt;add_action($action_name: Str, $callback: Code)</dt> 
<dd>Add a new action for Module::Build. <p>You need to call this method in &quot;HOOK_build&quot; phase.</p> </dd> 
<dt>$self-&gt;build_requires($module_name:Str[, $version:Str])</dt> 
<dd>Add a build dependencies. <p>You need to call this method in &quot;HOOK_configure&quot; phase.</p> </dd> 
<dt>$self-&gt;configure_requires($module_name:Str[, $version:Str])</dt> 
<dd>Add a configure dependencies. <p>You need to call this method in &quot;HOOK_configure&quot; phase.</p> </dd> 
<dt>&quot;$self-&gt;log_info($msg: Str)&quot;</dt> 
<dd>Output log in INFO level.</dd> 
<dt>&quot;$self-&gt;log_warn($msg: Str)&quot;</dt> 
<dd>Output log in WARN level.</dd>
</dl>
