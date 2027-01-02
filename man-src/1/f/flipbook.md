---
title: "flipbook(1)"
name: "flipbook"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flipbook/"
description: "flipbook – multi-frame editor and viewer derived from drawtool"
---

<p>flipbook – multi-frame editor and viewer derived from drawtool</p> <h2>SYNOPSIS</h2>
<pre><code>flipbook [-bookgeom] [-slideshow sec] ['X-params'] [file]</code></pre><h2>DESCRIPTION</h2>
<p>flipbook is a program derived from idraw/drawtool that supports multi-frame graphic display. The zeroth frame is always visible as the background frame, and in front of it is displayed the current frame (1 thru n).</p>
<p>The Frame menu controls the frame display mechanism. The operations are:</p>

<pre>Menu Item       Keyboard        Description
--------------	--------	-----------
Move Forward	^F              move forward one frame
Move Backward	^B              move backward one frame
Goto First Frame                move to the first frame
Goto Last Frame                 move to the last frame
New Forward      F              create new frame in front of the current
                                frame and make it the current frame
New Backward     B              create new frame in back of the current
                                frame and make it the current frame
Copy Forward     X              copy current frame in front of itself
Copy Backward    Y              copy current frame in back of itself
Delete           D              delete current frame (the zeroth frame
                                can never be deleted)</pre>
<p>By default a flipbook document is positioned on the first frame when opened (if one exists). &quot;Move Backward&quot; can be used to move to the background frame when positioned on the first frame. &quot;Move Forward&quot; then returns to the first frame.</p>
<p>The New command creates a document with only a background frame. The &quot;New After&quot; command can then be used to initialize the first frame (&quot;New Before&quot; does not work when the current frame is the background frame).</p>
<p>flipbook save/restores its documents with a document format specific to flipbook (and possibly programs derived from flipbook). Idraw format drawings can be imported via the &quot;Import Graphic&quot; command (under the File menu). The rest of the flexibile import mechanism of drawtool is supported as well. &quot;Export Graphic&quot; exports currently selected graphics in idraw or drawtool format. The Print command (under the File menu) generates a multi-page Postscript document, one page per frame except for the zeroth frame which is always the background.</p>
 <h2>OPTIONS</h2>
<p>&quot;-bookgeom&quot; brings up the flipbook in landscape mode, with a 906 by 700 pixel page size. Useful for viewing illustrated books prepared in this mode.</p>
<p>&quot;-slideshow sec&quot; continuously plays the contents of a flipbook file with &quot;sec&quot; delay between frames (currently only available when built with ACE).</p>
<p>Also see &quot;-help&quot; for more options, and the comdraw, drawtool, and idraw man pages.</p>
 <h2>SEE ALSO</h2>
<p>	drawtool, idraw</p>
 <h2>WEB PAGE</h2>
<p>	http://www.ivtools.org/ivtools/flipbook.html</p>
