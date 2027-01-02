---
title: "Tk::CodeText::HTML(3)"
name: "tk-codetext-html"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-codetext-html/"
description: "Tk::CodeText::HTML – a Plugin for HTML syntax highlighting"
---

<p>Tk::CodeText::HTML – a Plugin for HTML syntax highlighting</p> <h2>SYNOPSIS</h2>
<pre><code> require Tk::CodeText::HTML;
 my $sh = new Tk::CodeText::HTML($textwidget, [
   ['Text'],
   ['Tag', -foreground =&gt; 'brown'],
   ['Attr', -foreground =&gt; 'darkblue'],
   ['Comment', -foreground =&gt; 'lightblue'],
   ['Value', -foreground =&gt; 'orange'],
   ['String', -foreground =&gt; 'red'],
   ['SpChar', -foreground =&gt; 'magenta'],
 ]);</code></pre><h2>DESCRIPTION</h2>
<p>Tk::CodeText::HTML is a plugin module that provides syntax highlighting for HTML to a Tk::CodeText text widget.</p>
<p>It works quite fine, but can use refinement and optimization.</p>
<p>It inherits Tk::CodeText::None. See also there.</p> <h2>METHODS</h2>
<dl> 
<dt><b>highlight</b>(<i>$string</i><i></i>);</dt> 
<dd>returns a list of string snippets and tags that can be inserted in a Tk::Text like widget instantly.</dd> 
<dt><b>syntax</b></dt> 
<dd>returns 'HTML'.</dd>
</dl> <h2>AUTHOR</h2>
<p>Hans Jeuken (haje@toneel.demon.nl)</p> <h2>BUGS</h2>
<p>Unknown</p>
