---
title: "xmdino(6)"
name: "xmdino"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xmdino/"
description: "xdino – Dino X widgets"
---

<p>xdino – Dino X widgets</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/games/xdino [-geometry [{width}][x{height}][{+-}{xoff}[{+-}{yoff}]]] [-display [{host}]:[{vs}]] [-[no]mono] [-[no]{reverse|rv}] [-{foreground|fg} {color}] [-{background|bg} {color}] [-{border|bd} {color}] [-face{0|1|2|3|4|5} {color}] [-frame {color}] [-delay msecs] [-[no]sound] [-moveSound {filename}] [-{font|fn} {fontname}] [-view {int}] [-{mode {int} | both}] [-[no]orient] [-[no]practice] [-userName {string}] [-scoreFile {filename}] [-scores] [-version]</code></pre><h2>DESCRIPTION</h2>
<p>The physical puzzle has period 3 turning (i.e. the points turn with 120 degree intervals) is called a Triangle - 4 Cube - Dinosaur with colored dinosaurs on it, (or Triangle - 4 Cube - 6 Colors with solid colors, (a 4 color and a 2 color are also available with point oriented coloring)) manufactured by The International Puzzle &amp; Games (Great Animation International Corporation). The period 2 turning (i.e. the edges turn with 180 degree intervals) was suggested by Derek Bosch &lt;bosch@sgi.com&gt;.</p> <h2>FEATURES</h2>
<p>Press &quot;<b>mouse-left</b>&quot; button to move a piece. Release &quot;<b>mouse-left</b>&quot; button on a piece on the same face. The pieces will then turn towards where the mouse button was released.</p>
<p>Click &quot;<b>mouse-center</b>&quot;, or press &quot;<b>P</b>&quot; or &quot;<b>p</b>&quot; keys to toggle the practice mode (in practice mode the record should say &quot;practice&quot;). This is good for learning moves and experimenting.</p>
<p>Click &quot;<b>mouse-right</b>&quot;, or press &quot;<b>Z</b>&quot; or &quot;<b>z</b>&quot; keys, to randomize the puzzle (this must be done first to set a new record).</p>
<p>Press &quot;<b>G</b>&quot; or &quot;<b>g</b>&quot; keys to read (get) a saved puzzle.</p>
<p>Press &quot;<b>W</b>&quot; or &quot;<b>w</b>&quot; keys to save (write) a puzzle.</p>
<p>Press &quot;<b>U</b>&quot; or &quot;<b>u</b>&quot; keys to undo a move.</p>
<p>Press &quot;<b>R</b>&quot; or &quot;<b>r</b>&quot; keys to redo a move.</p>
<p>Press &quot;<b>C</b>&quot; or &quot;<b>c</b>&quot; keys to clear the puzzle.</p>
<p>Press &quot;<b>S</b>&quot; or &quot;<b>s</b>&quot; keys to start auto-solver.</p>
<p>Press &quot;<b>O</b>&quot; or &quot;<b>o</b>&quot; keys to toggle the orient mode. One has to orient the faces in orient mode, besides getting all the faces to be the same color. To do this one has to get the lines to be oriented in the same direction. This does add complexity, (ever so slightly, there are only 2 possibilities), so there are 2 sets of records.</p>
<p>Press &quot;<b>2</b>&quot;, &quot;<b>3</b>&quot;, &quot;<b>B</b>&quot;, or &quot;<b>b</b>&quot; keys (not the keypad 2, 3) to change modes to Period 2, Period 3, or Both.</p>
<p>Press &quot;<b>V</b>&quot; or &quot;<b>v</b>&quot; keys to change the view of the puzzle.</p>
<p>Press &quot;<b>&gt;</b>&quot; or &quot;<b>.</b>&quot; keys to speed up the movement of pieces (not implemented).</p>
<p>Press &quot;<b>&lt;</b>&quot; or &quot;<b>,</b>&quot; keys to slow down the movement of pieces (not implemented).</p>
<p>Press &quot;<b>@</b>&quot; key to toggle the sound.</p>
<p>Press &quot;<b>Esc</b>&quot; key to hide program.</p>
<p>Press &quot;<b>Q</b>&quot;, &quot;<b>q</b>&quot;, or &quot;<b>CTRL-C</b>&quot; keys to kill program.</p>
<p>Use the key pad or arrow keys to move without the mouse. <br/> Key pad is defined for the Dino2d as: <br/> / Counterclockwise</p>
<p>7 8 9 Upper Left, Up, Upper Right <br/> ^ <br/> 4&lt;5&gt;6 Left, Clockwise, Right <br/> v <br/> 1 2 3 Lower Left, Down, Lower Right</p>
<p>Key pad for other than Dino2d, use must use your intuition (is this a cop out or what?). The key pad is defined differently depending on which side of the cube your mouse is pointing at.</p>
<p>Use the alt key and the left mouse button, keypad, or arrow keys to move the center of the cube. The 2 opposite corners do not move.</p>
<p>Use the shift keys and the left mouse button, keypad, or arrow key to access &quot;Period 2&quot; turns from &quot;Both&quot; mode, otherwise it assumes &quot;Period 3&quot; turning. Edges turn in &quot;Period 2&quot; and corners turn in &quot;Period 3&quot;. The &quot;Period 2&quot; mode has extra cuts around the faces.</p>
<p>Use the control key and the left mouse button, keypad, or arrow keys to move the whole cube. This is not recorded as a turn.</p>
<p>The title is in the following format (non-motif non-opengl version):</p>
<p>xdino{2|3}d&lt;dimension&gt;.{2|3|both&lt;turning modes&gt;}: (&lt;Number of moves&gt;/{&lt;Record number of moves&gt; &lt;user name&gt;|&quot;NEVER noaccess&quot;|&quot;practice&quot;}) - &lt;Comment&gt;</p><p>If there is no record of the current puzzle, it displays &quot;NEVER noaccess&quot;.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-geometry {+|-}<i>X</i>{+|-}<i>Y</i></b></dt> 
<dd>This option sets the initial position of the dino window (resource name &quot;<i>geometry</i>&quot;).</dd> 
<dt><b>-display <i>host</i>:<i>dpy</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-[no]mono</b></dt> 
<dd>This option allows you to display the dino window on a color screen as if it were monochrome (resource name &quot;<i>mono</i>&quot;).</dd> 
<dt><b>-[no]{reverse|rv}</b></dt> 
<dd>This option allows you to see the dino window in reverse video (resource name &quot;<i>reverseVideo</i>&quot;).</dd> 
<dt><b>-{foreground|fg} <i>color</i></b></dt> 
<dd>This option specifies the foreground of the dino window (resource name &quot;<i>foreground</i>&quot;).</dd> 
<dt><b>-{background|bg} <i>color</i></b></dt> 
<dd>This option specifies the background of the dino window (resource name &quot;<i>background</i>&quot;).</dd> 
<dt><b>-{border|bd} <i>color</i></b></dt> 
<dd>This option specifies the border color of the pieces in the dino window (resource name &quot;<i>borderColor</i>&quot;).</dd> 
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
<dd>This option tells you what version of xdino you have.</dd>
</dl> <h2>RECORDS</h2>
<p>You must randomize the puzzle before a record is set, otherwise an assumption of cheating is made if it is solved after a get or an auto-solve.</p> <h2>SAVE FORMAT</h2>
<p>Here is the format for the xdino configuration, starting position, and the movement of its pieces.</p>
<p>Dino2d with default colors, not randomized: <br/> 0 R Red <br/> 1 2 3 B Y G Blue, Yellow, Green <br/> 4 W White <br/> 5 O Orange</p>

