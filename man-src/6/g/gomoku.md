---
title: "gomoku(6)"
name: "gomoku"
section: "6"
letter: "g"
url: "/docs/linux/man/6-gomoku/"
description: "gomoku – game of 5 in a row"
---

<p><code>gomoku</code> – game of 5 in a row</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gomoku</code></td> <td>[<code>-bcdu</code>] [<code>-D</code> <var>debugfile</var>] [<var>inputfile</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gomoku</code> is a two player game where the object is to get 5 in a row horizontally, vertically or diagonally on a 19 by 19 grid. By convention, black always moves first. With no arguments, <code>gomoku</code> will display a playing board and prompt for moves from the user. Valid moves are a letter for the column and a number for the row of an empty board location. Entering ``quit&quot; or ``resign&quot; will end the game. You can save the current state of the game by entering ``save&quot; and supplying a file name when prompted. The optional file <var>inputfile</var> can be used to restore a saved game.</p>
<p>The options are:</p>
<dl> 
<dt><code>-b</code></dt> 
<dd>This option sets background mode. Input moves are read from standard input, the computer picks a move, and prints it to standard output. The first input line should be either ``black&quot; or ``white&quot; to specify whether <code>gomoku</code> has the first move or not respectively. This option was intended for game tournaments where a referee program handles the board display and pits one program against another.</dd> 
<dt><code>-c</code></dt> 
<dd>Computer versus computer. <code>gomoku</code> will play a game against itself. This is mostly used for testing.</dd> 
<dt><code>-d</code></dt> 
<dd>Print debugging information. Repeating this option more than once yields more detailed information.</dd> 
<dt><code>-D</code> <var>debugfile</var></dt> 
<dd>Print the debug information to <var>debugfile</var> instead of to the standard output.</dd> 
<dt><code>-u</code></dt> 
<dd>User versus user. This is mostly used for testing.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ralph Campbell</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The board display routines were based on the <code>goref</code> program written by Peter Langston.</p>
