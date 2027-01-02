---
title: "xmtriangles(6)"
name: "xmtriangles"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xmtriangles/"
description: "xtriangles – Triangles X widget"
---

<p>xtriangles – Triangles X widget</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/games/xtriangles [-geometry [{width}][x{height}][{+-}{xoff}[{+-}{yoff}]]] [-display [{host}]:[{vs}]] [-[no]mono] [-[no]{reverse|rv}] [-{foreground|fg} {color}] [-{background|bg} {color}] [-tile {color}] [-text {color}] [-frame {color}] [-[no]stippleFrame] [-delay msecs] [-[no]sound] [-bumpSound {filename}] [-{font|fn} {fontname}] [-size{X|Y} {int}] [-[no]corners] [-base {int}] [-userName {string}] [-scoreFile {filename}] [-scores] [-version]</code></pre><h2>DESCRIPTION</h2>
<p>A sliding tile puzzle. A triangular version of the 15 puzzle which was originally made around 1879 (the 14-15 puzzle of Sam Loyd was made soon after). T. R. Dawson in Original Puzzles has a similar puzzle with 4 diamond- and 6 triangular-shaped pieces. This puzzle is easier to solve than 15 puzzle with corner mode on and probably about the same with corner mode off.</p> <h2>FEATURES</h2>
<p>If corners mode on: click &quot;<b>mouse-left</b>&quot; button to move a tile. Notice that one can move more than one tile at a time by clicking on the tile farthest from the spaces and in line with the spaces. Clicks on the spaces or clicks on tiles that are not in line with the spaces, will not move tiles. <br/> If corners mode off: click &quot;<b>mouse-left</b>&quot; button to move a tile. One can only move one tile at a time. The only tiles that can be moved are the tiles next to the space. Clicks on the space, or clicks on tiles that are not in line with the space, will not move tiles.</p>
<p>Click &quot;<b>mouse-right</b>&quot; button, or press &quot;<b>C</b>&quot; or &quot;<b>c</b>&quot; keys, to clear the puzzle.</p>
<p>Press &quot;<b>G</b>&quot; or &quot;<b>g</b>&quot; keys to read (get) a saved puzzle.</p>
<p>Press &quot;<b>W</b>&quot; or &quot;<b>w</b>&quot; keys to save (write) a puzzle.</p>
<p>Press &quot;<b>U</b>&quot; or &quot;<b>u</b>&quot; keys to undo a move.</p>
<p>Press &quot;<b>R</b>&quot; or &quot;<b>r</b>&quot; keys to redo a move.</p>
<p>Press &quot;<b>Z</b>&quot; or &quot;<b>z</b>&quot; keys to randomize the puzzle. New records can only be set from a cleared state.</p>
<p>&quot;<b>S</b>&quot; or &quot;<b>s</b>&quot; keys reserved for the auto-solver (not implemented).</p>
<p>Press &quot;<b>M</b>&quot; or &quot;<b>m</b>&quot; keys to toggle corners mode. (Default is on).</p>
<p>Press &quot;<b>&gt;</b>&quot; or &quot;<b>.</b>&quot; keys to speed up the movement of tiles.</p>
<p>Press &quot;<b>&lt;</b>&quot; or &quot;<b>,</b>&quot; keys to slow down the movement of tiles.</p>
<p>Press &quot;<b>@</b>&quot; key to toggle the sound.</p>
<p>Press &quot;<b>Esc</b>&quot; key to hide program.</p>
<p>Press &quot;<b>Q</b>&quot;, &quot;<b>q</b>&quot;, or &quot;<b>CTRL-C</b>&quot; keys to kill program.</p>
<p>Use the key pad or arrow keys to move without the mouse. <br/> Key pad is defined for Triangles as: <br/> 7 8 9 Upper Left, Up (no corners), Upper Right</p>
<p> <br/> ^</p>
<p>4&lt; &gt;6 Left, Right</p>
<p> <br/> v</p>
<p>1 2 3 Lower Left, Down (no corners), Lower Right</p>
<p>The control key allows you to change the complexity of xtriangles. Hold down control key and use the keypad or arrow keys to reduce or enlarge puzzle complexity.</p>
<p>The title is in the following format (non-motif version):</p>
<p>xtriangles: &lt;size&gt; @ (&lt;Number of moves&gt;/{&lt;Record number of moves&gt; &lt;user name&gt;|&quot;NEVER noaccess&quot;}) - &lt;Comment&gt;</p><p>If there is no record of the current puzzle, it displays &quot;NEVER noaccess&quot;.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-geometry {+|-}<i>X</i>{+|-}<i>Y</i></b></dt> 
<dd>This option sets the initial position of the triangles window (resource name &quot;<i>geometry</i>&quot;).</dd> 
<dt><b>-display <i>host</i>:<i>dpy</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-[no]mono</b></dt> 
<dd>This option allows you to display the triangles window on a color screen as if it were monochrome (resource name &quot;<i>mono</i>&quot;).</dd> 
<dt><b>-[no]{reverse|rv}</b></dt> 
<dd>This option allows you to see the triangles window in reverse video (resource name &quot;<i>reverseVideo</i>&quot;).</dd> 
<dt><b>-{foreground|fg} <i>color</i></b></dt> 
<dd>This option specifies the foreground of the triangles window (resource name &quot;<i>foreground</i>&quot;).</dd> 
<dt><b>-{background|bg} <i>color</i></b></dt> 
<dd>This option specifies the background of the triangles window (resource name &quot;<i>background</i>&quot;).</dd> 
<dt><b>-tile <i>color</i></b></dt> 
<dd>This option specifies the tile color of the tiles in the triangles window (resource name &quot;<i>tileColor</i>&quot;).</dd> 
<dt><b>-text <i>color</i></b></dt> 
<dd>This option specifies the text color of the tiles in the triangles window (resource name &quot;<i>textColor</i>&quot;).</dd> 
<dt><b>-frame <i>color</i></b></dt> 
<dd>This option specifies the color of the frame (resource name &quot;<i>frameColor</i>&quot;).</dd> 
<dt><b>-[no]stippleFrame</b></dt> 
<dd>This option allows you to toggle the frame stippling (resource name &quot;<i>stippleFrame</i>&quot;).</dd> 
<dt><b>-delay <i>msecs</i></b></dt> 
<dd>This option specifies the number of milliseconds it takes to move a tile or a group of tiles one space (1-50) (resource name &quot;<i>delay</i>&quot;).</dd> 
<dt><b>-[no]sound</b></dt> 
<dd>This option specifies if a sliding tile should make a sound or not (resource name &quot;<i>sound</i>&quot;).</dd> 
<dt><b>-bumpSound <i>filename</i></b></dt> 
<dd>This option specifies the file for the bump sound for the sliding the tiles (resource name &quot;<i>bumpSound</i>&quot;).</dd> 
<dt><b>-{font|fn} ontname<i></i></b></dt> 
<dd>This option specifies the font that will be used (resource name &quot;<i>font</i>&quot;).</dd> 
<dt><b>-size{X|Y} &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to change the number of triangles in a row or column (resource names &quot;<i>sizeX</i>&quot;, &quot;<i>sizeY</i>&quot;).</dd> 
<dt><b>-corners</b></dt> 
<dd>This option specifies the mode where movement is very restrictive (resource name &quot;<i>corners</i>&quot;).</dd> 
<dt><b>-nocorners</b></dt> 
<dd>This option specifies the mode where movement is very easy (resource name <br/> &quot;<i>corners</i>&quot;).</dd> 
<dt><b>-base <i>int</i></b></dt> 
<dd>This option specifies the base used (default is base 10) (resource name &quot;<i>base</i>&quot;).</dd> 
<dt><b>-userName <i>string</i></b></dt> 
<dd>This option specifies the user name for any records made or else it will get your login name (resource name &quot;<i>userName</i>&quot;).</dd> 
<dt><b>-scoreFile <i>filename</i></b></dt> 
<dd>Specify an alternative score file (resource name &quot;<i>scoreFile</i>&quot;).</dd> 
<dt><b>-scores</b></dt> 
<dd>This option lists all the recorded scores and then exits.</dd> 
<dt><b>-version</b></dt> 
<dd>This option tells you what version of xtriangles you have.</dd>
</dl> <h2>RECORDS</h2>
<p>You must randomize or clear the puzzle before a record is set, otherwise an assumption of cheating is made if it is solved after a get.</p> <h2>SAVE FORMAT</h2>
<p>Here is the format for the xtriangles configuration, starting position, and the movement of its pieces.</p>

