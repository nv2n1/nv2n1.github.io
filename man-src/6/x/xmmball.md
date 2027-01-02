---
title: "xmmball(6)"
name: "xmmball"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xmmball/"
description: "xmball – Masterball X widget"
---

<p>xmball – Masterball X widget</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/games/xmball [-geometry [{width}][x{height}][{+-}{xoff}[{+-}{yoff}]]] [-display [{host}]:[{vs}]] [-[no]mono] [-[no]{reverse|rv}] [-{foreground|fg} {color}] [-{background|bg} {color}] [-{border|bd} {color}] [-wedge{0|1|2|3|4|5|6|7|8|9|10|11} {color}] [-frame {color}] [-delay msecs] [-[no]sound] [-moveSound {filename}] [-{font|fn} {fontname}] [-view {int}] [-[no]perspective] [-wedges {int}] [-bands {int}] [-[no]orient] [-[no]practice] [-base {int}] [-userName {string}] [-scoreFile {filename}] [-scores] [-version]</code></pre><h2>DESCRIPTION</h2>
<p>The original puzzle has 8 wedges on a sphere (longitudinal cuts), with each wedge divided into 4 bands (latitudinal cuts). There are essentially 3 varieties: Geomaster 8 colors (beachball, default colors in this puzzle), Duomaster 2 colors (black and white beachball), and a variety of picture Masterballs. For some reason, they say the Geomaster is easier than the Duomaster. The picture Masterballs are the hardest since all the pieces have a set solved position. On the Duo and Geo Masterballs pieces could be swapped or in a different order and still be in a solved position. Zurick University's Mathematics faculty has calculated that Masterball's 32 segments can be arranged in 355,682,548,566,633,480,192,000,000 different possible combinations. Masterball was invented by Dr. Geza Gyovai Hungarian Engineer, manufactured by Whole Systems Design, Inc..</p>
<p>Related puzzles are the Saturn Puzzle, a oriented Masterball with one band; and the harder Hockey Puck Puzzle, like the Saturn Puzzle but with 12 wedges instead of 8.</p> <h2>FEATURES</h2>
<p>Press &quot;<b>mouse-left</b>&quot; button to move a piece. Release &quot;<b>mouse-left</b>&quot; button on another piece and the pieces will turn towards where the mouse button is released. Usually, a click and release on the same wedge is ambiguous and the puzzle will not turn. If there is some ambiguity between a turn or a flip, a flip is assumed, except if shift key is used.</p>
<p>Click &quot;<b>mouse-center</b>&quot;, or press &quot;<b>P</b>&quot; or &quot;<b>p</b>&quot; keys to toggle the practice mode (in practice mode the record should say &quot;practice&quot;). This is good for learning moves and experimenting.</p>
<p>Click &quot;<b>mouse-right</b>&quot;, or press &quot;<b>Z</b>&quot; or &quot;<b>z</b>&quot; keys, to randomize the puzzle (this must be done first to set a new record).</p>
<p>Press &quot;<b>G</b>&quot; or &quot;<b>g</b>&quot; keys to read (get) a saved puzzle.</p>
<p>Press &quot;<b>W</b>&quot; or &quot;<b>w</b>&quot; keys to save (write) a puzzle.</p>
<p>Press &quot;<b>U</b>&quot; or &quot;<b>u</b>&quot; keys to undo a move.</p>
<p>Press &quot;<b>R</b>&quot; or &quot;<b>r</b>&quot; keys to redo a move.</p>
<p>Press &quot;<b>C</b>&quot; or &quot;<b>c</b>&quot; keys to clear the puzzle.</p>
<p>Press &quot;<b>S</b>&quot; or &quot;<b>s</b>&quot; keys to start auto-solver. Only works for wedges &lt;= 8 or 1 band.</p>
<p>Press &quot;<b>O</b>&quot; or &quot;<b>o</b>&quot; keys to toggle the orient mode. One has to orient the wedges in orient mode, besides getting all the wedges to be the same color. To do this one has to get the numbers to be on the same side of the ball in clockwise order.</p>
<p>Press &quot;<b>I</b>&quot; or &quot;<b>i</b>&quot; keys to increase the number of bands.</p>
<p>Press &quot;<b>D</b>&quot; or &quot;<b>d</b>&quot; keys to decrease the number of bands.</p>
<p>Press &quot;<b>2</b>&quot;, &quot;<b>4</b>&quot;, &quot;<b>6</b>&quot;, &quot;<b>8</b>&quot;, &quot;<b>0</b>&quot;, or &quot;<b>=</b>&quot; keys (not the keypad 2, 4, 6, 8, 0) to change to 2, 4, 6, 8, 10, or 12 wedges, respectively. Note: if there were odd number of wedges, there would be no 180 degree turn and therefore the puzzle would be inoperable.</p>
<p>Press &quot;<b>V</b>&quot; or &quot;<b>v</b>&quot; keys to change the view of the puzzle.</p>
<p>Press &quot;<b>T</b>&quot; or &quot;<b>t</b>&quot; keys to toggle the perspective look.</p>
<p>Press &quot;<b>&gt;</b>&quot; or &quot;<b>.</b>&quot; keys to speed up the movement of pieces.</p>
<p>Press &quot;<b>&lt;</b>&quot; or &quot;<b>,</b>&quot; keys to slow down the movement of pieces.</p>
<p>Press &quot;<b>@</b>&quot; key to toggle the sound.</p>
<p>Press &quot;<b>Esc</b>&quot; key to hide program.</p>
<p>Press &quot;<b>Q</b>&quot;, &quot;<b>q</b>&quot;, or &quot;<b>CTRL-C</b>&quot; keys to kill program.</p>
<p>Use the key pad or arrow keys to move without the mouse. <br/> Key pad is defined for Masterball as: <br/> N / * Upper Upper Left, Counterclockwise, Upper Upper Right</p>
<p>7 8 9 Upper Left, Up, Upper Right <br/> ^ <br/> 4&lt;5&gt;6 Left, Clockwise, Right <br/> v <br/> 1 2 3 Lower Left, Down, Lower Right</p>
<p> <br/> 0 . Lower Lower Left, Lower Lower Right</p>
<p>Use the control key and the left mouse button, keypad, or arrow keys to move the whole Masterball. This is not recorded as a turn.</p>
<p>The title is in the following format (non-motif version):</p>
<p>xmball.{2|4|6|8|10|12&lt;wedges&gt;}: &lt;number of bands&gt; @ (&lt;Number of moves&gt;/{&lt;Record number of moves&gt; &lt;user name&gt;|&quot;NEVER noaccess&quot;|&quot;practice&quot;}) - &lt;Comment&gt;</p><p>If there is no record of the current puzzle, it displays &quot;NEVER noaccess&quot;.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-geometry {+|-}<i>X</i>{+|-}<i>Y</i></b></dt> 
<dd>This option sets the initial position of the masterball window (resource name &quot;<i>geometry</i>&quot;).</dd> 
<dt><b>-display <i>host</i>:<i>dpy</i></b></dt> 
<dd>This option specifies the X server to contact.</dd> 
<dt><b>-[no]mono</b></dt> 
<dd>This option allows you to display the masterball window on a color screen as if it were monochrome (resource name &quot;<i>mono</i>&quot;).</dd> 
<dt><b>-[no]{reverse|rv}</b></dt> 
<dd>This option allows you to see the masterball window in reverse video (resource name &quot;<i>reverseVideo</i>&quot;).</dd> 
<dt><b>-{foreground|fg} <i>color</i></b></dt> 
<dd>This option specifies the foreground of the masterball window (resource name &quot;<i>foreground</i>&quot;).</dd> 
<dt><b>-{background|bg} <i>color</i></b></dt> 
<dd>This option specifies the background of the masterball window (resource name &quot;<i>background</i>&quot;).</dd> 
<dt><b>-{border|bd} <i>color</i></b></dt> 
<dd>This option specifies the border color of the wedges in the masterball window (resource name &quot;<i>borderColor</i>&quot;).</dd> 
<dt><b>-wedge{0|1|2|3|4|5|6|7|8|9|10|11} &lt;<i>color</i>&gt;</b></dt> 
<dd>This option allows you to change the color of a wedge (resource name &quot;<i>wedgeColorN</i>&quot;). In mono-mode, color is represented as the first letter of the color name. The wedges are ordered clockwise. If you have two colors that begin with the same letter you should have one in uppercase and one in lowercase to distinguish them in mono-mode. You can change the colors of the wedges to make a stupid Masterball (i.e. all White or in mono-mode all &quot;W&quot;). Unfortunately, it will not normally say its solved when its randomized. Similarly, with the Duomasterball (black and white), it may be solved color-wise but not by its internal representation. This would be cheating.</dd> 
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
<dt><b>-wedges &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to change the number of wedges (resource name &quot;<i>wedges</i>&quot;).</dd> 
<dt><b>-bands &lt;<i>int</i>&gt;</b></dt> 
<dd>This option allows you to change the number of bands (resource name &quot;<i>bands</i>&quot;).</dd> 
<dt><b>-[no]orient</b></dt> 
<dd>This option allows you to access the oriented mode (resource name &quot;<i>orient</i>&quot;).</dd> 
<dt><b>-[no]practice</b></dt> 
<dd>This option allows you to access the practice mode (resource name &quot;<i>practice</i>&quot;).</dd> 
<dt><b>-base <i>int</i></b></dt> 
<dd>This option specifies the base used (default is base 16) (resource name &quot;<i>base</i>&quot;). When there are 12 wedges there is not much room, so base 10 was not used as the default.</dd> 
<dt><b>-userName <i>string</i></b></dt> 
<dd>This option specifies the user name for any records made or else it will get your login name (resource name &quot;<i>userName</i>&quot;).</dd> 
<dt><b>-scoreFile <i>filename</i></b></dt> 
<dd>Specify an alternative score file (resource name &quot;<i>scoreFile</i>&quot;).</dd> 
<dt><b>-scores</b></dt> 
<dd>This option lists all the recorded scores and then exits.</dd> 
<dt><b>-version</b></dt> 
<dd>This option tells you what version of xmball you have.</dd>
</dl> <h2>RECORDS</h2>
<p>You must randomize the puzzle before a record is set, otherwise an assumption of cheating is made if it is solved after a get.</p> <h2>SAVE FORMAT</h2>
<p>Here is the format for the xmball configuration, starting position, and the movement of its pieces.</p>
<p>Masterball numbered clockwise, with default colors, not randomized: <br/> 0 Y Yellow <br/> 10 2 O G Orange, Green</p>
<p>9 3 R D Red, Dark Green</p>
<p> <br/> 8 4 M B Magenta, Blue <br/> 6 C Cyan</p>
<p>Extra colors: Pink, Saddle Brown, Light Steel Blue, Indian Red</p>

