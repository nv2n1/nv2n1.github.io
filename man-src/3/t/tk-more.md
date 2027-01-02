---
title: "Tk::More(3)"
name: "tk-more"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-more/"
description: "Tk::More – a 'more' or 'less' like text widget"
---

<p>Tk::More – a 'more' or 'less' like text widget</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::More;
    $more = $parent-&gt;More(...text widget options ...);
    $more-&gt;Load(FILENAME);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tk::More</b> is a readonly text widget with additional key bindings as found in UNI* command line tools &quot;more&quot; or &quot;less&quot;. As in &quot;more&quot; an additional status/command line is added at the bottom.</p> <h2>ADDITIONAL BINDINGS</h2>
<dl> 
<dt>Key-g or Home</dt> 
<dd>goto beginning of file</dd> 
<dt>Key-G or End</dt> 
<dd>goto end of file</dd> 
<dt>Key-f or Next</dt> 
<dd>forward screen</dd> 
<dt>Key-b or Prior</dt> 
<dd>backward screen</dd> 
<dt>Key-k or Up</dt> 
<dd>up one line</dd> 
<dt>Key-j or Down</dt> 
<dd>down one line</dd> 
<dt>Key-/</dt> 
<dd>search forward</dd> 
<dt>Key-?</dt> 
<dd>search backward</dd> 
<dt>Key-n</dt> 
<dd>find next match</dd> 
<dt>Key-N</dt> 
<dd>find previous match</dd> 
<dt>Key-u</dt> 
<dd>up half screen</dd> 
<dt>Key-d</dt> 
<dd>down half screen</dd> 
<dt>Key-Return</dt> 
<dd>down one line</dd> 
<dt>Key-h</dt> 
<dd>invoke help window</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>Name: <b>fixedFont</b></dt> 
 
<dt>Class: <b>FixedFont</b></dt> 
 
<dt>Switch: <b>-font</b></dt> 
<dd>Set the font of the viewer widget. This is by default a fixed font.</dd> 
<dt>Name: <b>searchCase</b></dt> 
 
<dt>Class: <b>SearchCase</b></dt> 
 
<dt>Switch: <b>-searchcase</b></dt> 
<dd>Set if searching should be done case-insensitive. Defaults to true.</dd> 
<dt>Switch: <b>-helpcommand</b></dt> 
<dd>Sets the command for the &quot;h&quot; (help) key.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>Load($file, %args)</dt> 
<dd>Load <i></i><i>$file</i><i></i> into the widget. <i></i><i>%args</i><i></i> may be one of the following</dd>
</dl> <dl> 
<dt>-encoding =&gt; <i></i><i>$encoding</i><i></i></dt> 
<dd>Assume the encoding of the file to be <i></i><i>$encoding</i><i></i>. If none is given, then assume no encoding (which is equivalent to iso-8859-1).</dd>
</dl> 
<dl> 
<dt>AddQuitBindings</dt> 
<dd>Convenience method to add the bindinds Key-q and Control-Key-q to close the Toplevel window containing this More widget.</dd>
</dl> <h2>BUGS</h2>
<p>Besides that most of more bindings are not implemented. This bugs me most (high to low priority):</p>
<p>* better status line implementation</p>
<p>* Cursor movement: up/down move displayed area regardless where <br/> insert cursor is</p>
<p>* add History, Load, Search (also as popup menu)</p> <h2>SEE ALSO</h2>
<p>Tk::ROText, <b><a href="/docs/linux/man/1-more/">more</a></b>(1), tkmore, <b><a href="/docs/linux/man/1-less/">less</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Achim Bohnet &lt;<i>ach@mpe.mpg.de</i>&gt;</p>
<p>Currently maintained by Slaven Rezic &lt;<i>slaven@rezic.de</i>&gt;.</p>
<p>Copyright (c) 1997-1998 Achim Bohnet. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
