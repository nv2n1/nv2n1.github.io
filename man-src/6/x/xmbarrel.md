---
title: "xmbarrel(6)"
name: "xmbarrel"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xmbarrel/"
description: "xbarrel – Barrel X widget"
---

<p>xbarrel – Barrel X widget</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/games/xbarrel [-geometry [{width}][x{height}][{+-}{xoff}[{+-}{yoff}]]] [-display [{host}]:[{vs}]] [-[no]mono] [-[no]{reverse|rv}] [-{foreground|fg} {color}] [-{background|bg} {color}] [-{border|bd} {color}] [-face{0|1|2|3|4|5} {color}] [-tile {color}] [-frame {color}] [-no]stippleFrame] [-[no]install] [-picture {filename}] [-delay msecs] [-[no]sound] [-bumpSound {filename}] [-moveSound {filename}] [-{font|fn} {fontname}] [-[no]orient] [-[no]pairs] [-[no]practice] [-base {int}] [-userName {string}] [-scoreFile {filename}] [-scores] [-version]</code></pre><h2>DESCRIPTION</h2>
<p>The Barrel, the Billion Barrel, or Wonderful Barrel also seen as the Cylinder Puzzle is of Japanese origin. The puzzle contains 23 beads of 6 different colors. 4 each of 5 different colors arranged in 5 rows and 3 black beads making 3 rows one unit longer. A system of plungers slide all three of the long rows left and right. Two of the plungers sit together and the other (the middle plunger) is separate from the other two. There are 2 separate wheels or disks that rotate about the center axis.</p> <h2>FEATURES</h2>
<p>Press &quot;<b>mouse-left</b>&quot; button to move a tile. Release &quot;<b>mouse-left</b>&quot; button in the same row would move the tile towards the space (unless there is no space in that row). Release on a different row will move the tiles up or down.</p>
<p>Click &quot;<b>mouse-center</b>&quot;, or press &quot;<b>P</b>&quot; or &quot;<b>p</b>&quot; keys to toggle the practice mode (in practice mode the record should say &quot;practice&quot;). This is good for learning moves and experimenting.</p>
<p>Click &quot;<b>mouse-right</b>&quot;, or press &quot;<b>Z</b>&quot; or &quot;<b>z</b>&quot; keys, to randomize the puzzle (this must be done first to set a new record).</p>
<p>Press &quot;<b>G</b>&quot; or &quot;<b>g</b>&quot; keys to read (get) a saved puzzle.</p>
<p>Press &quot;<b>W</b>&quot; or &quot;<b>w</b>&quot; keys to save (write) a puzzle.</p>
<p>Press &quot;<b>U</b>&quot; or &quot;<b>u</b>&quot; keys to undo a move.</p>
<p>Press &quot;<b>R</b>&quot; or &quot;<b>r</b>&quot; keys to redo a move.</p>
<p>Press &quot;<b>C</b>&quot; or &quot;<b>c</b>&quot; keys to clear the puzzle.</p>
<p>Press &quot;<b>S</b>&quot; or &quot;<b>s</b>&quot; keys to start the auto-solver. Only works where oriented is off.</p>
<p>Press &quot;<b>O</b>&quot; or &quot;<b>o</b>&quot; keys to toggle the orient mode. Slightly more challenging on (default is off).</p>
<p>Press &quot;<b>I</b>&quot; or &quot;<b>i</b>&quot; keys to toggle the pairs mode. All the tiles rotate in pairs. This is considerably more challenging on (default is on).</p>
<p>Press &quot;<b>&gt;</b>&quot; or &quot;<b>.</b>&quot; keys to speed up the movement of tiles.</p>
<p>Press &quot;<b>&lt;</b>&quot; or &quot;<b>,</b>&quot; keys to slow down the movement of tiles.</p>
<p>Press &quot;<b>@</b>&quot; key to toggle the sound.</p>
<p>Press &quot;<b>Esc</b>&quot; key to hide program.</p>
<p>Press &quot;<b>Q</b>&quot;, &quot;<b>q</b>&quot;, or &quot;<b>CTRL-C</b>&quot; keys to kill program.</p>
<p>Use the key pad or arrow keys to move without the mouse. <br/> Key pad is defined for Barrel as: <br/> 8 Up <br/> ^ <br/> 4&lt; &gt;6 Left, Right <br/> v <br/> 2 Down</p>
<p>Use the shift key and the up or down arrow keys to rotate all the tiles.</p>
<p>Use the control key and the keypad or arrow keys to reduce or enlarge the complexity of the puzzle.</p>
<p>The title is in the following format (non-motif version):</p>
<p>xbarrel: {norm|ind&lt;control of movement of pairs tiles&gt;} @ (&lt;Number of moves&gt;/{&lt;Record number of moves&gt; &lt;user name&gt;|&quot;NEVER noaccess&quot;|&quot;practice&quot;}) - &lt;Comment&gt;</p><p>Movement of tile pairs are either move together or independent.
<br/>
If there is no record of the current puzzle, it displays &quot;NEVER noaccess&quot;.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-geometry {+|-}<i>X</i>{+|-}<i>Y</i></b></dt> 
<dd>This option sets the initial position of the barrel window (resource name &quot;<i>geometry</i>&quot;).</dd> 
<dt><b>-display <i>host</i>:<i>dpy</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-[no]mono</b></dt> 
<dd>This option allows you to display the barrel window on a color screen as if it were monochrome (resource name &quot;<i>mono</i>&quot;).</dd> 
<dt><b>-[no]{reverse|rv}</b></dt> 
<dd>This option allows you to see the barrel window in reverse video (resource name &quot;<i>reverseVideo</i>&quot;).</dd> 
<dt><b>-{foreground|fg} <i>color</i></b></dt> 
<dd>This option specifies the foreground of the barrel window (resource name &quot;<i>foreground</i>&quot;).</dd> 
<dt><b>-{background|bg} <i>color</i></b></dt> 
<dd>This option specifies the background of the barrel window (resource name &quot;<i>background</i>&quot;).</dd> 
<dt><b>-{border|bd} <i>color</i></b></dt> 
<dd>This option specifies the border color of the tiles in the barrel window (resource name &quot;orderColor<i>&quot;).</i></dd> 
<dt><b>-face{0|1|2|3|4|5} &lt;<i>color</i>&gt;</b></dt> 
<dd>This option allows you to change the color of a face (resource name &quot;<i>faceColorN</i>&quot;). In mono-mode, color is represented as the first letter of the color name. The 0th face is the last face face on barrel because I wanted that one to remain white by default when there are more or</dd> 
<dt><b>-tile <i>color</i></b></dt> 
<dd>This option specifies the tile color of the tiles in the barrel window (resource name &quot;<i>tileColor</i>&quot;). less faces.</dd> 
<dt><b>-frame <i>color</i></b></dt> 
<dd>This option specifies the color of the frame (resource name &quot;<i>frameColor</i>&quot;).</dd> 
<dt><b>-[no]stippleFrame</b></dt> 
<dd>This option allows you to toggle the frame stippling (resource name &quot;<i>stippleFrame</i>&quot;).</dd> 
<dt><b>-[no]install</b></dt> 
<dd>This option specifies if the colormap should be installed or not (resource name &quot;<i>install</i>&quot;).</dd> 
<dt><b>-picture <i>filename</i></b></dt> 
<dd>This option specifies the file for the picture (resource name &quot;<i>picture</i>&quot;).</dd> 
<dt><b>-delay <i>msecs</i></b></dt> 
<dd>This option specifies the number of milliseconds it takes to move a tile or a group of tiles one space (1-50) (resource name &quot;<i>delay</i>&quot;).</dd> 
<dt><b>-[no]sound</b></dt> 
<dd>This option specifies if a sliding tile should make a sound or not (resource name &quot;<i>sound</i>&quot;).</dd> 
<dt><b>-bumpSound <i>filename</i></b></dt> 
<dd>This option specifies the file for the bump sound for the sliding of the tiles (resource name &quot;<i>bumpSound</i>&quot;).</dd> 
<dt><b>-moveSound <i>filename</i></b></dt> 
<dd>This option specifies the file for the move sound for the twisting of the puzzle (resource name &quot;<i>moveSound</i>&quot;).</dd> 
<dt><b>-{font|fn} ontname<i></i></b></dt> 
<dd>This option specifies the font that will be used (resource name &quot;<i>font</i>&quot;).</dd> 
<dt><b>-[no]orient</b></dt> 
<dd>This option allows you to access the oriented mode (resource name &quot;<i>orient</i>&quot;).</dd> 
<dt><b>-[no]pairs</b></dt> 
<dd>This option allows you to access the pairs rigid mode (resource name &quot;<i>pairs</i>&quot;).</dd> 
<dt><b>-[no]practice</b></dt> 
<dd>This option allows you to access the practice mode (resource name &quot;<i>practice</i>&quot;).</dd> 
<dt><b>-base <i>int</i></b></dt> 
<dd>This option specifies the base used (default is base 10) (resource name &quot;<i>base</i>&quot;).</dd> 
<dt><b>-userName <i>string</i></b></dt> 
<dd>This option specifies the user name for any records made or else it will get your login name (resource name &quot;<i>userName</i>&quot;).</dd> 
<dt><b>-scoreFile <i>filename</i></b></dt> 
<dd>Specify an alternative score file (resource name &quot;<i>scoreFile</i>&quot;).</dd> 
<dt><b>-scores</b></dt> 
<dd>This option lists all the recorded scores and then exits.</dd> 
<dt><b>-version</b></dt> 
<dd>This option tells you what version of xbarrel you have.</dd>
</dl> <h2>RECORDS</h2>
<p>You must randomize the puzzle before a record is set, otherwise an assumption of cheating is made if it is solved after a get.</p> <h2>SAVE FORMAT</h2>
<p>Here is the format for the xbarrel configuration, starting position, and the movement of its pieces.</p>

