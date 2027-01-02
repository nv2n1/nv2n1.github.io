---
title: "xmcubes(6)"
name: "xmcubes"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xmcubes/"
description: "xcubes – Cubes X widget"
---

<p>xcubes – Cubes X widget</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/games/xcubes [-geometry [{width}][x{height}][{+-}{xoff}[{+-}{yoff}]]] [-display [{host}]:[{vs}]] [-[no]mono] [-[no]{reverse|rv}] [-{foreground|fg} {color}] [-{background|bg} {color}] [-block {color}] [-text {color}] [-frame {color}] [-[no]stippleFrame] [-[no]install] [-picture {filename}] [-delay msecs] [-[no]sound] [-bumpSound {filename}] [-dripSound {filename}] [-{font|fn} {fontname}] [-size{X|Y|Z} {int}] [-base {int}] [-userName {string}] [-scoreFile {filename}] [-scores] [-version]</code></pre><h2>DESCRIPTION</h2>
<p>A 3D sliding block puzzle. The cubes represented are flattened out on the plane. If the Blocks Z slider is greater than 1, then each group of boxes is a layer of the puzzle. If the Blocks Z slider = 1, then this is a simple 15 tile puzzle. The 15 puzzle was originally made around 1880 by Noyes Chapman (the 14-15 puzzle of Sam Loyd was made soon after). Similar 3D puzzles include BloxBox; Qrazy Qube (2x2x2) by P. Hein of Denmark and Varikon Box 'L (3x3x3) (Hungary) and Mad Marbles (3x3x3) by Toys &amp; Games International USA.</p> <h2>FEATURES</h2>
<p>Click &quot;<b>mouse-left</b>&quot; button to move a block. Clicks on a space, or clicks on blocks that are not in line with a space, will not move the blocks. Notice, one can move more than one block at a time by clicking on the block farthest from the space but still in line with the space. Since you only have a 2-D screen, the next level down is either the box to the right of the current box or the bottom of the current box.</p>
<p>Click &quot;<b>mouse-right</b>&quot; button, or press &quot;<b>C</b>&quot; or &quot;<b>c</b>&quot; keys, to clear the puzzle.</p>
<p>Press &quot;<b>G</b>&quot; or &quot;<b>g</b>&quot; keys to read (get) a saved puzzle.</p>
<p>Press &quot;<b>W</b>&quot; or &quot;<b>w</b>&quot; keys to save (write) a puzzle.</p>
<p>Press &quot;<b>U</b>&quot; or &quot;<b>u</b>&quot; keys to undo a move.</p>
<p>Press &quot;<b>R</b>&quot; or &quot;<b>r</b>&quot; keys to redo a move.</p>
<p>Press &quot;<b>Z</b>&quot; or &quot;<b>z</b>&quot; keys to randomize the puzzle. New records can only be set from a cleared state.</p>
<p>Press &quot;<b>S</b>&quot; or &quot;<b>s</b>&quot; keys to start the auto-solver. Only works where x=1 or y=1 or z=1.</p>
<p>Press &quot;<b>I</b>&quot; or &quot;<b>i</b>&quot; keys to move a block in.</p>
<p>Press &quot;<b>O</b>&quot; or &quot;<b>o</b>&quot; keys to move a block out.</p>
<p>Press &quot;<b>&gt;</b>&quot; or &quot;<b>.</b>&quot; keys to speed up the movement of blocks.</p>
<p>Press &quot;<b>&lt;</b>&quot; or &quot;<b>,</b>&quot; keys to slow down the movement of blocks.</p>
<p>Press &quot;<b>@</b>&quot; key to toggle the sound.</p>
<p>Press &quot;<b>Esc</b>&quot; key to hide program.</p>
<p>Press &quot;<b>Q</b>&quot;, &quot;<b>q</b>&quot;, or &quot;<b>CTRL-C</b>&quot; keys to kill program.</p>
<p>Use the key pad or arrow keys to move without the mouse. <br/> Key pad is defined for Cubes as: <br/> / Out</p>
<p> <br/> 8 Up <br/> ^ <br/> 4&lt;5&gt;6 Left, In, Right <br/> v <br/> 2 Down</p>
<p>The control key allows you to change the complexity of xcubes. Hold down control key and use the keypad or arrow keys to reduce or enlarge puzzle complexity.</p>
<p>The title is in the following format (non-motif version):</p>
<p>xcubes: &lt;Number of columns&gt;x&lt;Number of rows&gt;x&lt;Number of stacks&gt; @ (&lt;Number of moves&gt;/{&lt;Record number of moves&gt; &lt;user name&gt;|&quot;NEVER noaccess&quot;}) - &lt;Comment&gt;</p><p>If there is no record of the current puzzle, it displays &quot;NEVER noaccess&quot;.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-geometry {+|-}<i>X</i>{+|-}<i>Y</i></b></dt> 
<dd>This option sets the initial position of the cubes window (resource name &quot;<i>geometry</i>&quot;).</dd> 
<dt><b>-display <i>host</i>:<i>dpy</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-[no]mono</b></dt> 
<dd>This option allows you to display the cubes window on a color screen as if it were monochrome (resource name &quot;<i>mono</i>&quot;).</dd> 
<dt><b>-[no]{reverse|rv}</b></dt> 
<dd>This option allows you to see the cubes window in reverse video (resource name &quot;<i>reverseVideo</i>&quot;).</dd> 
<dt><b>-{foreground|fg} <i>color</i></b></dt> 
<dd>This option specifies the foreground of the cubes window (resource name &quot;<i>foreground</i>&quot;).</dd> 
<dt><b>-{background|bg} <i>color</i></b></dt> 
<dd>This option specifies the background of the cubes window (resource name &quot;<i>background</i>&quot;).</dd> 
<dt><b>-block <i>color</i></b></dt> 
<dd>This option specifies the block color of the blocks in the cubes window (resource name &quot;<i>blockColor</i>&quot;).</dd> 
<dt><b>-text <i>color</i></b></dt> 
<dd>This option specifies the text color of the blocks in the cubes window (resource name &quot;<i>textColor</i>&quot;).</dd> 
<dt><b>-frame <i>color</i></b></dt> 
<dd>This option specifies the color of the frame (resource name &quot;<i>frameColor</i>&quot;).</dd> 
<dt><b>-[no]stippleFrame</b></dt> 
<dd>This option allows you to toggle the frame stippling (resource name &quot;<i>stippleFrame</i>&quot;).</dd> 
<dt><b>-[no]install</b></dt> 
<dd>This option specifies if the colormap should be installed or not (resource name &quot;<i>install</i>&quot;).</dd> 
<dt><b>-picture <i>filename</i></b></dt> 
<dd>This option specifies the file for the picture (resource name &quot;<i>picture</i>&quot;).</dd> 
<dt><b>-delay <i>msecs</i></b></dt> 
<dd>This option specifies the number of milliseconds it takes to move a block or a group of blocks one space (1-50) (resource name &quot;<i>delay</i>&quot;).</dd> 
<dt><b>-[no]sound</b></dt> 
<dd>This option specifies if a sliding block should make a sound or not (resource name &quot;<i>sound</i>&quot;).</dd> 
<dt><b>-bumpSound <i>filename</i></b></dt> 
<dd>This option specifies the file for the bump sound for the sliding of the tiles (resource name &quot;<i>bumpSound</i>&quot;).</dd> 
<dt><b>-dripSound <i>filename</i></b></dt> 
<dd>This option specifies the file for the drip sound for the dropping or raising of the tiles (resource name &quot;<i>dripSound</i>&quot;).</dd> 
<dt><b>-{font|fn} ontname<i></i></b></dt> 
<dd>This option specifies the font that will be used (resource name &quot;<i>font</i>&quot;).</dd> 
<dt><b>-size{X|Y|Z} &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to change the number of cubes in a row, column, or stack (resource name &quot;<i>sizeX</i>&quot;, &quot;<i>sizeY</i>&quot;, &quot;<i>sizeZ</i>&quot;).</dd> 
<dt><b>-base <i>int</i></b></dt> 
<dd>This option specifies the base used in cubes (default is base 10) (resource name &quot;<i>base</i>&quot;).</dd> 
<dt><b>-userName <i>string</i></b></dt> 
<dd>This option specifies the user name for any records made or else it will get your login name (resource name &quot;<i>userName</i>&quot;).</dd> 
<dt><b>-scoreFile <i>filename</i></b></dt> 
<dd>Specify an alternative score file (resource name &quot;<i>scoreFile</i>&quot;).</dd> 
<dt><b>-scores</b></dt> 
<dd>This option lists all the recorded scores and then exits.</dd> 
<dt><b>-version</b></dt> 
<dd>This option tells you what version of xcubes you have.</dd>
</dl> <h2>RECORDS</h2>
<p>You must randomize or clear the puzzle before a record is set, otherwise an assumption of cheating is made if it is solved after a get or an auto-solve.</p> <h2>SAVE FORMAT</h2>
<p>Here is the format for the xcubes configuration, starting position, and the movement of its pieces.</p>

