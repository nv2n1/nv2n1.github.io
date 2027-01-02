---
title: "wmsetbg(1)"
name: "wmsetbg"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmsetbg/"
description: "wmsetbg – sets the background on the X11 display"
---

<p>wmsetbg – sets the background on the X11 display</p> <h2>SYNOPSIS</h2>
<pre><code>wmsetbg [-display display] [--update-domain domain|--update-wmaker] [options] [image]</code></pre><h2>DESCRIPTION</h2>
<p><b>wmsetbg</b> reads the specified <i>image</i> (in any format supported by the <i>WRaster</i> library) and puts it on the root window. It can either scale the image or tile it to make it fit the root window. Window Maker uses this command internally to set the root window image on start up.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--back-color</b>|<b>-b</b> <i>color</i></dt> 
<dd>the specified <i>color</i> is used as the background color for the <i>texture</i>. Window Maker temporary sets the background to this color while loading and processing the texture. You can specify colors using their X11 names or as an RGB triplet (either as &quot;rgb:RR/GG/BB&quot; or &quot;#RRGGBB&quot;) (reference to appropriate manpage should be here). In the later case <i>color</i><b> is a quoted string.</b></dd> 
<dt><b>--center</b>|<b>-e</b></dt> 
<dd>centers the <i>image</i> in the screen</dd> 
<dt><b>--colors</b>|<b>-c</b> <i>count</i></dt> 
<dd>limit the number of colors per channel to use for the image</dd> 
<dt><b>-display</b> <i>display</i></dt> 
<dd>connect to the X <i>display</i></dd> 
<dt><b>--dither</b>|<b>-d</b></dt> 
<dd>enable color dithering on <i>image</i></dd> 
<dt><b>--fillscale</b>|<b>-f</b></dt> 
<dd>scales the specified <i>image</i> to fill screen while preserving aspect ratio</dd> 
<dt><b>--help</b>|<b>-h</b></dt> 
<dd>print a help message with the list of options</dd> 
<dt><b>--match</b>|<b>-m</b></dt> 
<dd>use the best-matching-color algorithm when converting image to indexed color palette</dd> 
<dt><b>--maxscale</b>|<b>-a</b></dt> 
<dd>scales the specified <i>image</i> to fit inside the screen preserving its aspect ratio</dd> 
<dt><b>--parse</b>|<b>-p</b> <i>texture</i></dt> 
<dd>parses the specified <i>texture</i> as a <i>proplist style texture</i></dd> 
<dt><b>--scale</b>|<b>-s</b></dt> 
<dd>scales the specified <i>image</i> to fill the screen (default)</dd> 
<dt><b>--smooth</b>|<b>-S</b></dt> 
<dd>use a smooth scaling algorithm when resizing <i>image</i></dd> 
<dt><b>--tile</b>|<b>-t</b></dt> 
<dd>tiles the specified <i>image</i></dd> 
<dt><b>--update-domain</b>|<b>-D</b> <i>domain</i></dt> 
<dd>updates the specified <i>domain</i> database</dd> 
<dt><b>--update-wmaker</b>|<b>-u</b></dt> 
<dd>updates the Window Maker defaults database</dd> 
<dt><b>--version</b>|<b>-v</b></dt> 
<dd>print the version of Window Maker from which the program comes</dd> 
<dt><b>--workspace</b>|<b>-w</b> <i>workspace</i></dt> 
<dd>update background only for the specified <i>workspace</i></dd> 
<dt><b>--xinerama</b>|<b>-X</b></dt> 
<dd>stretch image across Xinerama heads</dd>
</dl> <h2>INDEXED COLOR SCREENS</h2>
<p>If your screen is not in a <b>True Color</b> configuration (generally sold as 16,777,216 colors) but in a indexed color mode (256 colors, 16 colors, ... which are based on a <b>ColorMap</b>) then Window Maker may need to process the image to convert it to a limited number of colors before using it for a background image.</p>
<p>There are two options to choose what algorithm you want to use:</p>
<dl> 
<dt><b>--match</b> or <b>-m</b></dt> 
<dd>Search for the closest matching color from the current colormap; this is the fastest algorithm but may lead to less good-looking result.</dd> 
<dt><b>--dither</b> or <b>-d</b></dt> 
<dd>Use a more complex algorithm which modify surrounding pixels to get a closer-looking color on average; this is slower but provides better looking images.</dd>
</dl>
<p>If none is specified, then it is Window Maker's configuration choice that will be used.</p>
<p>You can also use the option <b>--colors</b> to reduce the total number of colors from the <i>image</i> before the algorithm is applied. The value specified with the option defines the number of possible values for each primary color (red, green and blue), for example <i>8</i> would reduce the image to use only 8*8*8=512 colors before applying the conversion algorithm.</p> <h2>SEE ALSO</h2>
<p><b>wmaker</b>(1)</p> <h2>AUTHOR</h2>
<p>This man page was written by Marcelo Magallon &lt;mmagallo@debian.org&gt;.</p>
<p>Window Maker was written by Alfredo K. Kojima &lt;kojima@windowmaker.info&gt;. wmsetbg was written by Dan Pascu &lt;dan@windowmaker.info&gt;</p>
