---
title: "xlincity(6)"
name: "xlincity"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xlincity/"
description: "lincity, xlincity – a city/country simulation game."
---

<p>lincity, xlincity – a city/country simulation game.</p> <h2>SYNOPSIS</h2>
<pre><code>lincity [-w] [-R red-gamma] [-G green-gamma] [-B blue-gamma] [-m mode]
xlincity [-v] [-g geometry] [-d] [-r] [-w] [-R red-gamma] [-G green-gamma] [-B blue-gamma]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b></dt> 
<dd>Use a gamma correction for the graphic with the values 1.0 for red, 0.0 for green and 0.4 for blue. <br/> Please note: The gamma values used are not a gamma correction in the traditional way. Just check it out.</dd> 
<dt><b>-R <i>red</i></b></dt> 
<dd>The value for the gamma correction for red color-part. This option takes a floating point argument.</dd> 
<dt><b>-G <i>green</i></b></dt> 
<dd>The value for the gamma correction for green color-part. This option takes a floating point argument.</dd> 
<dt><b>-B <i>blue</i></b></dt> 
<dd>The value for the gamma correction for blue color-part. This option takes a floating point argument.</dd> 
<dt><b>-m <i>mode</i></b></dt> 
<dd>Set the VGA mode. This option is ignored on X Windows. The choices for modes are: <br/> lincity -m 10 ## mode 10, 640x480 <br/> lincity -m 11 ## mode 11, 800x600 <br/> lincity -m 12 ## mode 12, 1024x768 <br/> lincity -m 13 ## mode 13, 1280x1024</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose on startup (this tells the lincity version).</dd> 
<dt><b>-g <i>geom</i></b></dt> 
<dd>Specify the X11 geometry argument. E.g. use <b>-g <i>+0+0</i></b> to put the window to the upper left corner on startup.</dd> 
<dt><b>-d</b></dt> 
<dd>Perform pix doubling. Pix doubling renders each pixel as a 2 x 2 square, which has the effect of making the game appear twice as large on the screen. This option only applies to the X Windows version.</dd> 
<dt><b>-r</b></dt> 
<dd>Add an extra border around the game. This option only applies to the X Windows version.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Lincity</b> is a city/country simulation game running with SVGA graphics on a Linux console or in an X11 window under Linux and other platforms.</p>
<p>You are required to build and maintain a city. You must feed, house, provide jobs and goods for your residents. You can build a sustainable economy with the help of renewable energy and recycling, or you can go for broke and build rockets to escape from a pollution ridden and resource starved planet, it's up to you. Due to the finite resources available in any one place, this is not a game that you can leave for long periods of time.</p>
<p>For more about how to play, please read the excellent online help provided with the game. Right click almost anywhere to get help.</p>
<p>To subscribe to the Lincity mailing list, see the web site at sourceforge: <i>http://sf.net/projects/lincity</i> <br/>
</p> <h2>AUTHOR</h2>
<p>Lincity is copyrighted software. Copyright (c) I J Peters 1995-1997. Copyright (c) Greg Sharp 1997-2003. Copyright (c) Corey Keasling 2000-2003.</p>
<p>You may freely copy, distribute and modify lincity under the terms of the</p>
<p> <br/> GNU GENERAL PUBLIC LICENSE</p>
<p>Please read the file COPYING for the GPL.</p>
