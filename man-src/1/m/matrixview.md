---
title: "matrixview(1)"
name: "matrixview"
section: "1"
letter: "m"
url: "/docs/linux/man/1-matrixview/"
description: "matrixview – seeing images in the matrix."
---

<p>matrixview – seeing images in the matrix.</p> <h2>SYNOPSIS</h2>
<pre><code>matrixview [--root/-r] [--maxfps/-x number] [--vsync/-y number] [--dpms/-M number] [--images/-i directory] [--scene_interval/-s number] [--matrix_interval/-m number] [--matrix_width/-X number] [--matrix_height/-Y number] [--contrast/-c number]</code></pre><h2>DESCRIPTION</h2>
<p>Assimilation of Matrix GL by Nightradio &lt;nightradio@knoppix.ru&gt; (http://knoppix.ru/matrixgl.shtml)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--maxfps <i>number</i></b></dt> 
<dd>Set maximum frame rate.</dd> 
<dt><b>--vsync <i>number</i></b></dt> 
<dd>Limit redraws to specified number of vertical refreshes. 0 - 100. Default: 1</dd> 
<dt><b>--dpms <i>number</i></b></dt> 
<dd>Stop rendering new frames if the display is not on. 0 - 1. Default: 1</dd> 
<dt><b>--images <i>directory</i></b></dt> 
<dd>Directory to load images from. If omitted, Matrix related images built into the screensaver are used.</dd> 
<dt><b>--scene_interval <i>number</i></b></dt> 
<dd>How long an image stays in the matrix. 0 - 120. Default: 5</dd> 
<dt><b>--matrix_interval <i>number</i></b></dt> 
<dd>How long do the normal matrix thing between scenes. Meaningless if --scene_interval is 0. 3 - 120. Default: 5</dd> 
<dt><b>--matrix_width <i>number</i></b></dt> 
<dd>Horizontal matrix resolution. 40 - 320. Default: 90</dd> 
<dt><b>--matrix_height <i>number</i></b></dt> 
<dd>Vertical matrix resolution. 30 - 240. Default: 70</dd> 
<dt><b>--contrast <i>number</i></b></dt> 
<dd>Image contrast %. 0 - 100. Default: 75</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 by Alex Zolotov and Tugrul Galatali.</p>
<p>MatrixView is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>MatrixView is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHOR</h2>
<p>Alex Zolotov &lt;nightradio@knoppix.ru&gt; and Tugrul Galatali &lt;tugrul@galatali.com&gt;</p>
