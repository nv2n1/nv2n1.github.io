---
title: "MooseX::App::Role(3)"
name: "moosex-app-role"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-role/"
description: "MooseX::App::Role – Define attributes in a role"
---

<p>MooseX::App::Role – Define attributes in a role</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Role::SomeRole;
 
 use MooseX::App::Role; # Alo loads Moose::Role
 
 option 'testattr' =&gt; (
    isa             =&gt; 'rw',
    cmd_tags        =&gt; [qw(Important! Nice))],
 );</code></pre><h2>DESCRIPTION</h2>
<p>Enables the 'option' and 'parameter' keywords in your roles.</p>
<p>Alternatively you can also just use attribute traits:</p>

<pre> has 'testattr' =&gt; (
    isa             =&gt; 'rw',
    traits          =&gt; ['AppOption'],   # required
    cmd_type        =&gt; 'option',        # required
    cmd_tags        =&gt; [qw(Important! Nice))],
 );
</pre>