<p>wedges: 2-12 &lt;number of wedges around ball (even only)&gt;
<br/>
bands: 1-MAXINT &lt;number of slices around ball&gt;
<br/>
orient: 0-1 &lt;0 false, 1 true; if true then numbers on puzzle to be oriented and ordered&gt;
<br/>
practice: 0-1 &lt;0 false, 1 true&gt;
<br/>
moves: 0-MAXINT &lt;total number of moves&gt;</p><p>startingPosition: &lt;2 dimensional array of segment position, if orient mode then orientation number follows each wedge number&gt;</p> <p>This is then followed by the moves, starting from 1.</p>
<p>move #: &lt;direction&gt; &lt;control&gt; &lt;sector&gt;</p><p>Each turn is with respect to a segment defined by wedge and band.
<br/>
Direction is represented as 0 up, 1 upper upper right, 2 upper right, 3 right, 4 lower right, 5 lower lower right, 6 down, 7 lower lower left, 8 lower left, 9 left, 10 upper left, 11 upper upper left, 13 clockwise, and 23 counterclockwise.
<br/>
Control is represented as 0 or 1, 1 if the whole ball is moved at once, 0 if not. The xmball record keeper does not count a control move as a move, but here we do.</p><h2>REFERENCES</h2>
<p>http://wsd.com/masterball</p> <h2>SEE ALSO</h2>
<p>X(1), xcubes(6), xtriangles(6), xhexagons(6), xmlink(6), xbarrel(6), xpanex(6), xpyraminx(6), xoct(6), xrubik(6), xskewb(6), xdino(6), xbevel(6), xabacus(6)</p> <h2>COPYRIGHTS</h2>
<p>® Copyright 1994-2024, David A. Bagley</p> <h2>BUG REPORTS AND PROGRAM UPDATES</h2>
<p>Send bugs (or their reports, or fixes) to the author:</p>
<p>David A. Bagley, &lt;<i>bagleyd AT verizon.net</i>&gt;</p>
<p>The latest version is currently at:</p>
<p><i>https://www.sillycycle.com/puzzles.html</i>
<br/>
<i>http://www.ibiblio.org/pub/Linux/games/strategy/</i></p>
