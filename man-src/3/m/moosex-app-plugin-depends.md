---
title: "MooseX::App::Plugin::Depends(3)"
name: "moosex-app-plugin-depends"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-plugin-depends/"
description: "MooseX::App::Plugin::Depends – Adds dependent options"
---

<p>MooseX::App::Plugin::Depends – Adds dependent options</p> <h2>SYNOPSIS</h2>
<p>In your base class:</p><pre><code> package MyApp;
 use MooseX::App qw(Depends);
 
 use Moose::Util::TypeConstraints;
 option 'FileFormat' =&gt; (
   is  =&gt; 'ro',
   isa =&gt; enum( [qw(tsv csv xml)] ),
 );
 option 'WriteToFile' =&gt; (
   is       =&gt; 'ro',
   isa      =&gt; 'Bool',
   depends =&gt; [qw(FileFormat)],
 );</code></pre><p>In your script:</p><pre><code> #!/usr/bin/env perl
 use strict;
 use warnings;
 use MyApp;
 MyApp-&gt;new_with_options( WriteToFile =&gt; 1 );
 # generates Error
 # Option 'WriteToFile' requires 'FileFormat' to be defined
 MyApp-&gt;new_with_options( WriteToFile =&gt; 1, FileFormat =&gt; 'tsv );
 # generates no errors
 MyApp-&gt;new_with_options();
 # generates no errors</code></pre><h2>DESCRIPTION</h2>
<p>In many real-world scenarios, sets of options are, by design, needed to be specified together. This plugin adds the ability to create dependent options to your application, options that require one or more other options for your application to perform properly.</p>
