---
title: "MooseX::App::WritingPlugins(3)"
name: "moosex-app-writingplugins"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-writingplugins/"
description: "MooseX::App::WritingPlugins – Writing plugins for MooseX::App"
---

<p>MooseX::App::WritingPlugins – Writing plugins for MooseX::App</p> <h2>SYNOPSIS</h2>
<pre><code> package MooseX::App::Plugin::MyPlugin;
 
 use Moose::Role;
 
 sub plugin_metaroles {
     my ($self,$class) = @_;
     return {
         class   =&gt; ['MooseX::App::Plugin::MyPlugin::Meta::Class'],
     }
 }
 
 around 'initialize_command_class' =&gt; sub {
    ...
 };</code></pre><h2>DESCRIPTION</h2>
<p>Plugins are implemented as Moose roles and must reside in the MooseX::App::Plugin::* namespace. Metaclasses can be altered via the 'plugin_metaroles' callback method. Furthermore Moose method modifiers (around, after, before) can be used to alter the behaviour of MooseX::App or its meta classes.</p> <h2>CALLBACKS</h2> <h3>plugin_metaroles</h3>
<p>Optional callback method that should return a hash reference specifying which metaroles will be applied to the class metaclass and its contained metaclasses and helper classes.</p>
<p>Each key should in turn point to an array reference of role names.</p>
<p>It accepts the following keys:</p>
<ul> <li>class</li> <li>attribute</li> <li>method</li> <li>wrapped_method</li> <li>instance</li> <li>constructor</li> <li>destructor</li> <li>error</li>
</ul> <h2>METACLASSES</h2>
<p>Most of MooseX-App behaviour is implemented in metaclass roles. When writing plugins you will most likely need to alter/augument the behaviour of these roles. Implementation details can be found in the respective packages.</p>
<ul> <li>MooseX::App::Meta::Role::Class::Base is applied to the base metaclass</li> <li>MooseX::App::Meta::Role::Class::Command is applied to the command metaclass</li> <li>MooseX::App::Meta::Role::Attribute::Option is applied to all attributes in the base and command meta classes</li>
</ul>
