---
title: "Analizo::Command(3)"
name: "analizo-command"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-command/"
description: "Analizo::Command – global options for tools"
---

<p>Analizo::Command – global options for tools</p> <h2>DESCRIPTION</h2>
<p>Following the instructions from the App::Cmd::Tutorial we create this module to be a superclass of every analizo tool, in that way we can have global options to every analizo tool:</p>

<pre>  analizo &lt;tool&gt; --help
  analizo &lt;tool&gt; --usage
</pre>
<p>Any analizo tool should implement <b>validate()</b>, method which is called by <b>validate_args()</b> implemented here. See App::Cmd::Command for details about <b>validate_args()</b>.</p> <h2>COPYRIGHT AND AUTHORS</h2>
<p>See <b>analizo(1)</b>.</p>
