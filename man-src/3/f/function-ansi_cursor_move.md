---
title: "function::ansi_cursor_move(3)"
name: "function-ansi_cursor_move"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ansi_cursor_move/"
description: "function::ansi_cursor_move – Move cursor to new coordinates."
---

<p>function::ansi_cursor_move – Move cursor to new coordinates.</p> <h2>SYNOPSIS</h2>
<pre><code>    ansi_cursor_move(x:long,y:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>x</i></p>
<p>Row to move the cursor to.</p>
<p><i>y</i></p>
<p>Colomn to move the cursor to.</p> <h2>DESCRIPTION</h2>
<p>Sends ansi code for positioning the cursor at row x and column y. Coordinates start at one, (1,1) is the top-left corner.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ansi</i>(3stap)</p>
