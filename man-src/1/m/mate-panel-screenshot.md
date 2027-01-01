---
title: "mate-panel-screenshot(1)"
name: "mate-panel-screenshot"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mate-panel-screenshot/"
description: "mate-screenshot – capture the screen, a window, or an user-defined area and save the snapshot image to a file."
---

<p>mate-screenshot – capture the screen, a window, or an user-defined area and save the snapshot image to a file.</p> <h2>SYNOPSIS</h2>
<pre><code>mate-screenshot [ -w ] [ -a ] [ -b ] [ -B ] [ -d SECONDS ] [ -e EFFECT ] [ -i ] [ --display DISPLAY ]</code></pre><h2>DESCRIPTION</h2>
<p><b>mate-screenshot</b> is a MATE utility for taking screenshots of the entire screen, a window or an user-defined area of the screen, with optional beutifying border effects.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w, --window</b></dt> 
<dd>Grab the current active window instead of the entire screen.</dd> 
<dt><b>-a, --area</b></dt> 
<dd>Grab an area of the screen instead of the entire screen.</dd> 
<dt><b>-b, --include-border</b></dt> 
<dd>Include the window border within the screenshot.</dd> 
<dt><b>-B, --remove-border</b></dt> 
<dd>Remove the window border from the screenshot.</dd> 
<dt><b>-d, --delay=</b><i>SECONDS</i><b>,</b></dt> 
<dd>Take the screenshot after the specified delay [in seconds].</dd> 
<dt><b>-e, --effect=</b><i>EFFECT</i><b>,</b></dt> 
<dd>Add an effect to the outside of the screenshot border. <i>EFFECT</i> can be ``shadow'' (adding drop shadow), ``border'' (adding rectangular space around the screenshot) or ``none'' (no effect). Default is ``none''.</dd> 
<dt><b>-i, --interactive</b></dt> 
<dd>Interactively set options in a dialog.</dd> 
<dt><b>--display=</b><i>DISPLAY</i><b></b></dt> 
<dd>X display to use.</dd> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Show a summary of the available options.</dd>
</dl>
<p>In addition, the usual GTK+ and MATE command line options apply. See the output of --help for details.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-mate-options/">mate-options</a>(7), <a href="/docs/linux/man/7-gtk-options/">gtk-options</a>(7)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Christian Marillat &lt;marillat@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
<p>Updated by Theppitak Karoonboonyanan &lt;thep@linux.thai.net&gt;, Tom Feiner &lt;feiner.tom@gmail.com&gt; and Cosimo Cecchi &lt;cosimoc@gnome.org&gt;</p>
