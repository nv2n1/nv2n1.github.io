---
title: "xmpanex(6)"
name: "xmpanex"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xmpanex/"
description: "xpanex – Panex X widget"
---

<p>xpanex – Panex X widget</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/games/xpanex [-geometry [{width}][x{height}][{+-}{xoff}[{+-}{yoff}]]] [-display [{host}]:[{vs}]] [-[no]mono] [-[no]{reverse|rv}] [-{foreground|fg} {color}] [-{background|bg} {color}] [-pyramid{0|1} {color}] [-tile {color}] [-frame {color}] [-[no]stippleFrame] [-delay msecs] [-[no]sound] [-moveSound {filename}] [-{font|fn} {fontname}] [-tiles {int}] [-{mode {int}|hanoi|algorithme|panex}] [-userName {string}] [-scoreFile {filename}] [-scores] [-version]</code></pre><h2>DESCRIPTION</h2>
<p>Panex - A grooved sliding tile puzzle created by Toshio Akanuma and manufactured by the Tricks Co., Ltd of Tokyo, Japan (a Magic Company) in the 1980's. Mathematicians at Bell Laboratories calculated the number of moves to be 27,564 to 31,537. It came in two varieties: one with a magenta and a orange pyramid of order 10 on silver tiles; in the gold version pieces of each color look alike (i.e. no pyramid is drawn on them), this is a little harder. The goal in this puzzle is to simply exchange the 2 piles. Pieces with smaller trapazoids cannot go down as far as pieces with bigger trapazoids.</p>
<p>The original Tower of Hanoi puzzle is the invention of Edouard Lucas and was sold as a toy in France in 1883. The legend of 64 disks in the great temple of Benares of the god Brahma is also his invention. The goal in this puzzle is to move the pile from the left side to the right most column. Unlike panex, a large trapazoid cannot go on top of a smaller one, but pieces always fall to the bottom.</p>
<p>The original Algorithme 6 is 2 stacks of 3 wooden spheres on 2 of 3 posts. The spheres come in 3 different sizes. The goal goal is to swap the spheres using the posts without putting a bigger sphere on a smaller one and without exceeding the size of the post. It was created and produced by Patrick Farvacque around 1997. The puzzle presented here has a simpler solution because the tiles are all the same height (i.e. a 39 move solution as opposed to 66).</p> <h2>FEATURES</h2>
<p>Press &quot;<b>mouse-left</b>&quot; button to move a tile in the top tile of a column. Release &quot;<b>mouse-left</b>&quot; button on another column to move the tile to that column. It will not move if blocked.</p>
<p>Click &quot;<b>mouse-right</b>&quot; button, or press &quot;<b>C</b>&quot; or &quot;<b>c</b>&quot; keys, to clear the puzzle.</p>
<p>Press &quot;<b>G</b>&quot; or &quot;<b>g</b>&quot; keys to read (get) a saved puzzle.</p>
<p>Press &quot;<b>W</b>&quot; or &quot;<b>w</b>&quot; keys to save (write) a puzzle.</p>
<p>Press &quot;<b>U</b>&quot; or &quot;<b>u</b>&quot; keys to undo a move.</p>
<p>Press &quot;<b>R</b>&quot; or &quot;<b>r</b>&quot; keys to redo a move.</p>
<p>Press &quot;<b>S</b>&quot; or &quot;<b>s</b>&quot; keys to auto-solve. Unfortunately, its only implemented from the starting position.</p>
<p>Press &quot;<b>M</b>&quot; or &quot;<b>m</b>&quot; keys to switch between Hanoi (one pyramid column), Algorithme, and Panex, (each has two pyramid columns) modes (they each have different rules). <br/> In Hanoi, one cannot place larger trapezoid on a smaller trapezoid. Here the goal is to move the pile from the left peg to the rightmost peg. <br/> Algorithme is similar, here we must exchange tiles and we are limited by the size of the stack. A move from stack 1 to stack 3 and vice-versa when stack 2 is full. <br/> In Panex, a tile cannot go lower that its initial starting point. Here again, the goal is to exchange the 2 piles.</p>
<p>Press &quot;<b>I</b>&quot; or &quot;<b>i</b>&quot; keys to increase the number of tiles.</p>
<p>Press &quot;<b>D</b>&quot; or &quot;<b>d</b>&quot; keys to decrease the number of tiles.</p>
<p>Press &quot;<b>&gt;</b>&quot; or &quot;<b>.</b>&quot; keys to speed up the movement of tiles.</p>
<p>Press &quot;<b>&lt;</b>&quot; or &quot;<b>,</b>&quot; keys to slow down the movement of tiles.</p>
<p>Press &quot;<b>@</b>&quot; key to toggle the sound.</p>
<p>Press &quot;<b>Esc</b>&quot; key to hide program.</p>
<p>Press &quot;<b>Q</b>&quot;, &quot;<b>q</b>&quot;, or &quot;<b>CTRL-C</b>&quot; keys to kill program.</p>
<p>Unlike other puzzles in the collection there is no way to move pieces without drag and drop.</p>
<p>The title is in the following format (non-motif version):</p>
<p>x{hanoi | algorithme | panex}: &lt;Number of rows&gt; @ (&lt;Number of moves&gt;/{&lt;Record number of moves&gt; &lt;user name&gt;|&quot;NEVER noaccess&quot;}) - &lt;Comment&gt;</p><p>If there is no record of the current puzzle, it displays &quot;NEVER noaccess&quot;.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-geometry {+|-}<i>X</i>{+|-}<i>Y</i></b></dt> 
<dd>This option sets the initial position of the panex window (resource name &quot;<i>geometry</i>&quot;).</dd> 
<dt><b>-display <i>host</i>:<i>dpy</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-[no]mono</b></dt> 
<dd>This option allows you to display the panex window on a color screen as if it were monochrome (resource name &quot;<i>mono</i>&quot;).</dd> 
<dt><b>-[no]{reverse|rv}</b></dt> 
<dd>This option allows you to see the panex window in reverse video (resource name &quot;<i>reverseVideo</i>&quot;).</dd> 
<dt><b>-{foreground|fg} <i>color</i></b></dt> 
<dd>This option specifies the foreground of the panex window (resource name &quot;<i>foreground</i>&quot;).</dd> 
<dt><b>-{background|bg} <i>color</i></b></dt> 
<dd>This option specifies the background of the panex window (resource name &quot;<i>background</i>&quot;).</dd> 
<dt><b>-pyramid0 <i>color</i></b></dt> 
<dd>This option specifies the color of the first pyramid (resource name &quot;<i>pyramidColor0</i>&quot;).</dd> 
<dt><b>-pyramid1 <i>color</i></b></dt> 
<dd>This option specifies the color of the second pyramid, if it exists (resource name &quot;<i>pyramidColor1</i>&quot;).</dd> 
<dt><b>-tile <i>color</i></b></dt> 
<dd>This option specifies the tile color of the tiles in the panex window (resource name &quot;<i>tileColor</i>&quot;).</dd> 
<dt><b>-frame <i>color</i></b></dt> 
<dd>This option specifies the color of the frame (resource name &quot;<i>frameColor</i>&quot;).</dd> 
<dt><b>-[no]stippleFrame</b></dt> 
<dd>This option allows you to toggle the frame stippling (resource name &quot;<i>stippleFrame</i>&quot;).</dd> 
<dt><b>-delay <i>msecs</i></b></dt> 
<dd>This option specifies the number of milliseconds it takes to move a tile or a group of tiles one space (1-50) (resource name &quot;<i>delay</i>&quot;).</dd> 
<dt><b>-[no]sound</b></dt> 
<dd>This option specifies if a sliding tile should make a sound or not (resource name &quot;<i>sound</i>&quot;).</dd> 
<dt><b>-moveSound <i>filename</i></b></dt> 
<dd>This option specifies the file for the move sound for the sliding of the tiles (resource name &quot;<i>moveSound</i>&quot;).</dd> 
<dt><b>-{font|fn} ontname<i></i></b></dt> 
<dd>This option specifies the font that will be used (resource name &quot;<i>font</i>&quot;).</dd> 
<dt><b>-tiles <i>int</i></b></dt> 
<dd>This option specifies the number of tiles in a column (resource name &quot;<i>tiles</i>&quot;).</dd> 
<dt><b>-mode <i>int</i></b></dt> 
<dd>This option specifies the hanoi (0), algorithme (1), or panex (2) mode (resource name &quot;<i>mode</i>&quot;).</dd> 
<dt><b>-hanoi</b></dt> 
<dd>This option specifies the hanoi mode (resource name &quot;<i>mode</i>&quot;).</dd> 
<dt><b>-algorithme</b></dt> 
<dd>This option specifies the algorithme mode (resource name &quot;<i>mode</i>&quot;).</dd> 
<dt><b>-panex</b></dt> 
<dd>This option specifies the panex mode (resource name &quot;<i>mode</i>&quot;).</dd> 
<dt><b>-userName <i>string</i></b></dt> 
<dd>This option specifies the user name for any records made or else it will get your login name (resource name &quot;<i>userName</i>&quot;).</dd> 
<dt><b>-scoreFile <i>filename</i></b></dt> 
<dd>Specify an alternative score file (resource name &quot;<i>scoreFile</i>&quot;).</dd> 
<dt><b>-scores</b></dt> 
<dd>This option lists all the recorded scores and then exits.</dd> 
<dt><b>-version</b></dt> 
<dd>This option tells you what version of xpanex you have.</dd>
</dl> <h2>RECORDS</h2>
<p>You must clear the puzzle before a record is set, otherwise an assumption of cheating is made if it is solved after a get or an auto-solve.</p> <h2>SAVE FORMAT</h2>
<p>Here is the format for the xpanex configuration, starting position, and the movement of its pieces.</p>

