---
title: "boggle(6)"
name: "boggle"
section: "6"
letter: "b"
url: "/docs/linux/man/6-boggle/"
description: "boggle – word search game"
---

<p><code>boggle</code> – word search game</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>boggle</code></td> <td>[<code>-bd</code>] [<code>-s</code> <var>seed</var>] [<code>-t</code> <var>time</var>] [<code>-w</code> <var>length</var>] [+ [+]] [boardspec]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The object of <code>boggle</code> is to find as many words as possible on the Boggle board within the three minute time limit. A Boggle board is a four by four arrangement of Boggle cubes, each side of each cube displaying a letter of the alphabet or `qu'. Words are formed by finding a sequence of cubes (letters) that are in the game's dictionary. The (N+1)th cube in the word must be horizontally, vertically, or diagonally adjacent to the Nth cube. Cubes cannot be reused. Words consist solely of lower case letters and must be at least 3 letters long.</p>
<p>Command line flags can be given to change the rules of the game.</p>
<dl> 
<dt><code>-b</code></dt> 
<dd>Run <code>boggle</code> in batch mode. A <var>boardspec</var> must also be given. The dictionary is read from stdin and a list of words appearing in <var>boardspec</var> is printed to stdout.</dd> 
<dt><code>-d</code></dt> 
<dd>Enable debugging output.</dd> 
<dt><code>-s</code> <var>seed</var></dt> 
<dd>Specify a seed <var>seed</var> other than the time of day.</dd> 
<dt><code>-t</code> <var>time</var></dt> 
<dd>Set the time limit for each game from the default 3 minutes to <var>time</var> seconds.</dd> 
<dt><code>-w</code> <var>length</var></dt> 
<dd>Change the minimum word length from 3 letters to <var>length</var>.</dd> 
<dt><var>+</var></dt> 
<dd>This flag allows a cube to be used multiple times, but not in succession.</dd> 
<dt><var>++</var></dt> 
<dd>This flag allows the same cubes to be considered adjacent to itself.</dd> 
<dt><var>boardspec</var></dt> 
<dd>A starting board position can be specified on the command line by listing the board left to right and top to bottom.</dd>
</dl>
<p>Help is available during play by typing ‘<code>?</code>’. More detailed information on the game is given there.</p> <h2>BUGS</h2>
<p>If there are a great many words in the cube the final display of the words may scroll off of the screen. (On a 25 line screen about 130 words can be displayed.)</p>
<p>No word can contain a ‘q’ that is not immediately followed by a ‘u’.</p>
<p>When using the <var>+</var> or <var>++</var> options the display of words found in the board doesn't indicate reused cubes.</p> <h2>AUTHOR</h2>
<p>Boggle is a trademark of Parker Brothers.</p>
<p>Barry Brachman <br/> Dept. of Computer Science <br/> University of British Columbia</p>
