---
title: "teachgammon(6)"
name: "teachgammon"
section: "6"
letter: "t"
url: "/docs/linux/man/6-teachgammon/"
description: "backgammon – the game of backgammon teachgammon — learn to play backgammon"
---

<p><code>backgammon</code> – the game of backgammon <br/> <code>teachgammon</code> — learn to play backgammon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>backgammon</code></td> <td>[<code>-</code>] [<code>-nrwb</code>] [<code>-pr</code>] [<code>-pw</code>] [<code>-pb</code>] [<code>-t</code> <var>term</var>] [<code>-s</code> <var>file</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>teachgammon</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This program lets you play backgammon against the computer or against a &quot;friend&quot;. All commands are only one letter, so you don't need to type a carriage return, except at the end of a move. The program is mostly self-explanatory, so that a question mark (?) will usually get some help. If you answer `y' when the program asks if you want the rules, you will get text explaining the rules of the game, some hints on strategy, instructions on how to use the program, and a tutorial consisting of a practice game against the computer. A description of how to use the program can be obtained by answering `y' when it asks if you want instructions.</p>
<p>The possible arguments for backgammon (most are unnecessary but some are very convenient) consist of:</p>
<dl> 
<dt><code>-n</code></dt> 
<dd>don't ask for rules or instructions</dd> 
<dt><code>-r</code></dt> 
<dd>player is red (implies n)</dd> 
<dt><code>-w</code></dt> 
<dd>player is white (implies n)</dd> 
<dt><code>-b</code></dt> 
<dd>two players, red and white (implies n)</dd> 
<dt><code>-pr</code></dt> 
<dd>print the board before red's turn</dd> 
<dt><code>-pw</code></dt> 
<dd>print the board before white's turn</dd> 
<dt><code>-pb</code></dt> 
<dd>print the board before both player's turn</dd> 
<dt><code>-t</code> <var>term</var></dt> 
<dd>terminal is type <var>term</var>, uses /usr/share/misc/termcap</dd> 
<dt><code>-s</code> <var>file</var></dt> 
<dd>recover previously saved game from <var>file</var></dd>
</dl>
<p>Any unrecognized arguments are ignored. An argument of a lone `-' gets a description of possible arguments.</p>
<p>If <var>term</var> has capabilities for direct cursor movement (see <a href="/docs/linux/man/5-termcap/">termcap</a>(5)) <code>backgammon</code> ``fixes'' the board after each move, so the board does not need to be reprinted, unless the screen suffers some horrendous malady. Also, any `p' option will be ignored. (The `t' option is not necessary unless the terminal type does not match the entry in the /usr/share/misc/termcap data base.)</p> <h2>QUICK REFERENCE</h2>
<p>When the program prompts by typing only your color, type a space or carriage return to roll, or</p>
<dl> 
<dt><code>d</code></dt> 
<dd>to double</dd> 
<dt><code>p</code></dt> 
<dd>to print the board</dd> 
<dt><code>q</code></dt> 
<dd>to quit</dd> 
<dt><code>s</code></dt> 
<dd>to save the game for later</dd>
</dl>
<p>When the program prompts with 'Move:', type</p>
<dl> 
<dt><code>p</code></dt> 
<dd>to print the board</dd> 
<dt><code>q</code></dt> 
<dd>to quit</dd> 
<dt><code>s</code></dt> 
<dd>to save the game</dd>
</dl>
<p>or a <i>move</i>, which is a sequence of</p>
<dl> 
<dt><code>s-f</code></dt> 
<dd>move from <code>s</code> to <code>f</code></dd> 
<dt><code>s/r</code></dt> 
<dd>move one man on <code>s</code> the roll <code>r</code> separated by commas or spaces and ending with a newline. Available abbreviations are <dl> 
<dt><code>s-f1-f2</code></dt> 
<dd>means <code>s-f1,f1-f2</code></dd> 
<dt><code>s/r1r2</code></dt> 
<dd>means <code>s/r1,s/r2</code></dd> </dl> </dd>
</dl>
<p>Use <code>b</code> for bar and <code>h</code> for home, or 0 or 25 as appropriate.</p> <h2>AUTHOR</h2>
<p>Alan Char</p> <h2>FILES</h2>
<dl> 
<dt>/usr/games/teachgammon</dt> 
<dd>rules and tutorial</dd> 
<dt>/usr/share/misc/termcap</dt> 
<dd>terminal capabilities</dd>
</dl> <h2>BUGS</h2>
<p>The program's strategy needs much work.</p>