<p>pairs: 0-1 &lt;0 false, 1 true; if 1 then pairs of rings move together&gt;
<br/>
orient: 0-1 &lt;0 false, 1 true; if 1 then chain linked in order&gt;
<br/>
moves: 0-MAXINT &lt;total number of moves&gt;</p><p>startingPosition: &lt;array of tile positions where 0 is the empty space&gt;</p> <p>This is then followed by the moves, starting from 1.</p>
<p>move #: &lt;direction&gt; &lt;tile&gt; &lt;shift&gt;</p><p>Direction is represented as 0 up, 1 right, 2 down, and 3 left.
<br/>
Tile is the column of tile.
<br/>
Shift is represented as 0 or 1, 1 if the whole puzzle is moved at once (here Tile does not matter), 0 if not. The xbarrel record keeper does not count a control move as a move, but here we do.</p><h2>REFERENCES</h2>
<p>L. E. Horden, Sliding Piece Puzzles (Recreations in Mathematics Series), Oxford University Press 1986, Plate X.</p>
<p>James G Nourse, The Simple Solutions to Cubic, Puzzles, Bantam Books, New York, November 1981, pp 25-42.</p>
<p>John Ewing &amp; Czes Kosniowski, Puzzle it Out: Cubes Groups and Puzzles, Cambridge University Press, New York, 1982, pp 50-54?</p> <h2>SEE ALSO</h2>
<p>X(1), xcubes(6), xtriangles(6), xhexagons(6), xmlink(6), xpanex(6), xmball(6), xpyraminx(6), xoct(6), xrubik(6), xskewb(6), xdino(6), xbevel(6), xabacus(6)</p> <h2>COPYRIGHTS</h2>
<p>® Copyright 1994-2024, David A. Bagley</p> <h2>BUG REPORTS AND PROGRAM UPDATES</h2>
<p>Send bugs (or their reports, or fixes) to the author:</p>
<p>David A. Bagley, &lt;<i>bagleyd AT verizon.net</i>&gt;</p>
<p>The latest version is currently at:</p>
<p><i>https://www.sillycycle.com/puzzles.html</i>
<br/>
<i>http://www.ibiblio.org/pub/Linux/games/strategy/</i></p>
