---
title: "wdmLogin(1)"
name: "wdmlogin"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wdmlogin/"
description: "wdmLogin – wdm login panel"
---

<p>wdmLogin – wdm login panel</p> <h2>SYNOPSIS</h2>
<pre><code>wdmLogin [-d display] [-l logo] [-w &lt;window managers&gt;] [-b background] [-h helpfile] [-u username] [-p password]</code></pre><h2>DESCRIPTION</h2>
<p><b>wdmLogin</b> is greeter designed to work with <b>wdm</b>(1x). It has several features not found on xdm's greeter. wdmLogin should not be called directly, that's wdm's task.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>starts on the specified <i>display</i></dd> 
<dt><b>-l</b></dt> 
<dd>uses the specified <i>logo</i> for the panel. The logo will be <b>resized</b> to 200 by 130 pixels.</dd> 
<dt><b>-w</b></dt> 
<dd>presents the <b>colon separated</b> list of <i>window managers</i>, for the user to pick one, or None if you want only NoChange to appear.</dd> 
<dt><b>-a</b></dt> 
<dd>enables animations consisting of shaking the Login panel (if an error) and rolling up the image (when closing the panel).</dd> 
<dt><b>-h</b></dt> 
<dd>uses the specified text file to display in the help panel instead of the static help message which is in the sources. Take care of long lines which may cause display trouble in the help panel.</dd> 
<dt><b>-u</b></dt> 
<dd>use the default username and password as specified in wdm-config if nothing is typed by the user. USE WITH EXTREME CAUTION.</dd> 
<dt><b>-b</b></dt> 
<dd>uses the specified background image (see the next section). If this is not specified, then the background is <b>NOT</b> set.</dd>
</dl> <h2>BACKGROUND IMAGE SPECIFICATION</h2>
<p>There are several possible ways of specifying a background image. The generic format is -b<i>type</i>:<i>image</i>. <i>type</i> can be any of:</p>
<dl> 
<dt><b>none</b></dt> 
<dd>do not set the background. This user can still set the background via other means.</dd> 
<dt><b>solid</b></dt> 
<dd>it renders a solid background, and <i>image</i> is a color name</dd> 
<dt><b>hgradient</b>, <b>vgradient</b>, <b>dgradient</b></dt> 
<dd>a gradient (either horizontal, vertical or diagonal) will be rendered. <i>image</i> is <b>comma separated</b> of color names, and any number of colors can be specified.</dd> 
<dt><b>pixmap</b></dt> 
<dd>a pixmap will be used for the background. <i>image</i> is the full path to an image file (tiff, png, jpeg and xpm allowed) and it will be scaled to use the full screen.</dd>
</dl> <h2>FILES</h2>
<p><b>wdmLogin</b> can be customized by modifying <i>/etc/X11/wdm/wdm-config</i>.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Some variables that defines locale affects the look of wdmLogin. wdm program will set LANG environment variable according to `wdmLocale' resource in wdm-config file.</p> <h2>SEE ALSO</h2>
<p><b>wdm</b>(1x) , <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1)</p> <h2>AUTHOR</h2>
<p>wmdLogin was written by Gene Czarcinski &lt;genec@mindspring.com&gt;. wdm is based on work by Tom Rothamel (xdm's external greeter protocol) and xdm itself, (c) 1988 X Consortium</p>
<p>This man page was written by Marcelo Magallon &lt;mmagallo@debian.org&gt; and modified by Jerome Alet &lt;alet@unice.fr&gt;</p>
