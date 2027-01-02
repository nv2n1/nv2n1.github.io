---
title: "frozen-bubble-editor(1)"
name: "frozen-bubble-editor"
section: "1"
letter: "f"
url: "/docs/linux/man/1-frozen-bubble-editor/"
description: "frozen-bubble-editor – a level editor for Frozen Bubble"
---

<p>frozen-bubble-editor – a level editor for Frozen Bubble</p> <h2>SYNOPSIS</h2>
<pre><code>    frozen-bubble-editor [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>This editor lets you manipulate level-sets, in which you can add, remove and modify levels thanks to a mouse-oriented interface (there are also many interesting keyboard shortcuts). The interface is very straightforward: click on the written planches on the left an right parts of the screen to perform the relevant actions, and on the level area to change the bubble color; use the &quot;void&quot; bubble (or right-click) to remove a bubble.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show command-line options summary</dd> 
<dt><b>-fs</b>, <b>--fullscreen</b></dt> 
<dd>start in fullscreen mode</dd> 
<dt><b>-ls</b> <i>FILENAME</i>, <b>--levelset</b> <i>FILENAME</i></dt> 
<dd>directly start with the specified levelset name</dd> 
<dt><b>-l</b> <i>NUMB</i>, <b>--level</b> <i>NUMB</i></dt> 
<dd>directly start the level number <i>NUMB</i></dd> 
<dt><b>-cb</b>, <b>--colourblind</b></dt> 
<dd>use special bubbles for colourblind people</dd>
</dl> <h2>KEY SHORTCUTS</h2>
<p>The following key shortcuts are available during level edition:</p>
<dl> 
<dt><b>F1</b></dt> 
<dd>displays the help dialog</dd> 
<dt><b>p</b>, <b>h</b>, <b>left</b></dt> 
<dd>previous level</dd> 
<dt><b>n</b>, <b>l</b> , <b>right</b></dt> 
<dd>next level</dd> 
<dt><b>up</b></dt> 
<dd>first level</dd> 
<dt><b>down</b></dt> 
<dd>last level</dd> 
<dt><b>a</b></dt> 
<dd>append level</dd> 
<dt><b>i</b></dt> 
<dd>insert level</dd> 
<dt><b>d</b></dt> 
<dd>delete level</dd> 
<dt><b>]</b></dt> 
<dd>move level right</dd> 
<dt><b>[</b></dt> 
<dd>move level left</dd> 
<dt><b>j</b></dt> 
<dd>jump to level (after <b>j</b>, enter level number, then <b>Return</b>)</dd> 
<dt><b>o</b></dt> 
<dd>open levelset</dd> 
<dt><b>s</b></dt> 
<dd>save levelset</dd> 
<dt><b>f</b></dt> 
<dd>toggle fullscreen</dd> 
<dt><b>q</b>, <b>Escape</b></dt> 
<dd>quit</dd>
</dl>
<p>During dialogs, you may use <b>Return</b> to accept and <b>Escape</b> to cancel.</p> <h2>AUTHOR</h2>
<p>Written by Kim Joham and David Joham &lt;[k|d]joham at yahoo.com&gt;. Integration work by Guillaume Cottenceau &lt;guillaume.cottenceau at free.fr&gt;. This manual page was written by Guillaume Cottenceau.</p>
<p>Visit official homepage: &lt;http://www.frozen-bubble.org/&gt;</p> <h2>SEE ALSO</h2>
<p>frozen-bubble</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002, 2003 Kim Joham and David Joham &lt;[k|d]joham at yahoo.com&gt;.</p>
<p>This is Free Software; this software is licensed under the GPL version 2, as published by the Free Software Foundation. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
