---

title: "imagetops(1)"
name: "imagetops"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imagetops/"
description: "imagetops – generic image to ps filter"
---

<p>imagetops – generic image to ps filter</p> <h2>SYNOPSIS</h2>
<pre><code>imagetops [-gray] [arguments for pnmtops]
    [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>imagetops</b> is a generic image to ps filter. It can be used as print filter in KDE.</p>
<p><b>imagetops</b> works in two steps:</p>
<dl> 
<dt> 1.</dt> 
<dd>the given file is converted to PNM format by analyzing the file format and calling the appropriate conversion program.</dd> 
<dt> 2.</dt> 
<dd>the file in PNM format is converted to PS format by calling <b>pnmtops</b>.</dd>
</dl>
<p>The supported mime types are: jpeg, png, x-png, bmp, x-bmp, gif and tiff.</p>
<p><b>imagetops</b> supports reading the parameters via stdin. A temporary file in <i>$TMPDIR</i> (or <i>/tmp</i> if unset) is created then.</p> <h2>OPTIONS</h2> <h3>Options:</h3>
<dl> 
<dt><b>-gray</b></dt> 
<dd>convert image to grayscale</dd>
</dl> <h3>Arguments:</h3>
<dl> 
<dt><b>arguments for pnmtops</b></dt> 
<dd>arguments passed to pnmtops</dd> 
<dt><i>filename</i></dt> 
<dd>image file to convert</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bmptoppm/">bmptoppm</a></b>(1), <b><a href="/docs/linux/man/1-giftopnm/">giftopnm</a></b>(1), <b><a href="/docs/linux/man/1-jpegtopnm/">jpegtopnm</a></b>(1), <b><a href="/docs/linux/man/1-pngtopnm/">pngtopnm</a></b>(1), <b><a href="/docs/linux/man/1-ppmtopgm/">ppmtopgm</a></b>(1),  <b><a href="/docs/linux/man/1-pnmtops/">pnmtops</a></b>(1)</p> <h2>AUTHORS</h2>
<pre>The KDE project

</pre>
<p>Please use http://bugs.kde.org to report bugs.</p>
<p>This manual page was written by Holger Hartmann &lt;Holger_Hartmann@gmx.de&gt; for the <b>Debian</b> Project (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On <b>Debian</b> systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
