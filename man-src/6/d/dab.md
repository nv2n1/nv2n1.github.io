---
title: "dab(6)"
name: "dab"
section: "6"
letter: "d"
url: "/docs/linux/man/6-dab/"
description: "dab – Dots and Boxes game"
---

<p><code>dab</code> – Dots and Boxes game</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dab</code></td> <td>[<code>-aw</code>] [<code>-n</code> <var>ngames</var>] [<code>-p</code> ⟨<var>c|h</var>⟩⟨<var>c|h</var>⟩] [<var>xdim</var> [<var>ydim</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dab</code> is a game where each player tries to complete the most boxes. A turn consists of putting one border of a box; the player setting the fourth and final border of a box gets the point for the box and has another turn.</p>
<p>The keys used are the vi keys: <code>k</code> for up, <code>j</code> for down, <code>h</code> for left, and <code>l</code> for right. To switch between even and odd rows, use one of the following keys: <code>u</code> (diagonal right up), <code>y</code> (diagonal left up), <code>b</code> (diagonal left down), <code>n</code> (diagonal right down); ⟨<code>space</code>⟩ sets a new border, <code>CTRL-L</code> and <code>CTRL-R</code> redraw the screen, and <code>q</code> quits the game.</p>
<p>Support options are:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Don't use the alternate character set.</dd> 
<dt><code>-n</code> <var>ngames</var></dt> 
<dd><var>ngames</var> games will be played. (Especially useful in <code>-p</code> <var>cc</var> mode.)</dd> 
<dt><code>-p</code> ⟨<var>c|h</var>⟩⟨<var>c|h</var>⟩</dt> 
<dd>Select which of the two players is a human or a computer. The first argument is the first player; <code>c</code> stands for computer and <code>h</code> for human.</dd> 
<dt><code>-w</code></dt> 
<dd>Wait for a character press between games.</dd>
</dl>
<p><var>xdim</var> and <var>ydim</var> define the size of the board in the x and y dimensions.</p> <h2>AUTHORS</h2>
<p>Christos Zoulas ⟨christos@NetBSD.org⟩</p> <h2>SEE ALSO</h2>
<p><cite>Elwyn R. Berlekamp, The Dots and Boxes Game: Sophisticated Child's Play, <i>A K Peters</i>, 2000, http://www.akpeters.com/book.asp?bID=111.</cite></p>