<p>corners: 0-1 &lt;0 false, 1 true; if 0 then triangle corners are all snipped&gt;
<br/>
sizeX: 1-10 &lt;number of top tiles in a row with the same orientation as the puzzle&gt;
<br/>
sizeY: 1-10 &lt;number of rows of tiles&gt;
<br/>
moves: 0-MAXINT &lt;total number of moves&gt;</p><p>startingPosition: &lt;array of tile positions where 0 is the empty space for the UP triangle and -1 is the empty space for the DOWN triangle&gt;</p> <p>This is then followed by the moves, starting from 1.</p>
<p>move #: &lt;direction&gt;</p><p>Direction is represented as 0 upper right, 1 right, 2 lower right, 3 lower left, 4 left, and 5 upper left.</p><h2>REFERENCES</h2>
<p>L. E. Horden, Sliding Piece Puzzles (Recreations in Mathematics Series), Oxford University Press 1986, pp 1, 148, 149.</p>
<p>Jerry Slocum &amp; Jack Botermans, Puzzles Old &amp; New (How to Make and Solve Them), University of Washington Press, Seattle, 1987, pp 126, 127.</p> <h2>SEE ALSO</h2>
<p>X(1), xcubes(6), xhexagons(6), xmlink(6), xbarrel(6), xpanex(6), xmball(6), xpyraminx(6), xoct(6), xrubik(6), xskewb(6), xdino(6), xbevel(6), xabacus(6)</p> <h2>COPYRIGHTS</h2>
<p>® Copyright 1994-2024, David A. Bagley</p> <h2>BUG REPORTS AND PROGRAM UPDATES</h2>
<p>Send bugs (or their reports, or fixes) to the author:</p>
<p>David A. Bagley, &lt;<i>bagleyd AT verizon.net</i>&gt;</p>
<p>The latest version is currently at:</p>
<p><i>https://www.sillycycle.com/puzzles.html</i>
<br/>
<i>http://www.ibiblio.org/pub/Linux/games/strategy/</i></p>
