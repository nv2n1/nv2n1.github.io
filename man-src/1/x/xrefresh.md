---

title: "xrefresh(1)"
name: "xrefresh"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xrefresh/"
description: "xrefresh – refresh all or part of an X screen"
---

<p>xrefresh – refresh all or part of an X screen</p> <h2>SYNOPSIS</h2>
<pre><code>xrefresh [-option ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>Xrefresh</i> is a simple X program that causes all or part of your screen to be repainted. This is useful when system messages have messed up your screen. <i>Xrefresh</i> maps a window on top of the desired area of the screen and then immediately unmaps it, causing refresh events to be sent to all applications. By default, a window with no background is used, causing all applications to repaint ``smoothly.'' However, the various options can be used to indicate that a solid background (of any color) or the root window background should be used instead.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>-white</b></dt> 
<dd>Use a white background. The screen just appears to flash quickly, and then repaint.</dd> 
<dt><b>-black</b></dt> 
<dd>Use a black background. This can be somewhat disorienting as everything goes black for a moment.</dd> 
<dt><b>-solid <i>color</i></b></dt> 
<dd>Use a solid background of the specified color. Try green.</dd> 
<dt><b>-root</b></dt> 
<dd>Use the root window background.</dd> 
<dt><b>-none</b></dt> 
<dd>This is the default. All of the windows simply repaint.</dd> 
<dt><b>-geometry <i>WxH+X+Y</i></b></dt> 
<dd>Specifies the portion of the screen to be repainted; see <i><a href="/docs/linux/man/7-x/">X</a>(7)</i>.</dd> 
<dt><b>-display <i>display</i></b></dt> 
<dd>This argument allows you to specify the server and screen to refresh; see <i><a href="/docs/linux/man/7-x/">X</a>(7)</i>.</dd> 
<dt><b>-version</b></dt> 
<dd>This argument prints the program version and exits.</dd>
</dl> <h2>X DEFAULTS</h2>
<p>The <i>xrefresh</i> program uses the routine <i>XGetDefault(3)</i> to read defaults, so its resource names are all capitalized.</p>
<dl> 
<dt><b>Black<i>, </i><b>White</b><i>, </i><b>Solid</b><i>, </i><b>None</b><i>, </i><b>Root</b><i></i></b></dt> 
<dd>Determines what sort of window background to use.</dd> 
<dt><b>Geometry</b></dt> 
<dd>Determines the area to refresh. Not very useful.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>DISPLAY - To get default host and display number.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>X(7)</p> <h2>BUGS</h2>
<p>It should have just one default type for the background.</p> <h2>AUTHORS</h2>
<p>Jim Gettys, Digital Equipment Corp., MIT Project Athena</p>