<p>mode: 0-2 &lt;0 hanoi, 1 algorithme, 2 panex&gt;
<br/>
tiles: 1-10 &lt;number of tiles in a column&gt;
<br/>
moves: 0-MAXINT &lt;total number of moves&gt;</p><p>startingPosition: &lt;array pairs of column and position of each tile&gt;</p> <p>This is then followed by the moves, starting from 1.</p>
<p>move #: &lt;from_column&gt; &lt;to_column&gt;</p><p>from_column is the top tile of the column
<br/>
to_column is where that tile is moved to.</p><h2>REFERENCES</h2>
<p>Mark Manasse &amp; Danny Sleator of AT&amp;T Bell Laboratories and Victor K. Wei of Bell Communications Research, Some Results on the Panex Puzzle, Murray Hill, NJ, 1985 20 pp. (unpublished).</p>
<p>Vladimir Dubrovsky, Nesting Puzzles Part 1: Moving oriental towers, Quantum/Toy Store, January/February 1996 pp 55-57, 50-51.</p>
<p>L. E. Horden, Sliding Piece Puzzles (Recreations in Mathematics Series), Oxford University Press 1986, pp 144, 145.</p>
<p>Jerry Slocum &amp; Jack Botermans, Puzzles Old &amp; New (How to Make and Solve Them), University of Washington Press, Seattle, 1987, p 135.</p>
<p>Dick Hess, Analysis of the Algorithme 6 Puzzle and its Generalisations, Cubism For Fun, July 2008 76 pp 8-13.</p>
 <h2>SEE ALSO</h2>
<p>X(1), xcubes(6), xtriangles(6), xhexagons(6), xmlink(6), xbarrel(6), xmball(6), xpyraminx(6), xoct(6), xrubik(6), xskewb(6), xdino(6), xbevel(6), xabacus(6)</p> <h2>COPYRIGHTS</h2>
<p>® Copyright 1996-2024, David A. Bagley</p>
<p>Main algorithm taken from AT&amp;T paper above.</p>
<p>Thanks to Nick Baxter &lt;nickb AT baxterweb.com&gt; for debugging level n &gt; 4 and vTrick.</p>
<p>Though most code by Rene Jansen &lt;rene.j.jansen@bigfoot.com&gt; is now removed, much inspiration was gained by his efforts implementing an algorithm from Quantum January/February 1996 by Vladimir Dubrovsky.</p> <h2>BUG REPORTS AND PROGRAM UPDATES</h2>
<p>Send bugs (or their reports, or fixes) to the author:</p>
<p>David A. Bagley, &lt;<i>bagleyd AT verizon.net</i>&gt;</p>
<p>The latest version is currently at:</p>
<p><i>https://www.sillycycle.com/puzzles.html</i>
<br/>
<i>http://www.ibiblio.org/pub/Linux/games/strategy/</i></p>
