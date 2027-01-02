---
title: "xautomation(7)"
name: "xautomation"
section: "7"
letter: "x"
url: "/docs/linux/man/7-xautomation/"
description: "xautomation – control X from the command line, and find things on the screen"
---

<p>xautomation – control X from the command line, and find things on the screen</p> <h2>DESCRIPTION</h2>
<p><b>xautomation</b> is a set of command lines programs to control X and do &quot;visual scraping&quot; to find things on the screen. The control interface allows mouse movement, clicking, button up/down, key up/down, etc, and uses the XTest extension so you don't have the annoying problems that xse has when apps ignore sent events. The visgrep program find images inside of images and reports the coordinates, allowing programs to find buttons, etc, on the screen to click on.</p>
<p>xautomation consists in the following programs:</p>
<dl> 
<dt><b>pat2ppm</b></dt> 
<dd>Converts an image file from PAT to PPM format.</dd> 
<dt><b>patextract</b></dt> 
<dd>Extract a part of a PNG image file.</dd> 
<dt><b>png2pat</b></dt> 
<dd>Converts an image file from PNG to PAT format.</dd> 
<dt><b>rgb2pat</b></dt> 
<dd>Converts an image file from 24-bit RGB to PAT format</dd> 
<dt><b>visgrep</b></dt> 
<dd>Visual grep, greps for images in another image.</dd> 
<dt><b>xmousepos</b></dt> 
<dd>Gets and prints the current mouse position.</dd> 
<dt><b>xte</b></dt> 
<dd>Generates fake input using the XTest extension.  </dd>
</dl>
<p>For more information, please see the individual manpages of these programs.</p>
 <h2>SEE ALSO</h2>
<p><b>pat2ppm</b>(1), <b>patextract</b>(1), <b>png2pat</b>(1), <b>rgb2pat</b>(1), <b>visgrep</b>(1), <b>xmousepos</b>(1), <b>xte</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>xautomation</b> was written by Steve Slaven &lt;bpk@hoopajoo.net&gt;.</p>
<p>This manual page was written by Aurelien Jarno &lt;aurel32@debian.org&gt;, for the Debian project (but may be used by others).</p>