<p>mode: 2-4 &lt;period 2 turning, period 3 turning, or both (4)&gt;
<br/>
orient: 0-1 &lt;O false, 1 true; if 1 then lines on pieces are to be oriented&gt;
<br/>
practice: 0-1 &lt;0 false, 1 true&gt;
<br/>
moves: 0-MAXINT &lt;total number of moves&gt;</p><p>startingPosition: &lt;2 dimensional array of face and edge position, each face 4 edge pieces, if orient mode then orientation number follows face number: 0 up, 1 right, 2 down, and 3 left&gt;</p> <p>This is then followed by the moves, starting from 1.</p>
<p>move #: &lt;direction&gt; &lt;style&gt; &lt;control&gt; &lt;face&gt; &lt;edge&gt;</p><p>Each turn is with respect to a corner on a face.
<br/>
The edges start at the top and work clockwise.
<br/>
Direction is represented as 0 upper right, 1 lower right, 2 lower left, 3 upper left, 5 clockwise, 7 counterclockwise, 8 up, 9 right, 10 down, and 11 left.
<br/>
Style is represented as 0, 1, or 2, 0 if just a corner is rotated, 1 if the center of the cube is moved, and 2 if a period 2 twist.
<br/>
Control is represented as 0 or 1, 1 if the whole cube is moved at once (here the edge does not matter), 0 if not. The xdino record keeper does not count a control move as a move, but here we do.</p><h2>REFERENCES</h2>
<p>International Puzzles &amp; Games Catalog</p> <h2>SEE ALSO</h2>
<p>X(1), xcubes(6), xtriangles(6), xhexagons(6), xmlink(6), xbarrel(6), xpanex(6), xmball(6), xpyraminx(6), xoct(6), xrubik(6), xskewb(6), xbevel(6), xabacus(6)</p> <h2>COPYRIGHTS</h2>
<p>® Copyright 1995-2024, David A. Bagley</p> <h2>BUG REPORTS AND PROGRAM UPDATES</h2>
<p>Send bugs (or their reports, or fixes) to the author:</p>
<p>David A. Bagley, &lt;<i>bagleyd AT verizon.net</i>&gt;</p>
<p>The latest version is currently at:</p>
<p><i>https://www.sillycycle.com/puzzles.html</i>
<br/>
<i>http://www.ibiblio.org/pub/Linux/games/strategy/</i></p>
