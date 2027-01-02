---
title: "xmthreed(6)"
name: "xmthreed"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xmthreed/"
description: "xthreed – Threed X widget"
---

<p>xthreed – Threed X widget</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/games/xthreed [-geometry [{width}][x{height}][{+-}{xoff}[{+-}{yoff}]]] [-display [{host}]:[{vs}]] [-{foreground|fg} {color}] [-{background|bg} {color}] [-{border|bd} {color}] [-white {color}] [-[lt|dk|ltlt|dkdk]gray {color}] [-black {color}] [-another {color}] [-select {color}] [-frame {color}] [-[no]stippleFrame] [-delay msecs] [-[no]sound] [-bumpSound {filename}] [-moveSound {filename}] [-[no]surface] [-object {int}] [-x {int}] [-y {int}] [-z {int}] [-theta {int}] [-phi {int}] [-psi {int}] [-version]</code></pre><h2>DESCRIPTION</h2>
<p>A simple 3D viewer (though may need some work).</p>
<p>The roll part does not seem to be quite right and may not track well. Of note is the mouse to 3D surface detection.</p>
<p>In the sample data, Boxes and F16 are big, so the polyhedrons are scaled up to them in the data file.</p>
<p>Press &quot;<b>L</b>&quot; or &quot;<b>l</b>&quot; keys to move shape left.</p>
<p>Press &quot;<b>R</b>&quot; or &quot;<b>r</b>&quot; keys to move shape right.</p>
<p>Press &quot;<b>U</b>&quot; or &quot;<b>u</b>&quot; keys to move shape up.</p>
<p>Press &quot;<b>D</b>&quot; or &quot;<b>d</b>&quot; keys to move shape down.</p>
<p>Press &quot;<b>I</b>&quot; or &quot;<b>i</b>&quot; keys to move shape in.</p>
<p>Press &quot;<b>O</b>&quot; or &quot;<b>o</b>&quot; keys to move shape out.</p>
<p>Press &quot;<b>S</b>&quot; or &quot;<b>s</b>&quot; keys to change surface.</p>
<p>Press &quot;<b>B</b>&quot; or &quot;<b>b</b>&quot; keys to change object.</p>
<p>Press &quot;<b>@</b>&quot; key to toggle the sound.</p>
<p>Press &quot;<b>Esc</b>&quot; key to hide program.</p>
<p>&quot;<b>Q</b>&quot;, &quot;<b>q</b>&quot;, or &quot;<b>CTRL-C</b>&quot; keys kill program.</p>
<p>Use the key pad or arrow keys to rotate object. <br/> Key pad is defined for Threed as: <br/> / Counterclockwise</p>
<p> <br/> 8 Up <br/> ^ <br/> 4&lt;5&gt;6 Left, Clockwise, Right <br/> v <br/> 2 Down</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-geometry {+|-}<i>X</i>{+|-}<i>Y</i></b></dt> 
<dd>This option sets the initial position of the threed window (resource name &quot;<i>geometry</i>&quot;).</dd> 
<dt><b>-display <i>host</i>:<i>dpy</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-{foreground | fg} <i>color</i></b></dt> 
<dd>This option specifies the foreground of the threed window (resource name &quot;<i>foreground</i>&quot;).</dd> 
<dt><b>-{background | bg} <i>color</i></b></dt> 
<dd>This option specifies the background of the threed window (resource name &quot;<i>background</i>&quot;).</dd> 
<dt><b>-{border|bd} <i>color</i></b></dt> 
<dd>This option specifies the color of the surface border (resource name &quot;<i>surfaceBorder</i>&quot;).</dd> 
<dt><b>-white <i>color</i></b></dt> 
<dd>This option specifies the color of the white paintbrush (resource name &quot;<i>whiteBrush</i>&quot;).</dd> 
<dt><b>-[lt|dk|ltlt|dkdk]gray <i>color</i></b></dt> 
<dd>This option specifies the color of the gray the paintbrush (resource name &quot;<i>[lt|dk|ltlt|dkdk]grayBrush</i>&quot;).</dd> 
<dt><b>-black <i>color</i></b></dt> 
<dd>This option specifies the color of the black of the paintbrush (resource name &quot;<i>blackBrush</i>&quot;).</dd> 
<dt><b>-another <i>color</i></b></dt> 
<dd>This option specifies the of color of the a paintbrush (resource name &quot;<i>anotherBrush</i>&quot;).</dd> 
<dt><b>-select <i>color</i></b></dt> 
<dd>This option specifies the color for selected item (resource name &quot;<i>selectColor</i>&quot;). TP 8 <b>-frame <i>color</i></b> This option specifies the color of the frame (resource name &quot;<i>frameColor</i>&quot;).</dd> 
<dt><b>-[no]stippleFrame</b></dt> 
<dd>This option allows you to toggle the frame stippling (resource name &quot;<i>stippleFrame</i>&quot;).</dd> 
<dt><b>-delay <i>msecs</i></b></dt> 
<dd>This option specifies the number of milliseconds it takes to move (1-50) (resource name &quot;<i>delay</i>&quot;).</dd> 
<dt><b>-[no]sound</b></dt> 
<dd>This option specifies if a sliding tile should make a sound or not (resource name &quot;<i>sound</i>&quot;).</dd> 
<dt><b>-bumpSound <i>filename</i></b></dt> 
<dd>This option specifies the file for the bump sound for the clicking of a new surface (resource name &quot;<i>bumpSound</i>&quot;).</dd> 
<dt><b>-moveSound <i>filename</i></b></dt> 
<dd>This option specifies the file for the move sound (not used yet) (resource name &quot;<i>moveSound</i>&quot;).</dd> 
<dt><b>-[no]surface</b></dt> 
<dd>This option allows you to access the hidden surface removal mode and wire mode (resource name &quot;<i>surface</i>&quot;).</dd> 
<dt><b>-object &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to set the object to be viewed (resource name &quot;<i>object</i>&quot;).</dd> 
<dt><b>-distance &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to set the distance of the object to be viewed (resource name &quot;<i>distance</i>&quot;).</dd> 
<dt><b>-theta &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to set the angle of the to be viewed in degrees (resource name &quot;<i>thetaDegrees</i>&quot;). This corresponds to yaw.</dd> 
<dt><b>-phi &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to set the angle of the to be viewed in degrees (resource name &quot;<i>phiDegrees</i>&quot;). This corresponds to pitch.</dd> 
<dt><b>-psi &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to set the angle of the to be viewed in degrees (resource name &quot;<i>psiDegrees</i>&quot;). This corresponds to roll.</dd> 
<dt><b>-version</b></dt> 
<dd>This option tells you what version of xthreed you have.</dd>
</dl> <h2>SEE ALSO</h2>
<p>X(1), xcubes(6), xtriangles(6), xhexagons(6), xmlink(6), xbarrel(6), xpanex(6), xmball(6), xpyraminx(6), xoct(6), xrubik(6), xskewb(6), xdino(6), xbevel(6), xabacus(6)</p> <h2>COPYRIGHTS</h2>
<p>® Copyright 1995-2024, David A. Bagley</p> <h2>BUG REPORTS AND PROGRAM UPDATES</h2>
<p>Send bugs (or their reports, or fixes) to the author:</p>
<p>David A. Bagley, &lt;<i>bagleyd AT verizon.net</i>&gt;</p>
<p>The latest version is currently at:</p>
<p><i>https://www.sillycycle.com/threed.html</i></p>
