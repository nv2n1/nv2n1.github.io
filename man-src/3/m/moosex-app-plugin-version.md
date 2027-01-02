---
title: "MooseX::App::Plugin::Version(3)"
name: "moosex-app-plugin-version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-plugin-version/"
description: "MooseX::App::Plugin::Version – Adds a command to display the version and license of your application"
---

<p>MooseX::App::Plugin::Version – Adds a command to display the version and license of your application</p> <h2>SYNOPSIS</h2>
<p>In your base class:</p><pre><code> package MyApp;
 use MooseX::App qw(Version);</code></pre><p>In your shell</p><pre><code> bash$ myapp version
 VERSION
     MyApp version 2.1
     MooseX::App version 1.08
     Perl version 5.16.2
 
 LICENSE
     This library is free software and may be distributed under the same terms
     as perl itself.</code></pre><h2>DESCRIPTION</h2>
<p>This plugin adds a command to display the version of your application, MooseX::App and perl.</p>
<p>Furthermore it tries to parse the Pod of the base class and extract LICENSE, AUTHOR and COPYRIGHT sections</p>
