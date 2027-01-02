---
title: "ifs(6)"
name: "ifs"
section: "6"
letter: "i"
url: "/docs/linux/man/6-ifs/"
description: "ifs – draws spinning, colliding iterated-function-system images"
---

<p>ifs – draws spinning, colliding iterated-function-system images</p> <h2>SYNOPSIS</h2>
<pre><code>ifs [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--no-db] [--delay number] [--detail number] [--colors number] [--functions number] [--iterate | --recurse] [--no-rotate] [--no-scale] [--no-translate] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>ifs</i> program draws spinning, colliding iterated-function-system images.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--no-db</b></dt> 
<dd>Disable double-buffering.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 20000</dd> 
<dt><b>--colors <i>number</i></b></dt> 
<dd>Number of colours to use. Default: 200</dd> 
<dt><b>--detail <i>number</i></b></dt> 
<dd>In <i>--iterate</i> mode, number of times to randomly iterate the functions, in thousands. In <i>--recurse</i> mode, number of times to apply functions (recursion depth) before drawing each point. Default: 9</dd> 
<dt><b>--functions <i>number</i></b></dt> 
<dd>Number of functions to be iterated. Default: 3</dd> 
<dt><b>--iterate</b></dt> 
<dd>Calculate by iteratively applying the functions in a random order, usually faster than <i>--recurse</i>. This is the default.</dd> 
<dt><b>--recurse</b></dt> 
<dd>Calculate by recursively applying all combinations of the functions. This is the historical behavior and may produce neater output than <i>--iterate</i>.</dd> 
<dt><b>--no-rotate</b></dt> 
<dd>Disable the rotation component of the functions.</dd> 
<dt><b>--no-scale</b></dt> 
<dd>Disable the scaling component of the functions.</dd> 
<dt><b>--no-translate</b></dt> 
<dd>Disable the varying translation component of the functions.</dd> 
<dt><b>--no-multi</b></dt> 
<dd>Turn off multi-coloured mode, only one colour is used to colour the whole set.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>ifs</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © Chris Le Sueur and Robby Griffin, 2005-2006</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE X CONSORTIUM BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>AUTHOR</h2>
<p>This version by Chris Le Sueur &lt;thefishface@gmail.com&gt;, Feb 2005 Many improvements by Robby Griffin &lt;rmg@terc.edu&gt;, Mar 2006</p>
