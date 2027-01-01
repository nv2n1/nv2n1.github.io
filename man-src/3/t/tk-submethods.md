---
title: "Tk::Submethods(3)"
name: "tk-submethods"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-submethods/"
description: "Tk::Submethods – add aliases for tk sub-commands"
---

<p>Tk::Submethods – add aliases for tk sub-commands</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tk::Submethods ( 'command1' =&gt; [qw(sub1 sub2 sub3)],
                       'command2' =&gt; [qw(sub1 sub2 sub3)]);</code></pre><h2>DESCRIPTION</h2>
<p>Creates &quot;-&gt;commandSub(...)&quot; as an alias for &quot;-&gt;command('sub',...)&quot; e.g. &quot;-&gt;grabRelease&quot; for &quot;-&gt;grab('release')&quot;.</p>
<p>For each command/subcommand pair this creates a closure with command and subcommand as bound lexical variables and assigns a reference to this to a 'glob' in the callers package.</p>
<p>Someday the sub-commands may be created directly in the C code.</p>
