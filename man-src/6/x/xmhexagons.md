---
title: "xmhexagons(6)"
name: "xmhexagons"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xmhexagons/"
description: "xhexagons – Hexagons X widget"
---

<p>xhexagons – Hexagons X widget</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/games/xhexagons [-geometry [{width}][x{height}][{+-}{xoff}[{+-}{yoff}]]] [-display [{host}]:[{vs}]] [-[no]mono] [-[no]{reverse|rv}] [-{foreground|fg} {color}] [-{background|bg} {color}] [-tile {color}] [-text {color}] [-frame {color}] [-[no]stippleFrame] [-delay msecs] [-[no]sound] [-bumpSound {filename}] [-{font|fn} {fontname}] [-size{X|Y} {int}] [-[no]corners] [-base {int}] [-userName {string}] [-scoreFile {filename}] [-scores] [-version]</code></pre><h2>DESCRIPTION</h2>
<p>A sliding tile puzzle. A hexagonal version of the 15 puzzle. The 17 puzzle was conceived of by Alwin Vietor and marketed in 1885 in Germany as &quot;Trilemma&quot; with round pieces. Sam Cornwell rediscovered this in 1989 with &quot;Clockblocks&quot; of which 12 were numbered using hexagonal pieces. Also he produced a smaller 12 block puzzle with 9 that were numbered called &quot;Ninefield&quot;. Also Bernhard Wiezorke came up with the similar 17 puzzle, &quot;Hexafax, the New Fifteen Puzzle&quot;, in 1991 and a smaller 11 piece &quot;Counterfax&quot; of which 8 were numbered.</p> <h2>FEATURES</h2>
<p>If corners mode on: Press &quot;<b>mouse-left</b>&quot; button to move a tile, then release &quot;<b>mouse-left</b>&quot; button on a space. It will not move if blocked. One can only move one tile at a time. The only tiles that can be moved are the tiles next to both spaces. <br/> If corners mode off: Click &quot;<b>mouse-left</b>&quot; button to move a tile. Notice that one can move more than one tile at a time by clicking on the tile farthest from the space but in line with the space. Clicks on the space, or clicks on tiles that are not in line with the space, will not move tiles.</p>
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
<p>Use the key pad or arrow keys to move without the mouse. <br/> Key pad is defined for Hexagons as: <br/> 7 9 Upper Left, Upper Right</p>
<p> <br/> ^</p>
<p>4&lt; &gt;6 Left, Right</p>
<p> <br/> v</p>
<p>1 3 Lower Left, Lower Right</p>
<p>The control key allows you to change the complexity of xhexagons. Hold down control key and use the keypad or arrow keys to reduce or enlarge puzzle complexity.</p>
<p>The title is in the following format (non-motif version):</p>
<p>xhexagons: &lt;size&gt; @ (&lt;Number of moves&gt;/{&lt;Record number of moves&gt; &lt;user name&gt;|&quot;NEVER noaccess&quot;}) - &lt;Comment&gt;</p><p>If there is no record of the current puzzle, it displays &quot;NEVER noaccess&quot;.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-geometry {+|-}<i>X</i>{+|-}<i>Y</i></b></dt> 
<dd>This option sets the initial position of the hexagons window (resource name &quot;<i>geometry</i>&quot;).</dd> 
<dt><b>-display <i>host</i>:<i>dpy</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-[no]mono</b></dt> 
<dd>This option allows you to display the hexagons window on a color screen as if it were monochrome (resource name &quot;<i>mono</i>&quot;).</dd> 
<dt><b>-[no]{reverse|rv}</b></dt> 
<dd>This option allows you to see the hexagons window in reverse video (resource name &quot;<i>reverseVideo</i>&quot;).</dd> 
<dt><b>-{foreground|fg} <i>color</i></b></dt> 
<dd>This option specifies the foreground of the hexagons window (resource name &quot;<i>foreground</i>&quot;).</dd> 
<dt><b>-{background|bg} <i>color</i></b></dt> 
<dd>This option specifies the background of the hexagons window (resource name &quot;<i>background</i>&quot;).</dd> 
<dt><b>-tile <i>color</i></b></dt> 
<dd>This option specifies the tile color of the tiles in the hexagons window (resource name &quot;<i>tileColor</i>&quot;).</dd> 
<dt><b>-text <i>color</i></b></dt> 
<dd>This option specifies the text color of the tiles in the hexagons window (resource name &quot;<i>textColor</i>&quot;).</dd> 
<dt><b>-frame <i>color</i></b></dt> 
<dd>This option specifies the color of the frame (resource name &quot;<i>frameColor</i>&quot;).</dd> 
<dt><b>-[no]stippleFrame</b></dt> 
<dd>This option allows you to toggle the frame stippling (resource name &quot;<i>stippleFrame</i>&quot;).</dd> 
<dt><b>-delay <i>msecs</i></b></dt> 
<dd>This option specifies the number of milliseconds it takes to move a tile or a group of tiles one space (1-50) (resource name &quot;<i>delay</i>&quot;).</dd> 
<dt><b>-[no]sound</b></dt> 
<dd>This option specifies if a sliding tile should make a sound or not (resource name &quot;<i>sound</i>&quot;).</dd> 
<dt><b>-bumpSound <i>filename</i></b></dt> 
<dd>This option specifies the file for the bump sound for the sliding of the tiles (resource name &quot;<i>bumpSound</i>&quot;).</dd> 
<dt><b>-{font|fn} ontname<i></i></b></dt> 
<dd>This option specifies the font that will be used (resource name &quot;<i>font</i>&quot;).</dd> 
<dt><b>-size{X|Y} &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to change the number of hexagons in a row or column (resource names &quot;<i>sizeX</i>&quot;, &quot;<i>sizeY</i>&quot;).</dd> 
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
<dd>This option tells you what version of xhexagons you have.</dd>
</dl> <h2>RECORDS</h2>
<p>You must randomize or clear the puzzle before a record is set, otherwise an assumption of cheating is made if it is solved after a get.</p> <h2>SAVE FORMAT</h2>
<p>Here is the format for the xhexagons configuration, starting position, and the movement of its pieces.</p>

