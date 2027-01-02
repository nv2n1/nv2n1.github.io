---
title: "xtermset(1)"
name: "xtermset"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xtermset/"
description: "xtermset – change settings of an xterm"
---

<p>xtermset – change settings of an xterm</p> <h2>SYNOPSIS</h2>
<pre><code>xtermset [-option ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>xtermset</b> allows you to change the characteristics of an xterm window from the command line. Most options have the same names as those that you would give xterm at startup.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-store [&lt;filename&gt;]</i></dt> 
<dd>This option will save all the other command line options given to the filename. If filename is omitted then the options will be written to ~/.xtermsetrc.</dd> 
<dt><i>-default [&lt;filename&gt;]</i></dt> 
<dd>This option will load options from the specified filename. If the filename is omitted then the options will be loaded from ~/.xtermsetrc. Options specified on the command line preceed those that are in the options file.</dd> 
<dt><i>-f, -force</i></dt> 
<dd>xtermset normally checks if you are using it on a correct terminal (xterm (derivative) or dtterm (derivative). With this option you can override this checking.</dd> 
<dt><i>-T string, -title string</i></dt> 
<dd>Sets the window title.</dd> 
<dt><i>-n string</i></dt> 
<dd>Sets the icon name.</dd> 
<dt><i>-fg color</i></dt> 
<dd>Sets the VT100 foreground color.</dd> 
<dt><i>-bg color</i></dt> 
<dd>Sets the VT100 background color.</dd> 
<dt><i>-mousefg color</i></dt> 
<dd>Sets the mouse pointer foreground color.</dd> 
<dt><i>-mousebg color</i></dt> 
<dd>Sets the mouse pointer background color.</dd> 
<dt><i>-tekfg color</i></dt> 
<dd>Sets the Tektronix emulation window foreground color.</dd> 
<dt><i>-tekbg color</i></dt> 
<dd>Sets the Tektronix emulation window background color.</dd> 
<dt><i>-cr color</i></dt> 
<dd>Sets the text cursor color.</dd> 
<dt><i>-hc color</i></dt> 
<dd>Sets the color for highlighted (selected) text.</dd> 
<dt><i>-fn font-spec, -font font-spec</i></dt> 
<dd>Sets the font.</dd> 
<dt><i>-geom geometry-spec, -geometry geometry-spec</i></dt> 
<dd>Sets the window size and position; see X(1) for details.</dd>
</dl> <h2>FILES</h2>
<p>~/.xtermsetrc</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bash/">bash</a>(1), <a href="/docs/linux/man/1-xterm/">xterm</a>(1), X(1)</p> <h2>BUGS</h2>
<p><i>-geom</i> does not support offsets from the left or bottom of the screen. If the <i>geometry-spec</i> isn't in the correct format, the output will be strange.</p> <h2>AUTHORS</h2>
<p>Breyten Ernsting (bje@dds.nl) <br/> Decklin Foster (decklin@home.com)</p>
