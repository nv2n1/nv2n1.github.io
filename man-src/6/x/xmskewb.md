---
title: "xmskewb(6)"
name: "xmskewb"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xmskewb/"
description: "xskewb – Skewb X widgets"
---

<p>xskewb – Skewb X widgets</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/games/xskewb [-geometry [{width}][x{height}][{+-}{xoff}[{+-}{yoff}]]] [-display [{host}]:[{vs}]] [-[no]mono] [-[no]{reverse|rv}] [-{foreground|fg} {color}] [-{background|bg} {color}] [-{border|bd} {color}] [-face{0|1|2|3|4|5} {color}] [-frame {color}] [-delay msecs] [-[no]sound] [-moveSound {filename}] [-{font|fn} {fontname}] [-view {int}] [-[no]orient] [-[no]practice] [-userName {string}] [-scoreFile {filename}] [-scores] [-version]</code></pre><h2>DESCRIPTION</h2>
<p>The original puzzle has each face cut by a diamond, so that there are 5 pieces, 4 corner pieces and one diamond piece in the center. This was designed by Uwe Meffert and called the Pyraminx Cube. Douglas Hofstadter later coined it a Skewb and it stuck. The puzzle has period 3 turning (i.e. each half turns with 120 degree intervals). The Skewb has 2^5*3^8*6!/2^6 or 3,149,280 different combinations (with centers oriented 2^5*3^8*6!/2 or 100,766,960 different combinations).</p>
<p>More recently, Disney released Mickey's Challenge, its a spherical skewb with a pretty good internal mechanism. Mickey's challenge has 2^5*3^8*6!/36 5,598,720 visually different combinations). It also comes with a pretty neat book. Also released is the Creative Puzzle Ball or Meffert's Challenge which has 4 rings in different colors.</p>
<p>Mach Balls of the Hungarian Gyula Mach are similar but they do not have a ratchet mechanism and do not turn as easily or smoothly. One must match the 12 different symbols of 4 each at the 12 intersection points.</p> <h2>FEATURES</h2>
<p>Press &quot;<b>mouse-left</b>&quot; button to move a piece. Release &quot;<b>mouse-left</b>&quot; button on a piece on the same face. (Clicks on diamonds are ignored). The pieces will then turn towards where the mouse button was released.</p>
<p>Click &quot;<b>mouse-center</b>&quot;, or press &quot;<b>P</b>&quot; or &quot;<b>p</b>&quot; keys to toggle the practice mode (in practice mode the record should say &quot;practice&quot;). This is good for learning moves and experimenting.</p>
<p>Click &quot;<b>mouse-right</b>&quot;, or press &quot;<b>Z</b>&quot; or &quot;<b>z</b>&quot; keys, to randomize the puzzle (this must be done first to set a new record).</p>
<p>Press &quot;<b>G</b>&quot; or &quot;<b>g</b>&quot; keys to read (get) a saved puzzle.</p>
<p>Press &quot;<b>W</b>&quot; or &quot;<b>w</b>&quot; keys to save (write) a puzzle.</p>
<p>Press &quot;<b>U</b>&quot; or &quot;<b>u</b>&quot; keys to undo a move.</p>
<p>Press &quot;<b>R</b>&quot; or &quot;<b>r</b>&quot; keys to redo a move.</p>
<p>Press &quot;<b>C</b>&quot; or &quot;<b>c</b>&quot; keys to clear the puzzle.</p>
<p>Press &quot;<b>S</b>&quot; or &quot;<b>s</b>&quot; keys to start auto-solver.</p>
<p>Press &quot;<b>O</b>&quot; or &quot;<b>o</b>&quot; keys to toggle the orient mode. One has to orient the faces in orient mode, besides getting all the faces to be the same color. To do this one has to get the lines to be oriented in the same direction, this only matters with center diamond piece. This does add complexity so there are 2 sets of records.</p>
<p>Press &quot;<b>V</b>&quot; or &quot;<b>v</b>&quot; keys to change the view of the puzzle.</p>
<p>Press &quot;<b>&gt;</b>&quot; or &quot;<b>.</b>&quot; keys to speed up the movement of pieces (not implemented).</p>
<p>Press &quot;<b>&lt;</b>&quot; or &quot;<b>,</b>&quot; keys to slow down the movement of pieces (not implemented).</p>
<p>Press &quot;<b>@</b>&quot; key to toggle the sound.</p>
<p>Press &quot;<b>Esc</b>&quot; key to hide program.</p>
<p>Press &quot;<b>Q</b>&quot;, &quot;<b>q</b>&quot;, or &quot;<b>CTRL-C</b>&quot; keys to kill program.</p>
<p>Use the key pad or arrow keys to move without the mouse. <br/> Key pad is defined for the Skewb2d as: <br/> / Counterclockwise</p>
<p>7 8 9 Upper Left, Up, Upper Right <br/> ^ <br/> 4&lt;5&gt;6 Left, Clockwise, Right <br/> v <br/> 1 2 3 Lower Left, Down, Lower Right</p>
<p>If the mouse is on a diamond, the above keys will not move cube because the move is ambiguous. Also if the mouse is on a triangle, not all the keys will function because the puzzle will only rotate on the cuts, i.e. a triangle with a Upper Left - Lower Right cut will rotate only Upper Left &amp; Lower Right, a triangle with a Upper Right - Lower Left cut will rotate only Upper Right &amp; Lower Left. Therefore, a triangle can only move tangential to the center of the face. No doubt this is confusing, but the physical skewb is the same way. In fact, that is part of its appeal.</p>
<p>Key pad for other than Skewb2d, use must use your intuition (is this a cop out or what?). The key pad is defined differently depending on which side of the cube your mouse is pointing at. One thing that stays the same is &quot;5&quot; is Clockwise and &quot;/&quot; is Counterclockwise.</p>
<p>Use the control key and the left mouse button, keypad, or arrow keys to move the whole cube. Its also possible to rotate whole cube with an axis through a face with alt key is pressed (Tab key when using Windows). This is not recorded as a turn.</p>
<p>The title is in the following format (non-motif non-opengl version):</p>
<p>xskewb{2|3}d&lt;dimension&gt;: (&lt;Number of moves&gt;/{&lt;Record number of moves&gt; &lt;user name&gt;|&quot;NEVER noaccess&quot;|&quot;practice&quot;}) - &lt;Comment&gt;</p><p>If there is no record of the current puzzle, it displays &quot;NEVER noaccess&quot;.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-geometry {+|-}<i>X</i>{+|-}<i>Y</i></b></dt> 
<dd>This option sets the initial position of the skewb window (resource name &quot;<i>geometry</i>&quot;).</dd> 
<dt><b>-display <i>host</i>:<i>dpy</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-[no]mono</b></dt> 
<dd>This option allows you to display the skewb window on a color screen as if it were monochrome (resource name &quot;<i>mono</i>&quot;).</dd> 
<dt><b>-[no]{reverse|rv}</b></dt> 
<dd>This option allows you to see the skewb window in reverse video (resource name &quot;<i>reverseVideo</i>&quot;).</dd> 
<dt><b>-{foreground|fg} <i>color</i></b></dt> 
<dd>This option specifies the foreground of the skewb window (resource name &quot;<i>foreground</i>&quot;).</dd> 
<dt><b>-{background|bg} <i>color</i></b></dt> 
<dd>This option specifies the background of the skewb window (resource name &quot;<i>background</i>&quot;).</dd> 
<dt><b>-{border|bd} <i>color</i></b></dt> 
<dd>This option specifies the border color of the pieces in the skewb window (resource name &quot;<i>borderColor</i>&quot;).</dd> 
<dt><b>-face{0|1|2|3|4|5} &lt;<i>color</i>&gt;</b></dt> 
<dd>This option allows you to change the color of a face (resource name &quot;<i>faceColorN</i>&quot;). In mono-mode, color is represented as the first letter of the color name. On the 2-D version, the faces are ordered top to bottom and left to right on the &quot;t&quot; configuration. The &quot;+-&quot; configuration is physically consistent with the former, so it is ordered &quot;0, 1, 2, 3, 5, 4&quot;. If you has two colors that begin with the same letter you should have one in uppercase and one in lowercase to distinguish them in mono-mode. You can change the colors of the faces to make a stupid cube (i.e. all White or in mono-mode all &quot;W&quot;). Unfortunately, it will not normally say its solved when its randomized. This would be cheating.</dd> 
<dt><b>-frame <i>color</i></b></dt> 
<dd>This option specifies the color of the frame (resource name &quot;<i>frameColor</i>&quot;).</dd> 
<dt><b>-delay <i>msecs</i></b></dt> 
<dd>This option specifies the number of milliseconds it takes to move pieces (1-50) (resource name &quot;<i>delay</i>&quot;).</dd> 
<dt><b>-[no]sound</b></dt> 
<dd>This option specifies if sliding pieces should make a sound or not (resource name &quot;<i>sound</i>&quot;).</dd> 
<dt><b>-moveSound <i>filename</i></b></dt> 
<dd>This option specifies the file for the move sound for the twisting of the puzzle (resource name &quot;<i>moveSound</i>&quot;).</dd> 
<dt><b>-{font|fn} ontname<i></i></b></dt> 
<dd>This option specifies the font that will be used (resource name &quot;<i>font</i>&quot;).</dd> 
<dt><b>-view &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to change the view of the cube for OpenGL with choice of 4 views (resource name &quot;<i>int</i>&quot;).</dd> 
<dt><b>-[no]orient</b></dt> 
<dd>This option allows you to access the oriented mode (resource name &quot;<i>orient</i>&quot;).</dd> 
<dt><b>-[no]practice</b></dt> 
<dd>This option allows you to access the practice mode (resource name &quot;<i>practice</i>&quot;).</dd> 
<dt><b>-userName <i>string</i></b></dt> 
<dd>This option specifies the user name for any records made or else it will get your login name (resource name &quot;<i>userName</i>&quot;).</dd> 
<dt><b>-scoreFile <i>filename</i></b></dt> 
<dd>Specify an alternative score file (resource name &quot;<i>scoreFile</i>&quot;).</dd> 
<dt><b>-scores</b></dt> 
<dd>This option lists all the recorded scores and then exits.</dd> 
<dt><b>-version</b></dt> 
<dd>This option tells you what version of xskewb you have.</dd>
</dl> <h2>RECORDS</h2>
<p>You must randomize the puzzle before a record is set, otherwise an assumption of cheating is made if it is solved after a get or an auto-solve.</p> <h2>SAVE FORMAT</h2>
<p>Here is the format for the xskewb configuration, starting position, and the movement of its pieces.</p>
<p>Skewb2d with default colors, not randomized: <br/> 0 R Red <br/> 1 2 3 B W G Blue, White, Green <br/> 4 P Pink <br/> 5 Y Yellow</p>

