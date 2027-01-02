---
title: "MooseX::App::Plugin::Typo(3)"
name: "moosex-app-plugin-typo"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-plugin-typo/"
description: "MooseX::App::Plugin::Typo – Handle typos in command names"
---

<p>MooseX::App::Plugin::Typo – Handle typos in command names</p> <h2>SYNOPSIS</h2>
<p>In your base class:</p><pre><code> package MyApp;
 use MooseX::App qw(Typo);</code></pre><p>In your shell</p><pre><code> bash$ myapp pusl
 Ambiguous command 'pusl'
 Which command did you mean?
 * push
 * pull</code></pre><h2>DESCRIPTION</h2>
<p>This plugin tries to handle typos in command names</p>
