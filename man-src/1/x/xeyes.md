---

title: "xeyes(1)"
name: "xeyes"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xeyes/"
description: "xeyes – a follow the mouse X demo"
---

<p>xeyes – a follow the mouse X demo</p> <h2>SYNOPSIS</h2>
<pre><code>xeyes [-option ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>Xeyes</i> watches what you do and reports to the Boss.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-fg <i>foreground color</i><b></b></b></dt> 
<dd>choose a different color for the pupil of the eyes.</dd> 
<dt><b>-bg <i>background color</i><b></b></b></dt> 
<dd>choose a different color for the background.</dd> 
<dt><b>-outline <i>outline color</i><b></b></b></dt> 
<dd>choose a different color for the outline of the eyes.</dd> 
<dt><b>-center <i>center color</i><b></b></b></dt> 
<dd>choose a different color for the center of the eyes.</dd> 
<dt><b>-backing <i>{ WhenMapped Always NotUseful }</i><b></b></b></dt> 
<dd>selects an appropriate level of backing store.</dd> 
<dt><b>-geometry <i>geometry</i><b></b></b></dt> 
<dd>define the initial window geometry; see <i><a href="/docs/linux/man/7-x/">X</a>(7)</i>.</dd> 
<dt><b>-display <i>display</i><b></b></b></dt> 
<dd>specify the display to use; see <i><a href="/docs/linux/man/7-x/">X</a>(7)</i>.</dd> 
<dt><b>-bd <i>border color</i><b></b></b></dt> 
<dd>choose a different color for the window border.</dd> 
<dt><b>-bw <i>border width</i><b></b></b></dt> 
<dd>choose a different width for the window border.</dd> 
<dt><b>-shape</b></dt> 
<dd>uses the SHAPE extension to shape the window. This is the default.</dd> 
<dt><b>+shape</b></dt> 
<dd>disables use of the SHAPE extension to shape the window.</dd> 
<dt><b>-render</b></dt> 
<dd>uses Xrender to draw anti-aliased eyes. This is the default if <i>xeyes</i> has been compiled with Xrender support.</dd> 
<dt><b>+render</b></dt> 
<dd>disables Xrender and draws traditional eyes.</dd> 
<dt><b>-distance</b></dt> 
<dd>uses an alternative mapping, as if the eyes were set back from the screen, thus following the mouse more precisely.</dd> 
<dt><b>-biblicallyAccurate</b></dt> 
<dd>renders the eyes as if they belonged to a biblically accurate angel.</dd> 
<dt><b>-help</b></dt> 
<dd>print a usage message and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>print the version number and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-x/">X</a>(7), X Toolkit documentation</p> <h2>AUTHOR</h2>
<p>Keith Packard, MIT X Consortium <br/> Copied from the NeWS version written (apparently) by Jeremy Huxtable as seen at SIGGRAPH '88</p>