<p>corners: 0-1 &lt;0 false, 1 true; if 0 then hexagon corners are all snipped&gt;
<br/>
sizeX: 1-10 &lt;number of columns of tiles&gt;
<br/>
sizeY: 1-10 &lt;number of rows of tiles&gt;
<br/>
moves: 0-MAXINT &lt;total number of moves&gt;</p><p>startingPosition: &lt;array of tile positions where 0 is the empty space for the HIGH hexagon and -1 is the empty space for the LOW hexagon (if present)&gt;</p> <p>This is then followed by the moves, starting from 1.</p>
<p>move #: &lt;direction&gt;</p><p>Direction is represented as 0 upper right, 1 right, 2 lower right, 3 lower left, 4 left, and 5 upper left.</p><h2>REFERENCES</h2>
<p>Dieter Gebhardt, &quot;From Trilemma to Counterfax&quot;, CFF 53, October 2000, pp 8-10.</p>
<p>Sam Cornwell, &quot;Ninefield: a Sliding Block Puzzle&quot;, CFF 57, March 2002, pp 4-5.</p>
<p>Dieter Gebhardt, &quot;Ninefield Revisited&quot;, CFF 58, July 2002, p 21.</p>
<p>Bernhard Wiezorke, &quot;Hexafax, the New Fifteen Puzzle&quot; brochure</p> <h2>SEE ALSO</h2>
<p>X(1), xcubes(6), xtriangles(6), xmlink(6), xbarrel(6), xpanex(6), xmball(6), xpyraminx(6), xoct(6), xrubik(6), xskewb(6), xdino(6), xbevel(6), xabacus(6)</p> <h2>COPYRIGHTS</h2>
<p>® Copyright 1994-2024, David A. Bagley</p> <h2>BUG REPORTS AND PROGRAM UPDATES</h2>
<p>Send bugs (or their reports, or fixes) to the author:</p>
<p>David A. Bagley, &lt;<i>bagleyd AT verizon.net</i>&gt;</p>
<p>The latest version is currently at:</p>
<p><i>https://www.sillycycle.com/puzzles.html</i>
<br/>
<i>http://www.ibiblio.org/pub/Linux/games/strategy/</i></p>
