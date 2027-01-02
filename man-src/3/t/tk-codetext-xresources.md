---
title: "Tk::CodeText::Xresources(3)"
name: "tk-codetext-xresources"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-codetext-xresources/"
description: "Tk::CodeText::Xresources – a Plugin for xresources files syntax highlighting"
---

<p>Tk::CodeText::Xresources – a Plugin for xresources files syntax highlighting</p> <h2>SYNOPSIS</h2>
<pre><code> require Tk::CodeText::Xresources;
 my $sh = new Tk::CodeText::Xresources([
    ['Comment', -foreground =&gt; 'lightblue'],
    ['Path', -foreground =&gt; 'brown'],
    ['Command', -foreground =&gt; 'blue'],
    ['Separator', -foreground =&gt; 'darkblue'],
    ['Value', -foreground =&gt; 'orange'],
    ['False', -foreground =&gt; 'red'],
 ]);</code></pre><h2>DESCRIPTION</h2>
<p>Tk::CodeText::Xresources is a plugin module that provides syntax highlighting for xresources files to a Tk::CodeText text widget.</p>
<p>It inherits Tk::CodeText::Template. See also there.</p> <h2>METHODS</h2>
<dl> 
<dt><b>highlight</b>(<i>$string</i><i></i>);</dt> 
<dd>returns a list of string snippets and tags that can be inserted in a Tk::Text like widget instantly.</dd>
</dl> <h2>AUTHOR</h2>
<p>Hans Jeuken (haje@toneel.demon.nl)</p> <h2>BUGS</h2>
<p>Unknown</p>
