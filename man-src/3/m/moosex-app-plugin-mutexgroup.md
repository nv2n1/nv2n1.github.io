---
title: "MooseX::App::Plugin::MutexGroup(3)"
name: "moosex-app-plugin-mutexgroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-plugin-mutexgroup/"
description: "MooseX::App::Plugin::MutexGroup – Adds mutually exclusive options"
---

<p>MooseX::App::Plugin::MutexGroup – Adds mutually exclusive options</p> <h2>SYNOPSIS</h2>
<p>In your base class:</p><pre><code> package MyApp;
 use MooseX::App qw(MutexGroup);
 
 option 'UseAmmonia' =&gt; (
   is         =&gt; 'ro',
   isa        =&gt; 'Bool',
   mutexgroup =&gt; 'NonMixableCleaningChemicals',
 );
 
 option 'UseChlorine' =&gt; (
   is         =&gt; 'ro',
   isa        =&gt; 'Bool',
   mutexgroup =&gt; 'NonMixableCleaningChemicals'
 );</code></pre><p>In your script:</p><pre><code> #!/usr/bin/env perl
 
 use strict;
 use warnings;
 
 use MyApp;
 
 MyApp-&gt;new_with_options( UseAmmonia =&gt; 1, UseChlorine =&gt; 1 );
 # generates Error
 # More than one attribute from mutexgroup NonMixableCleaningChemicals('UseAmmonia','UseChlorine') *cannot* be specified
 
 MyApp-&gt;new_with_options();
 # generates Error
 # One attribute from mutexgroup NonMixableCleaningChemicals('UseAmmonia','UseChlorine') *must* be specified
 
 MyApp-&gt;new_with_options( UseAmmonia =&gt; 1 );
 # generates no errors
 
 MyApp-&gt;new_with_options( UseChlorine =&gt; 1 );
 # generates no errors</code></pre><h2>DESCRIPTION</h2>
<p>This plugin adds mutually exclusive options to your application. In the current implementation, all defined MutexGroups *must* have exactly one initialized option. This means that there is an implicit requiredness of one option from each MutexGroup.</p>
