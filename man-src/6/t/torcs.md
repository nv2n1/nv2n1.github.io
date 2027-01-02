---
title: "torcs(6)"
name: "torcs"
section: "6"
letter: "t"
url: "/docs/linux/man/6-torcs/"
description: "torcs – Racing car simulator"
---

<p>torcs – Racing car simulator</p> <h2>SYNOPSIS</h2>
<pre><code>torcs [-l|-d|-g|-e] [-s] [-r] [-k]
torcs -h</code></pre><h2>DESCRIPTION</h2>
<p>TORCS, The Open Racing Car Simulator, is a car racing simulation, which allows you to drive in races against opponents simulated by the computer. You can also develop your own computer-controlled drivers (also called robots) in C or C++. TORCS is widely used in research and education as base for various projects and experiments. A rich toolchain and documentation is available. TORCS is &quot;Open Source&quot; (GNU General Public License Version 2 or later).</p> <h2>INGAME HELP</h2>
<p>Press the F1 key to get help in game.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>list the dynamically linked libraries</dd> 
<dt><b>-d</b></dt> 
<dd>run under gdb and print stack trace on exit</dd> 
<dt><b>-g</b></dt> 
<dd>run under valgrind (requires a debug build for useful results)</dd> 
<dt><b>-e</b></dt> 
<dd>display the commands to issue when you want to run under gdb</dd> 
<dt><b>-s</b></dt> 
<dd>disable multitexturing (for ancient graphics cards)</dd> 
<dt><b>-r</b></dt> 
<dd>run race in command line mode, see FAQ for details</dd> 
<dt><b>-k</b></dt> 
<dd>suppress dlclose for modules (useful to get symbol information with valgrind)</dd> 
<dt><b>-h</b></dt> 
<dd>display usage  </dd>
</dl> <h2>SEE ALSO</h2>
<p>Visit http://www.torcs.org for more information (tutorials, videos, FAQ, tools, addon content, etc.).</p> <h2>AUTHOR</h2>
<p>Manual page written by Rudy Godoy and Bernhard Wymann.</p>
