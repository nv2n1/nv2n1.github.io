---
title: "tetris-bsd(6)"
name: "tetris-bsd"
section: "6"
letter: "t"
url: "/docs/linux/man/6-tetris-bsd/"
description: "tetris – the game of tetris"
---

<p><code>tetris</code> – the game of tetris</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tetris</code></td> <td>[<code>-ps</code>] [<code>-k</code> <var>keys</var>] [<code>-l</code> <var>level</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>tetris</code> command runs display-based game which must be played on a CRT terminal. The object is to fit the shapes together forming complete rows, which then vanish. When the shapes fill up to the top, the game ends. You can optionally select a level of play, or custom-select control keys.</p>
<p>The default level of play is 2.</p>
<p>The default control keys are as follows:</p>
 <dl> 
<dt>j</dt> 
<dd>move left</dd> 
<dt>k</dt> 
<dd>rotate 1/4 turn counterclockwise</dd> 
<dt>l</dt> 
<dd>move right</dd> 
<dt>⟨space⟩</dt> 
<dd>drop</dd> 
<dt>p</dt> 
<dd>pause</dd> 
<dt>q</dt> 
<dd>quit</dd>
</dl> <p>The options are as follows:</p>
<dl> 
<dt><code>-k</code></dt> 
<dd>The default control keys can be changed using the <code>-k</code> option. The <var>keys</var> argument must have the six keys in order, and, remember to quote any space or tab characters from the shell. For example:  <p><code>tetris -l 2 -k 'jkl pq'</code></p> <p>will play the default games, i.e. level 2 and with the default control keys. The current key settings are displayed at the bottom of the screen during play.</p> </dd> 
<dt><code>-l</code></dt> 
<dd>Select a level of play.</dd> 
<dt><code>-s</code></dt> 
<dd>Display the top scores.</dd> 
<dt><code>-p</code></dt> 
<dd>Switch on previewing of the shape that will appear next.</dd>
</dl> <h2>PLAY</h2>
<p>At the start of the game, a shape will appear at the top of the screen, falling one square at a time. The speed at which it falls is determined directly by the level: if you select level 2, the blocks will fall twice per second; at level 9, they fall 9 times per second. (As the game goes on, things speed up, no matter what your initial selection.) When this shape “touches down” on the bottom of the field, another will appear at the top.</p>
<p>You can move shapes to the left or right, rotate them counterclockwise, or drop them to the bottom by pressing the appropriate keys. As you fit them together, completed horizontal rows vanish, and any blocks above fall down to fill in. When the blocks stack up to the top of the screen, the game is over.</p> <h2>SCORING</h2>
<p>You get one point for every block you fit into the stack, and one point for every space a block falls when you hit the drop key. (Dropping the blocks is therefore a good way to increase your score.) Your total score is the product of the level of play and your accumulated points -- 200 points on level 3 gives you a score of 600. Each player gets at most one entry on any level, for a total of nine scores in the high scores file. Players who no longer have accounts are limited to one score. Also, scores over 5 years old are expired. The exception to these conditions is that the highest score on a given level is <i>always</i> kept, so that following generations can pay homage to those who have wasted serious amounts of time.</p>
<p>The score list is produced at the end of the game. The printout includes each player's overall ranking, name, score, and how many points were scored on what level. Scores which are the highest on a given level are marked with asterisks “*”.</p> <h2>FILES</h2>
<dl> 
<dt>/var/games/bsdgames/tetris-bsd.scores</dt> 
<dd>high score file</dd>
</dl> <h2>BUGS</h2>
<p>The higher levels are unplayable without a fast terminal connection.</p> <h2>AUTHORS</h2>
<p>Adapted from a 1989 International Obfuscated C Code Contest winner by Chris Torek and Darren F. Provine.</p>
<p>Manual adapted from the original entry written by Nancy L. Tinkham and Darren F. Provine.</p>
<p>Code for previewing next shape added by Hubert Feyrer in 1999.</p>
