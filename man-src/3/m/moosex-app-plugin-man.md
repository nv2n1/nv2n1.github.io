---
title: "MooseX::App::Plugin::Man(3)"
name: "moosex-app-plugin-man"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-plugin-man/"
description: "MooseX::App::Plugin::Man – Adds a command to display the full manual"
---

<p>MooseX::App::Plugin::Man – Adds a command to display the full manual</p> <h2>SYNOPSIS</h2>
<p>In your base class:</p><pre><code> package MyApp;
 use MooseX::App qw(Man);</code></pre><p>In your shell</p><pre><code> bash$ myapp man somecommand</code></pre><h2>DESCRIPTION</h2>
<p>This plugin adds a command to display the full manpage/perldoc of your application.</p>
