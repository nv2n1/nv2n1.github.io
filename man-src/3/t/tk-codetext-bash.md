---
title: "Tk::CodeText::Bash(3)"
name: "tk-codetext-bash"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-codetext-bash/"
description: "Tk::CodeText::Bash – a Plugin for HTML syntax highlighting"
---

<p>Tk::CodeText::Bash – a Plugin for HTML syntax highlighting</p> <h2>SYNOPSIS</h2>
<pre><code> require Tk::CodeText::Bash;
 my $sh = new Tk::CodeText::Bash( [
        ['Text'],
   ['Tag', -foreground =&gt; 'brown'],
   ['Attr', -foreground =&gt; 'darkblue'],
   ['Comment', -foreground =&gt; 'lightblue'],
   ['Value', -foreground =&gt; 'orange'],
   ['String', -foreground =&gt; 'red'],
   ['SpChar', -foreground =&gt; 'magenta'],
 ]);</code></pre><h2>DESCRIPTION</h2>
<p>Tk::CodeText::Bash is a plugin module that provides syntax highlighting for Bash to a Tk::CodeText text widget.</p>
<p>It inherits Tk::CodeText::Template. See also there.</p> <h2>AUTHOR</h2>
<p>Hans Jeuken (haje@toneel.demon.nl)</p> <h2>BUGS</h2>
<p>Unknown</p>
