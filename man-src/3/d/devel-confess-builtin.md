---
title: "Devel::Confess::Builtin(3)"
name: "devel-confess-builtin"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-confess-builtin/"
description: "Devel::Confess::Builtin – Enable built in stack traces on exception objects"
---

<p>Devel::Confess::Builtin – Enable built in stack traces on exception objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Devel::Confess::Builtin;
  use Exception::Class 'MyException';
  MyException-&gt;throw; # includes stack trace</code></pre><h2>DESCRIPTION</h2>
<p>Many existing exception module can provide stack traces, but this is often not the default setting. This module will force as many modules as possible to include stack traces by default. It can be loaded before or after the exception modules, and it will still function.</p>
<p>For supported modules, it will also prevent Devel::Confess from attaching its own stack traces.</p> <h2>SUPPORTED MODULES</h2>
<ul> <li>Exception::Class</li> <li>Ouch</li> <li>Class::Throwable</li> <li>Exception::Base</li>
</ul> <h2>CAVEATS</h2>
<p>This module relies partly on the internal implementation of the modules it effects. Future updates to the modules could break or be broken by this module.</p>
