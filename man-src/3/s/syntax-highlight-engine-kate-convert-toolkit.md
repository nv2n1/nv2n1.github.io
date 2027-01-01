---
title: "Syntax::Highlight::Engine::Kate::Convert::ToolKit(3)"
name: "syntax-highlight-engine-kate-convert-toolkit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-highlight-engine-kate-convert-toolkit/"
description: "Syntax::Highlight::Engine::Kate::Convert::ToolKit – helper routines, especially for generating highlight definitions from Kate's originals."
---

<p>Syntax::Highlight::Engine::Kate::Convert::ToolKit – helper routines, especially for generating highlight definitions from Kate's originals.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Syntax::Highlight::Engine::Kate::Convert::ToolKit;
  $hlfile = "/some/path/some-lang.xml";
  $toolkit = new Syntax::Highlight::Engine::Kate::Convert::ToolKit();
  # $toolkit-&gt;outcmd = sub { ... };  # optionally redefine bare output
  $outfile = $toolkit-&gt;register($hlfile);
  $toolkit-&gt;pmGenerate($outfile);</code></pre><h2>DESCRIPTION</h2>
<p>ToolKit module carries helper routines, notably conversion from native highlight definitions of Kate to the ones as used by Syntax::Highlight::Engine::Kate.</p>
<p>For convenience, such conversion process is wrapped into provided hl-kate-convert script.</p>
<p>This module requires XML::Dumper and XML::TokeParser which are not listed as dependencies of Syntax::Highlight::Engine::Kate.</p>
