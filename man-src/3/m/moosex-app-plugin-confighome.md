---
title: "MooseX::App::Plugin::ConfigHome(3)"
name: "moosex-app-plugin-confighome"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-plugin-confighome/"
description: "MooseX::App::Plugin::ConfigHome – Config files in users home directory"
---

<p>MooseX::App::Plugin::ConfigHome – Config files in users home directory</p> <h2>SYNOPSIS</h2>
<p>In your base class:</p><pre><code> package MyApp;
 use MooseX::App qw(ConfigHome);</code></pre><h2>DESCRIPTION</h2>
<p>Works just like MooseX::App::Plugin::Config but assumes that the config file always resides in the user's home directory.</p>

<pre> ~/.${app-base}/config.(yml|xml|ini|...)
</pre>