<p>orient: 0-1 &lt;0 false, 1 true; if 1 then lines on pieces to be oriented&gt;
<br/>
practice: 0-1 &lt;0 false, 1 true&gt;
<br/>
moves: 0-MAXINT &lt;total number of moves&gt;</p><p>startingPosition: &lt;2 dimensional array of face and corner position and center diamond position, each face has 4 corner pieces and one center piece, if orient mode then orientation number follows face number: 0 up, 1 right, 2 down, and 3 left&gt;</p> <p>This is then followed by the moves, starting from 1.</p>
<p>move #: &lt;direction&gt; &lt;control&gt; &lt;face&gt; &lt;corner&gt;</p><p>Each turn is with respect to a corner on a face.
<br/>
The corners start at the upper right and work clockwise.
<br/>
Direction is represented as 0 upper right, 1 lower right, 2 lower left, 3 upper left, 5 clockwise, 7 counterclockwise, 8 up, 9 right, 10 down, and 11 left.
<br/>
Control is represented as 0 or 1, 1 if the whole cube is moved at once (here the corner does not matter), 0 if not. The xskewb record keeper does not count a control move as a move, but here we do.</p><h2>REFERENCES</h2>
<p>Beyond Rubik's Cube: spheres, pyramids, dodecahedrons and God knows what else by Douglas R. Hofstadter, Scientific American, July 1982, pp 16-31.</p>
<p>Mickey's Challenge by Christoph Bandelow.</p>
<p>Magic Cubes 1996 Catalog of Dr. Christoph Bandelow.</p> <h2>SEE ALSO</h2>
<p>X(1), xcubes(6), xtriangles(6), xhexagons(6), xmlink(6), xbarrel(6), xpanex(6), xmball(6), xpyraminx(6), xoct(6), xrubik(6), xdino(6), xbevel(6), xabacus(6)</p> <h2>COPYRIGHTS</h2>
<p>® Copyright 1994-2024, David A. Bagley</p> <h2>BUG REPORTS AND PROGRAM UPDATES</h2>
<p>Send bugs (or their reports, or fixes) to the author:</p>
<p>David A. Bagley, &lt;<i>bagleyd AT verizon.net</i>&gt;</p>
<p>The latest version is currently at:</p>
<p><i>https://www.sillycycle.com/puzzles.html</i>
<br/>
<i>http://www.ibiblio.org/pub/Linux/games/strategy/</i></p>
