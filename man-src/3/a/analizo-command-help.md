---
title: "Analizo::Command::help(3)"
name: "analizo-command-help"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-command-help/"
description: "analizo-help – displays the help"
---

<p>analizo-help – displays the help</p> <h2>DESCRIPTION</h2>
<p>This module inherits from the App::Cmd::Command::help just to provide a way to displays the version, help and usage of the `analizo` script. For example:</p>

<pre>  analizo --version
  analizo --help
  analizo --usage
</pre>
<p>As documented in App::Cmd#default_command the `help` is the default command, it is called when the script `analizo` is executed without inform any command.</p>
<p>analizo help is part of the analizo suite.</p> <h2>COPYRIGHT AND AUTHORS</h2>
<p>See <b>analizo(1)</b>.</p>