<p>sizeX: 1-8 &lt;number of columns of blocks&gt;
<br/>
sizeY: 1-8 &lt;number of rows of blocks&gt;
<br/>
sizeZ: 1-8 &lt;number of blocks in a stack&gt;
<br/>
moves: 0-MAXINT &lt;total number of moves&gt;</p><p>startingPosition: &lt;array of block positions where 0 is the empty space&gt;</p> <p>This is then followed by the moves, starting from 1.</p>
<p>move #: &lt;direction&gt;</p><p>Direction is represented as 0 up, 1 right, 2 down, 3 left, 4 in, and 5 out.</p><h2>REFERENCES</h2>
<p>L. E. Horden, Sliding Piece Puzzles (Recreations in Mathematics Series), Oxford University Press 1986, pp 1, 157-159.</p>
<p>Jerry Slocum &amp; Jack Botermans, Puzzles Old &amp; New (How to Make and Solve Them), University of Washington Press, Seattle, 1987, pp 126, 127.</p> <h2>SEE ALSO</h2>
<p>X(1), xtriangles(6), xhexagons(6), xmlink(6), xbarrel(6), xpanex(6), xmball(6), xpyraminx(6), xoct(6), xrubik(6), xskewb(6), xdino(6), xbevel(6), xabacus(6)</p> <h2>COPYRIGHTS</h2>
<p>® Copyright 1994-2024, David A. Bagley</p> <h2>BUG REPORTS AND PROGRAM UPDATES</h2>
<p>Send bugs (or their reports, or fixes) to the author:</p>
<p>David A. Bagley, &lt;<i>bagleyd AT verizon.net</i>&gt;</p>
<p>The latest version is currently at:</p>
<p><i>https://www.sillycycle.com/puzzles.html</i>
<br/>
<i>http://www.ibiblio.org/pub/Linux/games/strategy/</i></p>
