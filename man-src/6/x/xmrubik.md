---
title: "xmrubik(6)"
name: "xmrubik"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xmrubik/"
description: "xrubik – Magic cube X widgets"
---

<p>xrubik – Magic cube X widgets</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/games/xrubik [-geometry [{width}][x{height}][{+-}{xoff}[{+-}{yoff}]]] [-display [{host}]:[{vs}]] [-[no]mono] [-[no]{reverse|rv}] [-{foreground|fg} {color}] [-{background|bg} {color}] [-{border|bd} {color}] [-face{0|1|2|3|4|5} {color}] [-frame {color}] [-delay msecs] [-[no]sound] [-moveSound {filename}] [-{font|fn} {fontname}] [-view {int}] [-size{X|Y|Z} {int}] [-[no]orient] [-[no]practice] [-userName {string}] [-scoreFile {filename}] [-scores] [-version]</code></pre><h2>DESCRIPTION</h2>
<p>The original puzzle has 9 squares per face (size = 3). The puzzle was designed by Erno Rubik and called the Rubik's Cube. This has 8!*12!*3^8*2^12/12 or 4.3 * 10^19 different combinations.</p>
<p>The Pocket Cube has 4 squares per face (size = 2) also designed by Erno Rubik. This has 7!*3^6 or 3,674,160 different combinations.</p>
<p>Rubik's Revenge has 16 squares per face (size = 4) also designed by Erno Rubik. This has 7!*3^6*24!*24!/(4!)^6 or 7.4 * 10^46 different combinations.</p>
<p>5x5x5 Cube. This has 8!*12!*3^7*2^10*(24!)^3/(4!)^12 or 2.83 * 10^74 different combinations.</p>
<p>There is also the Magic Domino 3x3x2 cube which has (8!)^2/4 or 406,425,600 combinations.</p>
<p>A physical 6x6x6 cube is possible but to my knowledge no one has been too successful in building one. 7x7x7 is also possible, but here one must make the center most cubes smaller than the outside cubes, so the corners do not fall off when turned.</p> <h2>FEATURES</h2>
<p>Press &quot;<b>mouse-left</b>&quot; button to move a piece. Release &quot;<b>mouse-left</b>&quot; button on a piece on the same face and in the same row. The pieces will then turn towards where the mouse button was released.</p>
<p>Click &quot;<b>mouse-center</b>&quot;, or press &quot;<b>P</b>&quot; or &quot;<b>p</b>&quot; keys to toggle the practice mode (in practice mode the record should say &quot;practice&quot;). This is good for learning moves and experimenting.</p>
<p>Click &quot;<b>mouse-right</b>&quot;, or press &quot;<b>Z</b>&quot; or &quot;<b>z</b>&quot; keys, to randomize the puzzle (this must be done first to set a new record).</p>
<p>Press &quot;<b>G</b>&quot; or &quot;<b>g</b>&quot; keys to read (get) a saved puzzle.</p>
<p>Press &quot;<b>W</b>&quot; or &quot;<b>w</b>&quot; keys to save (write) a puzzle.</p>
<p>Press &quot;<b>U</b>&quot; or &quot;<b>u</b>&quot; keys to undo a move.</p>
<p>Press &quot;<b>R</b>&quot; or &quot;<b>r</b>&quot; keys to redo a move.</p>
<p>Press &quot;<b>C</b>&quot; or &quot;<b>c</b>&quot; keys to clear the puzzle.</p>
<p>Press &quot;<b>S</b>&quot; or &quot;<b>s</b>&quot; keys to start auto-solver. Only works on 2x2x2, 3x3x3, and 4x4x4 cubes.</p>
<p>Press &quot;<b>O</b>&quot; or &quot;<b>o</b>&quot; keys to toggle the orient mode. One has to orient the faces in orient mode, besides getting all the faces to be the same color. To do this one has to get the lines to be oriented in the same direction, this only matters with center piece, if at all (i.e. those pieces not on a corner or edge). This does add complexity so there are 2 sets of records.</p>
<p>Press &quot;<b>I</b>&quot; or &quot;<b>i</b>&quot; keys to increase the number of pieces.</p>
<p>Press &quot;<b>D</b>&quot; or &quot;<b>d</b>&quot; keys to decrease the number of pieces.</p>
<p>Press &quot;<b>x</b>&quot; key to increase the number of pieces along the x axis.</p>
<p>Press &quot;<b>X</b>&quot; key to decrease the number of pieces along the x axis.</p>
<p>Press &quot;<b>y</b>&quot; key to increase the number of pieces along the y axis.</p>
<p>Press &quot;<b>Y</b>&quot; key to decrease the number of pieces along the y axis.</p>
<p>Press &quot;<b>j</b>&quot; key to increase the number of pieces along the z axis.</p>
<p>Press &quot;<b>J</b>&quot; key to decrease the number of pieces along the z axis.</p>
<p>Press &quot;<b>V</b>&quot; or &quot;<b>v</b>&quot; keys to change the view of the puzzle.</p>
<p>Press &quot;<b>&gt;</b>&quot; or &quot;<b>.</b>&quot; keys to speed up the movement of pieces.</p>
<p>Press &quot;<b>&lt;</b>&quot; or &quot;<b>,</b>&quot; keys to slow down the movement of pieces.</p>
<p>Press &quot;<b>@</b>&quot; key to toggle the sound.</p>
<p>Press &quot;<b>Esc</b>&quot; key to hide program.</p>
<p>Press &quot;<b>Q</b>&quot;, &quot;<b>q</b>&quot;, or &quot;<b>CTRL-C</b>&quot; keys to kill program.</p>
<p>Use the key pad or arrow keys to move without the mouse. <br/> Key pad is defined for the Rubik2d as: <br/> / Counterclockwise</p>
<p> <br/> 8 Up <br/> ^ <br/> 4&lt;5&gt;6 Left, Clockwise, Right <br/> v <br/> 2 Down</p>
<p>Key pad for other than Rubik2d, use must use your intuition (is this a cop out or what?). The key pad is defined differently depending on which side of the cube your mouse is pointing at. One thing that stays the same is &quot;5&quot; is Clockwise and &quot;/&quot; is Counterclockwise.</p>
<p>Use the control key and the left mouse button, keypad, or arrow keys to move the whole cube. This is not recorded as a turn.</p>
<p>The title is in the following format (non-motif non-opengl version):</p>
<p>xrubik{2|3}d&lt;dimension&gt;: {1|2|3|4|5|6&lt;cubes per edge on x-axis&gt;x{1|2|3|4|5|6&lt;cubes per edge on y-axis&gt;x{1|2|3|4|5|6&lt;cubes per edge on z-axis&gt;} @ (&lt;Number of moves&gt;/{&lt;Record number of moves&gt; &lt;user name&gt;|&quot;NEVER noaccess&quot;|&quot;practice&quot;}) - &lt;Comment&gt;</p><p>If there is no record of the current puzzle, it displays &quot;NEVER noaccess&quot;.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-geometry {+|-}<i>X</i>{+|-}<i>Y</i></b></dt> 
<dd>This option sets the initial position of the rubik window (resource name &quot;<i>geometry</i>&quot;).</dd> 
<dt><b>-display <i>host</i>:<i>dpy</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-[no]mono</b></dt> 
<dd>This option allows you to display the rubik window on a color screen as if it were monochrome (resource name &quot;<i>mono</i>&quot;).</dd> 
<dt><b>-[no]{reverse|rv}</b></dt> 
<dd>This option allows you to see the rubik window in reverse video (resource name &quot;<i>reverseVideo</i>&quot;).</dd> 
<dt><b>-{foreground|fg} <i>color</i></b></dt> 
<dd>This option specifies the foreground of the rubik window (resource name &quot;<i>foreground</i>&quot;).</dd> 
<dt><b>-{background|bg} <i>color</i></b></dt> 
<dd>This option specifies the background of the rubik window (resource name &quot;<i>background</i>&quot;).</dd> 
<dt><b>-{border|bd} <i>color</i></b></dt> 
<dd>This option specifies the border color of the pieces in the rubik window (resource name &quot;<i>borderColor</i>&quot;).</dd> 
<dt><b>-face{0|1|2|3|4|5} &lt;<i>color</i>&gt;</b></dt> 
<dd>This option allows you to change the color of a face (resource name &quot;<i>faceColorN</i>&quot;). In mono-mode, color is represented as the first letter of the color name. On the 2-D version, the faces are ordered top to bottom and left to right on the &quot;t&quot; configuration. The sideways &quot;t&quot; or &quot;+-&quot; configuration is physically consistent with the former, so it is ordered &quot;0, 1, 2, 3, 5, 4&quot;. If you has two colors that begin with the same letter you should have one in uppercase and one in lowercase to distinguish them in mono-mode. You can change the colors of the faces to make a stupid cube (i.e. all White or in mono-mode all &quot;W&quot;). Unfortunately, it will not normally say its solved when its randomized. This would be cheating.</dd> 
<dt><b>-frame <i>color</i></b></dt> 
<dd>This option specifies the color of the frame (resource name &quot;<i>frameColor</i>&quot;).</dd> 
<dt><b>-delay <i>msecs</i></b></dt> 
<dd>This option specifies the number of milliseconds it takes to move pieces (1-50) (resource name &quot;<i>delay</i>&quot;).</dd> 
<dt><b>-[no]sound</b></dt> 
<dd>This option specifies if sliding pieces should make a sound or not (resource name &quot;<i>sound</i>&quot;).</dd> 
<dt><b>-moveSound <i>filename</i></b></dt> 
<dd>This option specifies the file for the move sound the twisting of the puzzle (resource name &quot;<i>moveSound</i>&quot;).</dd> 
<dt><b>-{font|fn} ontname<i></i></b></dt> 
<dd>This option specifies the font that will be used (resource name &quot;<i>font</i>&quot;).</dd> 
<dt><b>-view &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to change the view of the cube for OpenGL with choice of 4 views (resource name &quot;<i>int</i>&quot;).</dd> 
<dt><b>-sizeX &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to change the number of pieces on a edge along x-axis (resource name &quot;<i>sizeX</i>&quot;).</dd> 
<dt><b>-sizeY &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to change the number of pieces on a edge along y-axis (resource name &quot;<i>sizeY</i>&quot;).</dd> 
<dt><b>-sizeZ &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to change the number of pieces on a edge along z-axis (resource name &quot;<i>sizeZ</i>&quot;).</dd> 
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
<dd>This option tells you what version of xrubik you have.</dd>
</dl> <h2>RECORDS</h2>
<p>You must randomize the puzzle before a record is set, otherwise an assumption of cheating is made if it is solved after a get or an auto-solve.</p> <h2>SAVE FORMAT</h2>
<p>Here is the format for the xrubik configuration, starting position, and the movement of its pieces. The format is not standard. The reason is that this is simple to produce and the standard notation is no good for variable number of pieces.</p>
<p>Rubik2d with default colors, not randomized (front is face 2) : <br/> 0 R Red <br/> 1 2 3 Y W G Yellow, White, Green <br/> 4 O Orange <br/> 5 B Blue</p>

<p>sizeX: 1-6 &lt;the number of cubes per row along x-axis&gt;
<br/>
sizeY: 1-6 &lt;the number of cubes per row along y-axis&gt;
<br/>
sizeZ: 1-6 &lt;the number of cubes per row along z-axis&gt;
<br/>
orient: 0-1 &lt;0 false, 1 true; if 1 then lines on pieces to be oriented&gt;
<br/>
practice: 0-1 &lt;0 false, 1 true&gt;
<br/>
moves: 0-MAXINT &lt;total number of moves&gt;</p><p>startingPosition: &lt;2 dimensional array of face and piece position, each face has size1 * size2 pieces, if orient mode then orientation number follows face number: 0 up, 1 right, 2 down, and 3 left&gt;</p> <p>This is then followed by the moves, starting from 1.</p>
<p>move #: &lt;direction&gt; &lt;control&gt; &lt;face&gt; &lt;position&gt;</p><p>Each turn is with respect to a face and position.
<br/>
Position is 0 to size * size - 1. Position 0 is in the upper left.
<br/>
Direction is represented as 0 up, 1 right, 2 down, 3 left, 5 clockwise, and 7 counterclockwise.
<br/>
Control is represented as 0 or 1, 1 if the whole cube is moved at once (here position does not matter), 0 if not. The xrubik record keeper does not count a control move as a move, but here we do.</p><p>If you have a Rubik's Cube you cannot solve (2x2x2, 3x3x3, 4x4x4) enter it in rubik.log file. Have size = 2 or 3, orient = 0, practice = 0, randomized = 1, and moves = 0 and the number representation for the color of the piece (usually 0=R, 1=Y, 2=W, 3=G, 4=O, 5=B). Bring up xrubik, hit 'g' so it will get your configuration and then 's' to solve your cube and then 'w' to write out the steps. Then examine your rubik.log file.</p> <h2>REFERENCES</h2>
<p>Inside Rubik's Cube and Beyond by Christoph Bandelow, Birkhauser, 1982. pp 44, 45, 88, 89</p>
<p>Magic Cubes 1996 Catalog of Dr. Christoph Bandelow.</p>
<p>The Simple Solution To Rubik's Cube, James G. Nourse, June 1981</p>
<p>Rubik's Cube Newsletter by Ideal Aug 1982 Vol.1 No. 2</p>
<p>Rubik's Cube The Solution, Ideal Toy Corporation, 1981</p>
<p>Rubik's Revenge Puzzle The Solution, Ideal Toy Corporation, 1982</p> <h2>SEE ALSO</h2>
<p>X(1), xcubes(6), xtriangles(6), xhexagons(6), xmlink(6), xbarrel(6), xpanex(6), xmball(6), xpyraminx(6), xoct(6), xskewb(6), xdino(6), xbevel(6), xabacus(6)</p> <h2>COPYRIGHTS</h2>
<p>® Copyright 1994-2024, David A. Bagley</p>
<p>Michael B. Martin, &lt;<i>martinm@sps1.phys.vt.edu</i>&gt; wrote an independent program cubist10.c-- for IBM PC. I added the auto-solve code into xrubik, with his permission.</p> <h2>BUG REPORTS AND PROGRAM UPDATES</h2>
<p>Send bugs (or their reports, or fixes) to the author:</p>
<p>David A. Bagley, &lt;<i>bagleyd AT verizon.net</i>&gt;</p>
<p>The latest version is currently at:</p>
<p><i>https://www.sillycycle.com/puzzles.html</i>
<br/>
<i>http://www.ibiblio.org/pub/Linux/games/strategy/</i></p>
