---
title: "snscore(6)"
name: "snscore"
section: "6"
letter: "s"
url: "/docs/linux/man/6-snscore/"
description: "snake, snscore – display chase game"
---

<p><code>snake</code>, <code>snscore</code> – display chase game</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>snake</code></td> <td>[<code>-w</code> <var>width</var>] [<code>-l</code> <var>length</var>] [<code>-t</code>] <br/> </td> </tr>
</table><table> <tr> <td><code>snscore</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>snake</code> is a display-based game which must be played on a CRT terminal. The object of the game is to make as much money as possible without getting eaten by the snake. The <code>-l</code> and <code>-w</code> options allow you to specify the length and width of the field. By default the entire screen is used. The <code>-t</code> option makes the game assume you are on a slow terminal.</p>
<p>You are represented on the screen by an I. The snake is 6 squares long and is represented by s's with an S at its head. The money is $, and an exit is #. Your score is posted in the upper left hand corner.</p>
<p>You can move around using the same conventions as <a href="/docs/linux/man/1-vi/">vi</a>(1), the <code>h</code>, <code>j</code>, <code>k</code>, and <code>l</code> keys work, as do the arrow keys. Other possibilities include:</p>
<dl> 
<dt><code>sefc</code></dt> 
<dd>These keys are like hjkl but form a directed pad around the d key.</dd> 
<dt><code>HJKL</code></dt> 
<dd>These keys move you all the way in the indicated direction to the same row or column as the money. This does <i>not</i> let you jump away from the snake, but rather saves you from having to type a key repeatedly. The snake still gets all his turns.</dd> 
<dt><code>SEFC</code></dt> 
<dd>Likewise for the upper case versions on the left.</dd> 
<dt><code>ATPB</code></dt> 
<dd>These keys move you to the four edges of the screen. Their position on the keyboard is the mnemonic, e.g. P is at the far right of the keyboard.</dd> 
<dt><code>x</code></dt> 
<dd>This lets you quit the game at any time.</dd> 
<dt><code>p</code></dt> 
<dd>Points in a direction you might want to go.</dd> 
<dt><code>w</code></dt> 
<dd>Space warp to get out of tight squeezes, at a price.</dd>
</dl>
<p>To earn money, move to the same square the money is on. A new $ will appear when you earn the current one. As you get richer, the snake gets hungrier. To leave the game, move to the exit (#).</p>
<p>A record is kept of the personal best score of each player. Scores are only counted if you leave at the exit, getting eaten by the snake is worth nothing.</p>
<p>As in pinball, matching the last digit of your score to the number which appears after the game is worth a bonus.</p>
<p>To see who wastes time playing snake, run <code>snscore</code>.</p> <h2>FILES</h2>
<dl> 
<dt>/var/games/bsdgames/snakerawscores</dt> 
<dd>database of personal bests</dd> 
<dt>/var/games/bsdgames/snake.log</dt> 
<dd>log of games played</dd>
</dl> <h2>BUGS</h2>
<p>When playing on a small screen, it's hard to tell when you hit the edge of the screen.</p>
<p>The scoring function takes into account the size of the screen. A perfect function to do this equitably has not been devised.</p>
