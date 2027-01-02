---
title: "gitview(1)"
name: "gitview"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitview/"
description: "gitview – An ASCII/HEX file viewer"
---

<p>gitview – An ASCII/HEX file viewer</p> <h2>SYNOPSIS</h2>
<pre><code>gitview [-hvcblp] file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gitview</b> command.</p>
<p><b>gitview</b> is an ASCII/HEX file viewer. Use the `arrows', `PageUp', `PageDown', `Home', `End', `^N', `^P', `^V', `ESC v', `Space' and `Backspace' to move in the file, `^L' to refresh the screen and `F10', `q' or `^X ^C' to leave.</p>

<p>More extensive documentation on <i>gitview</i> and the other <b>gnuit</b> tools is available in info format, try <i>'info gnuit'.</i></p>

<p>You can change these keys, just read the GITVIEW-Setup, GITVIEW-Color, GITVIEW-Monochrome and GITVIEW-Keys sections in the configuration files <b>gnuitrc.TERM</b>.</p>

<p><b>gitview</b> is part of <b><a href="/docs/linux/man/1-git/">git</a></b>(1), the GNU Interactive Tools.</p>
 <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the Info files.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-c</b></dt> 
<dd>Use ANSI colours.</dd> 
<dt><b>-b</b></dt> 
<dd>Don't use ANSI colours.</dd> 
<dt><b>-l</b></dt> 
<dd>Don't use last screen character.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gitfm</b>(1)</p>
<p><b>gitview</b> and <b>gitfm</b> are documented fully by <i>GNU Interactive Tools</i>, available via the Info system.</p>
 <h2>BUGS</h2>
<p>Please send bug reports to: <br/> <i>gnuit-dev@gnu.org</i></p>
 <h2>AUTHORS</h2>
<p><i>Tudor Hulubei &lt;tudor@cs.unh.edu&gt;</i> <br/> <i>Andrei Pitis &lt;pink@pub.ro&gt;</i> <br/> <i>Ian Beckwith &lt;ianb@erislabs.net&gt; (Current maintainer)</i></p>
