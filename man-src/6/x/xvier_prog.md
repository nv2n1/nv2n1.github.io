---
title: "xvier_prog(6)"
name: "xvier_prog"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xvier_prog/"
description: "xvier – a X11 board game."
---

<p>xvier – a X11 board game.</p> <h2>SYNOPSIS</h2>
<pre><code>xvier [ -display displayname ] [ -geometry geometry ] [ -fn fontpattern ] [ -iconic ] [ -rows rows ] [ -columns columns ] [ -prog programpath ] [ -level levelnumber ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Xvier</i> is a board game where you and the computer alternately throw stones into free columns. The stones pile up in the columns, and the goal is to get four stones in a row, in a column or diagonally. You can choose various board sizes and levels of difficulty.</p>
<p>During the game you click with the mouse onto the column where you want to put your stone. Another possibility is a lower case letter in the range 'a' to 'm' (maximally) where 'a' is the left column. If you want to change the level of difficulty, you must use the keyboard. Simply type the number of the desired level. These levels correspond to the search depth of the game program. The meaning of the command line options and buttons is given below.</p>
<p>While the game program computes a move, everything besides <i>Change</i> and <i>Quit</i> is blocked.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-display</b><i> displayname</i></dt> 
<dd>The X11 screen you want to use.</dd> 
<dt><b>-geometry</b><i> geometry</i></dt> 
<dd>The desired geometry of the game window.</dd> 
<dt><b>-fn</b><i> fontpattern</i></dt> 
<dd>A pattern describing the fonts which are used for the buttons and messages. <i>Xvier</i> chooses the biggest font that fits into the window. Therefore the pattern should describe different sizes of one font. The default is <b>*-Helvetica-Medium-R-Normal-*</b>.</dd> 
<dt><b>-iconic</b></dt> 
<dd>Start in iconic state.</dd> 
<dt><b>-rows</b><i> rows</i></dt> 
<dd>The number of rows of the board. The possible range is 4 to 13. The default is 6.</dd> 
<dt><b>-columns</b><i> columns</i></dt> 
<dd>The number of columns of the board. The possible range is 4 to 13. The default is 7.</dd> 
<dt><b>-prog</b><i> programpath</i></dt> 
<dd>The path of the game program.</dd> 
<dt><b>-level</b><i> levelnumber</i></dt> 
<dd>The level of difficulty to start with. The possible range is 0 to 9. The default is 0.</dd>
</dl> <h2>BUTTONS</h2>
<p>The keyboard equivalents of the buttons are given in brackets.</p>
<dl> 
<dt><b>Quit ['q' or 'Q']</b></dt> 
<dd>Finish the game.</dd> 
<dt><b>New ['n' or 'N']</b></dt> 
<dd>Start a new game.</dd> 
<dt><b>Undo ['u' or 'U']</b></dt> 
<dd>Undo one move.</dd> 
<dt><b>Start ['s' or 'S']</b></dt> 
<dd>Let the computer begin with the first move. The board must be empty.</dd> 
<dt><b>Change ['C']</b></dt> 
<dd>Exchange the colours of your and the computer's stones.</dd>
</dl> <h2>AUTHOR</h2>
<p>Norbert Jung	jung@dia.informatik.uni-stuttgart.de</p>
