---
title: "Tk::CodeText::Pod(3)"
name: "tk-codetext-pod"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-codetext-pod/"
description: "Tk::CodeText::Pod – a Plugin for syntax highlighting of pod files."
---

<p>Tk::CodeText::Pod – a Plugin for syntax highlighting of pod files.</p> <h2>SYNOPSIS</h2>
<pre><code> require Tk::CodeText::Pod;
 my $sh = new Tk::CodeText::Pod([
    ['Text'],
    ['Bold', -font =&gt; [-weight =&gt; 'bold']],
    ['Italic', -font =&gt; [-slant =&gt; 'italic']],
    ['Exact', -foreground =&gt; 'brown'],
    ['Command', -foreground =&gt; 'orange'],
    ['Space', -background =&gt; 'beige'],
    ['Tab', -background =&gt; 'pale green'],
 ]);</code></pre><h2>DESCRIPTION</h2>
<p>Tk::CodeText::Pod is a plugin module that provides syntax highlighting for pod files to a Tk::CodeText text widget.</p>
<p>It inherits Tk::CodeText::Template. See also there.</p> <h2>METHODS</h2>
<dl> 
<dt><b>highlight</b>(<i>$string</i><i></i>);</dt> 
<dd>returns a list of string snippets and tags that can be inserted in a Tk::Text like widget instantly.</dd> 
<dt><b>syntax</b></dt> 
<dd>returns 'Pod'.</dd>
</dl> <h2>AUTHOR</h2>
<p>Hans Jeuken (haje@toneel.demon.nl)</p> <h2>BUGS</h2>
<p>Unknown</p>
