---
title: "worms(6)"
name: "worms"
section: "6"
letter: "w"
url: "/docs/linux/man/6-worms/"
description: "worms – animate worms on a display terminal"
---

<p><code>worms</code> – animate worms on a display terminal</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>worms</code></td> <td>[<code>-ft</code>] [<code>-d</code> <var>delay</var>] [<code>-l</code> <var>length</var>] [<code>-n</code> <var>number</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>A UNIX version of the DEC-2136 program “worms”.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-f</code></dt> 
<dd>Makes a “field” for the worm(s) to eat.</dd> 
<dt><code>-t</code></dt> 
<dd>Makes each worm leave a trail behind it.</dd> 
<dt><code>-d</code></dt> 
<dd>Specifies a delay, in milliseconds, between each update. This is useful for fast terminals. Reasonable values are around 20-200. The default is 0.</dd> 
<dt><code>-l</code></dt> 
<dd>Specifies a length for each worm; the default is 16.</dd> 
<dt><code>-n</code></dt> 
<dd>Specifies the number of worms; the default is 3.</dd>
</dl>
