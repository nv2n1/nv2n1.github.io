---
title: "MooseX::App::Plugin::BashCompletion(3)"
name: "moosex-app-plugin-bashcompletion"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-plugin-bashcompletion/"
description: "MooseX::App::Plugin::BashCompletion – Bash completion for your MooseX::App applications"
---

<p>MooseX::App::Plugin::BashCompletion – Bash completion for your MooseX::App applications</p> <h2>SYNOPSIS</h2>
<p>In your base class:</p><pre><code> package MyApp;
 use MooseX::App qw(BashCompletion);</code></pre><p>In your shell</p><pre><code> bash$ myapp bash_completion &gt; myapp-complete.sh
 bash$ source myapp-complete.sh</code></pre><h2>DESCRIPTION</h2>
<p>This plugin generates a bash completion definition for your application.</p> <h2>SEE ALSO</h2>
<p>MooseX::App::Cmd::Command::BashComplete</p>
