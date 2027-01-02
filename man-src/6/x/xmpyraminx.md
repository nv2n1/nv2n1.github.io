---
title: "xmpyraminx(6)"
name: "xmpyraminx"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xmpyraminx/"
description: "xpyraminx – Pyramid X widget"
---

<p>xpyraminx – Pyramid X widget</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/games/xpyraminx [-geometry [{width}][x{height}][{+-}{xoff}[{+-}{yoff}]]] [-display [{host}]:[{vs}]] [-[no]mono] [-[no]{reverse|rv}] [-{foreground|fg} {color}] [-{background|bg} {color}] [-{border|bd} {color}] [-face{0|1|2|3} {color}] [-frame {color}] [-delay msecs] [-[no]sound] [-moveSound {filename}] [-{font|fn} {fontname}] [-view {int}] [-{size {int} | sticky}] [-{mode {int} | both}] [-[no]orient] [-[no]practice] [-userName {string}] [-scoreFile {filename}] [-scores] [-version]</code></pre><h2>DESCRIPTION</h2>
<p>The original puzzle has 9 triangles per face (size = 3) and has period 3 turning (i.e. the face or points turn in 120 degree intervals). The puzzle was designed by Uwe Meffert and called the Pyraminx. This has 2^5*3^8*6!/2 or 75,582,720 different combinations.</p>
<p>Another puzzle Senior Pyraminx 3x3x3 exists only on paper, it has period 2 turning (i.e. edges turn with 180 degree intervals) but the corners would fall off unless it had some tricky mechanism. (This may be the same as the Master Pyraminx which has 446,965,972,992,000 different combinations).</p>
<p>Another puzzle (which was not widely distributed), the Junior Pyraminx (and similarly the Junior Pyraminx Star, a octahedron formed by two tetrahedra, this has 7!*3^6 or 3,674,160 different combinations), has 4 triangles (size = 2) per face. This puzzle has been recently reissued by Meffert as Pyramorphix (http://www.mefferts-puzzles.com). At the time I designed this computer puzzle thought that it had only period 2 turning (i.e the edges rotate). It turns out the puzzle has a period 4 turning (edges turn with 90 degree intervals) which makes it analogous to the 2x2x2 Rubik's cube. This puzzle makes various non-tetrahedral shapes. The puzzle contained here has no period 4 turning flexibility.</p>
<p>One is able to simulate Halpern's Tetrahedron or Pyraminx Tetrahedron (period 3 turning and sticky mode). Also one is able to simulate one with variant turning (period 2 turning and sticky mode).</p> <h2>FEATURES</h2>
<p>Press &quot;<b>mouse-left</b>&quot; button to move a piece. Release &quot;<b>mouse-left</b>&quot; button on a piece on the same face and in the same row (but not an adjacent piece or the move is ambiguous). The pieces will then turn towards where the mouse button was released.</p>
<p>Click &quot;<b>mouse-center</b>&quot;, or press &quot;<b>P</b>&quot; or &quot;<b>p</b>&quot; keys to toggle the practice mode (in practice mode the record should say &quot;practice&quot;). This is good for learning moves and experimenting.</p>
<p>Click &quot;<b>mouse-right</b>&quot;, or press &quot;<b>Z</b>&quot; or &quot;<b>z</b>&quot; keys, to randomize the puzzle (this must be done first to set a new record).</p>
<p>Press &quot;<b>G</b>&quot; or &quot;<b>g</b>&quot; keys to read (get) a saved puzzle.</p>
<p>Press &quot;<b>W</b>&quot; or &quot;<b>w</b>&quot; keys to save (write) a puzzle.</p>
<p>Press &quot;<b>U</b>&quot; or &quot;<b>u</b>&quot; keys to undo a move.</p>
<p>Press &quot;<b>R</b>&quot; or &quot;<b>r</b>&quot; keys to redo a move.</p>
<p>Press &quot;<b>C</b>&quot; or &quot;<b>c</b>&quot; keys to clear the puzzle.</p>
<p>Press &quot;<b>S</b>&quot; or &quot;<b>s</b>&quot; keys to start auto-solver. Only works where size &lt; 4 (or sticky mode set) in Period 2 mode or size &lt; 5 in Period 3 mode.</p>
<p>Press &quot;<b>O</b>&quot; or &quot;<b>o</b>&quot; keys to toggle the orient mode. One has to orient the faces in orient mode, besides getting all the faces to be the same color. To do this one has to get the lines to be oriented in the same direction, this only matters with center pieces, if at all (i.e. those pieces not on a corner or edge). This does add complexity so there are 2 sets of records.</p>
<p>Press &quot;<b>2</b>&quot;, &quot;<b>3</b>&quot;, &quot;<b>B</b>&quot;, or &quot;<b>b</b>&quot; keys (not the keypad 2, 3) to change modes to Period 2, Period 3, or Both.</p>
<p>Press &quot;<b>Y</b>&quot; or &quot;<b>y</b>&quot; keys to toggle sticky mode (increase/decrease is disabled here if sticky mode is on). <br/> &quot;Sticky&quot; and &quot;Period 2&quot; turning allows only the edges to turn, and the 2 center rows turn together. It is as if the middle cut of the three cuts did not exist. <br/> &quot;Sticky&quot; and &quot;Period 3&quot; turning allows only the faces to turn, it is as if the middle cut of the three cuts did not exist. <br/> Beware, the &quot;Sticky&quot; mode is a hack and much could be done to improve its look.</p>
<p>Press &quot;<b>I</b>&quot; or &quot;<b>i</b>&quot; keys to increase the number of pieces.</p>
<p>Press &quot;<b>D</b>&quot; or &quot;<b>d</b>&quot; keys to decrease the number of pieces.</p>
<p>Press &quot;<b>V</b>&quot; or &quot;<b>v</b>&quot; keys to change the view of the puzzle.</p>
<p>Press &quot;<b>&gt;</b>&quot; or &quot;<b>.</b>&quot; keys to speed up the movement of pieces.</p>
<p>Press &quot;<b>&lt;</b>&quot; or &quot;<b>,</b>&quot; keys to slow down the movement of pieces.</p>
<p>Press &quot;<b>@</b>&quot; key to toggle the sound.</p>
<p>Press &quot;<b>Esc</b>&quot; key to hide program.</p>
<p>Press &quot;<b>Q</b>&quot;, &quot;<b>q</b>&quot;, or &quot;<b>CTRL-C</b>&quot; keys to kill program.</p>
<p>Use the key pad or arrow keys to move without the mouse. <br/> Key pad is defined for Pyraminx as: <br/> / Counterclockwise</p>
<p> <br/> 8 9 Up, Upper Right <br/> ^ <br/> 4&lt;5&gt;6 Left, Clockwise, Right <br/> v <br/> 1 2 Lower Left, Down</p>
<p>Use the shift keys to access &quot;Period 3&quot; turns from &quot;Both&quot; mode, otherwise it assumes &quot;Period 2&quot; turning. Faces and points turn in &quot;Period 3&quot; and edges (2 points) turn in &quot;Period 2&quot;.</p>
<p>Use the control key and the left mouse button, keypad, or arrow keys to move the whole tetrahedron. This is not recorded as a turn.</p>
<p>The title is in the following format (non-motif version):</p>
<p>xpyraminx.{2|3|both&lt;turning modes&gt;}: {1|2|3|4|5|6|7|sticky&lt;number of pieces per edge&gt;} @ (&lt;Number of moves&gt;/{&lt;Record number of moves&gt; &lt;user name&gt;|&quot;NEVER noaccess&quot;|&quot;practice&quot;}) - &lt;Comment&gt;</p><p>If there is no record of the current puzzle, it displays &quot;NEVER noaccess&quot;.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-geometry {+|-}<i>X</i>{+|-}<i>Y</i></b></dt> 
<dd>This option sets the initial position of the pyraminx window (resource name &quot;<i>geometry</i>&quot;).</dd> 
<dt><b>-display <i>host</i>:<i>dpy</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-[no]mono</b></dt> 
<dd>This option allows you to display the pyraminx window on a color screen as if it were monochrome (resource name &quot;<i>mono</i>&quot;).</dd> 
<dt><b>-[no]{reverse|rv}</b></dt> 
<dd>This option allows you to see the pyraminx window in reverse video (resource name &quot;<i>reverseVideo</i>&quot;).</dd> 
<dt><b>-{foreground|fg} <i>color</i></b></dt> 
<dd>This option specifies the foreground of the pyraminx window (resource name &quot;<i>foreground</i>&quot;).</dd> 
<dt><b>-{background|bg} <i>color</i></b></dt> 
<dd>This option specifies the background of the pyraminx window (resource name &quot;<i>background</i>&quot;).</dd> 
<dt><b>-{border|bd} <i>color</i></b></dt> 
<dd>This option specifies the border color of the pieces in the pyraminx window (resource name &quot;<i>borderColor</i>&quot;).</dd> 
<dt><b>-face{0|1|2|3} &lt;<i>color</i>&gt;</b></dt> 
<dd>This option allows you to change the color of a face (resource name &quot;<i>faceColorN</i>&quot;). In mono-mode, color is represented as the first letter of the color name. The faces are ordered top to bottom and left to right. If you has two colors that begin with the same letter you should have one in uppercase and one in lowercase to distinguish them in mono-mode. You can change the colors of the faces to make a stupid pyraminx (i.e. all White or in mono-mode all &quot;W&quot;). Unfortunately, it will not normally say its solved when its randomized. This would be cheating.</dd> 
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
<dt><b>-size &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to change the number of pieces on a edge (resource name &quot;<i>size</i>&quot;).</dd> 
<dt><b>-sticky</b></dt> 
<dd>This option allows you to set the sticky mode (resource name &quot;<i>sticky</i>&quot;).</dd> 
<dt><b>-mode &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to set the turning mode (resource name &quot;<i>mode</i>&quot;).</dd> 
<dt><b>-both</b></dt> 
<dd>This option allows you to set the turning mode to both period 2 and period 3 (resource name &quot;<i>mode</i>&quot; set at 4).</dd> 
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
<dd>This option tells you what version of xpyraminx you have.</dd>
</dl> <h2>RECORDS</h2>
<p>You must randomize the puzzle before a record is set, otherwise an assumption of cheating is made if it is solved after a get or an auto-solve.</p> <h2>SAVE FORMAT</h2>
<p>Here is the format for the xpyraminx configuration, starting position, and the movement of its pieces. The format is not standard. The reason for this is that this is simple to produce and the standard notation is not easily scalable for variable number of pieces and turning modes.</p>
<p>Pyraminx with default colors, not randomized: <br/> 0 B Blue <br/> 1 R Red <br/> 2 Y Yellow <br/> 3 G Green</p>

<p>size: 1-7 &lt;number of triangles in the same orientation as the face per row&gt;
<br/>
mode: 2-4 &lt;period 2 turning, period 3 turning, or both (4)&gt;
<br/>
orient: 0-1 &lt;0 false, 1 true; if 1 then lines on pieces to be oriented&gt;
<br/>
sticky: 0-1 &lt;0 false, 1 true; if 1 then some pieces move together&gt;
<br/>
practice: 0-1 &lt;0 false, 1 true&gt;
<br/>
moves: 0-MAXINT &lt;total number of moves&gt;</p><p>startingPosition: &lt;2 dimensional array of face piece position, each face has size * size pieces, if orient mode then orientation number follows face number: 0 up, 1 upper right, 2 right, 3 down, 4 lower left, and 5 left&gt;</p> <p>This is then followed by the moves, starting from 1.</p>
<p>move #: &lt;direction&gt; &lt;control&gt; &lt;face&gt; &lt;position&gt;</p><p>Each turn is with respect to a face and position.
<br/>
Position is 0 to size * size - 1. Position 0 is the triangle furthest from the center, increasing clockwise.
<br/>
Direction is represented 0 up, 1 upper right, 2 right, 3 down, 4 lower left, 5 left, 9 clockwise, and 15 counterclockwise.
<br/>
Control is represented as 0 or 1, 1 if the whole tetrahedron is moved at once (here position does not matter), 0 if not. The xpyraminx record keeper does not count a control move as a move, but here we do.</p><p>If you have a Pyraminx you cannot solve (2x2x2 or 3x3x3), enter it in pyraminx.log file. Have size = 2 or 3, mode = 3, orient = 0, practice = 0, randomized = 1, and moves = 0 and the number representation for the color of the pieces (usually 0=B, 1=R, 2=Y, 3=G). Bring up xpyraminx, hit 'g' so it will get your configuration and then 's' to solve your pyraminx and then 'w' to write out the steps. Then examine your pyraminx.log file.</p> <h2>REFERENCES</h2>
<p>James G Nourse, The Simple Solutions to Cubic Puzzles, Bantam Books, New York, November 1981, pp 8-15.</p>
<p>Mastering the Magic Pyramid by Tom Werneck, Evans Brothers Limited, London, 1981. pp 109-111.</p>
<p>Douglas R. Hofstadter, Beyond Rubik's Cube: spheres, pyramids, dodecahedrons and God knows what else, Scientific American, July 1982, pp 16-31.</p>
<p>John Ewing &amp; Czes Kosniowski, Puzzle it Out: Cubes, Groups and Puzzles, Cambridge University Press, New York, 1982, pp 60-61.</p>
<p>Magic Cubes 1996 Catalog of Dr. Christoph Bandelow.</p> <h2>SEE ALSO</h2>
<p>X(1), xcubes(6), xtriangles(6), xhexagons(6), xmlink(6), xbarrel(6), xpanex(6), xmball(6), xoct(6), xrubik(6), xskewb(6), xdino(6), xbevel(6), xabacus(6)</p> <h2>COPYRIGHTS</h2>
<p>® Copyright 1994-2024, David A. Bagley</p> <h2>BUG REPORTS AND PROGRAM UPDATES</h2>
<p>Send bugs (or their reports, or fixes) to the author:</p>
<p>David A. Bagley, &lt;<i>bagleyd AT verizon.net</i>&gt;</p>
<p>The latest version is currently at:</p>
<p><i>https://www.sillycycle.com/puzzles.html</i>
<br/>
<i>http://www.ibiblio.org/pub/Linux/games/strategy/</i></p>
