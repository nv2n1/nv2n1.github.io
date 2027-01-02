---
title: "tkmore(1)"
name: "tkmore"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tkmore/"
description: "tkmore – a Perl/Tk based pager"
---

<p>tkmore – a Perl/Tk based pager</p> <h2>SYNOPSIS</h2>
<pre><code>    tkmore [X11 options] [-i] [-encoding encoding] filename</code></pre><h2>DESCRIPTION</h2>
<p><b>tkmore</b> is a pager similar to <b><a href="/docs/linux/man/1-more/">more</a></b>(1) or <b><a href="/docs/linux/man/1-less/">less</a></b>(1).</p> <h3>OPTIONS</h3>
<p>Besides standard X11 options like &quot;-font&quot;, <b>tkmore</b> supports:</p>
<dl> 
<dt>-i</dt> 
<dd>Turn on case-insensitive search. Alias: &quot;-ignore-case&quot;.</dd> 
<dt>-encoding encoding</dt> 
<dd>Specify the encoding for the specified file and all subsequently loaded files. By default no encoding is assumed.</dd> 
<dt>-S</dt> 
<dd>Set wrap mode to <b>none</b>. The effect is similar like the &quot;-S&quot; option of &quot;less&quot;.</dd>
</dl> <h3>KEY BINDINGS</h3>
<p>For a list of key bindings, see &quot;ADDITIONAL BINDINGS&quot; in Tk::More.</p> <h2>AUTHOR</h2>
<p>Slaven Rezic</p> <h2>SEE ALSO</h2>
<p>Tk::More, <b><a href="/docs/linux/man/1-more/">more</a></b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1)</p>
