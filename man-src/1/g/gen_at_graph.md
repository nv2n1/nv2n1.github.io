---
title: "gen_at_graph(1)"
name: "gen_at_graph"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gen_at_graph/"
description: "gen_at_graph – generates a random graph for use in algotutor."
---

<p>gen_at_graph – generates a random graph for use in algotutor.</p> <h2>SYNOPSIS</h2>
<pre><code>gen_at_graph [OPTION] ...</code></pre><h2>DESCRIPTION</h2>
<p>gen_at_graph generates a random graph for use in algotutor. Currently the only type of graph it can generate is a rectangular grid of vertices. Each vertex is connected to at most 8 adjacent vertices around it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b> <i>ROWS</i></dt> 
<dd>generate ROWS rows of vertices</dd> 
<dt><b>-c</b> <i>COLS</i></dt> 
<dd>generate COLS columns of vertices</dd> 
<dt><b>-w</b> <i>WIDTH</i></dt> 
<dd>make each grid cell WIDTH pixel wide</dd> 
<dt><b>-h</b> <i>HEIGHT</i></dt> 
<dd>make each grid cell HEIGHT pixel high</dd> 
<dt><b>-l</b> <i>LOWER</i></dt> 
<dd>make all random numbers greater than or equal to LOWER</dd> 
<dt><b>-u</b> <i>UPPER</i></dt> 
<dd>make all random numbers less than (but never equal to) UPPER</dd> 
<dt><b>-d</b> <i>PATTERN</i></dt> 
<dd>specify the probability of generating each diagonal</dd>
</dl> <h2>LICENSE</h2>
<p>This code is distributed under the GNU General Public License</p> <h2>AUTHOR</h2>
<p><b>Chao-Kuei Hung</b> ckhung AT cyut DOT edu DOT tw</p> <h2>SEE ALSO</h2>
<p>Please see /usr/share/doc/algotutor/doc/ for the full set of documentations.</p>
