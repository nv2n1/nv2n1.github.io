---
title: "gitps(1)"
name: "gitps"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitps/"
description: "gitps – A process viewer/killer"
---

<p>gitps – A process viewer/killer</p> <h2>SYNOPSIS</h2>
<pre><code>gitps [-hvcblp]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gitps</b> command.</p>
<p><b>gitps</b> is an interactive process viewer/killer. It calls internally the <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) utility.</p>

<p>More extensive documentation on <i>gitps</i> and the other <b>gnuit</b> tools is available in info format, try <i>'info gnuit'.</i></p>

<p>Running `gitps' is self explanatory. Use the `arrows', `PageUp', `PageDown', `Home', `End', `^N', `^P', `^V', `ESC v', `Space' and `Backspace' to move in the list, `^L' to refresh it, `Enter' to change the default signal and `F10', `q' or `^X ^C' to leave.</p>

<p>You can change these keys, just read the GITPS-Setup, GITPS-Color, GITPS-Monochrome and GITPS-Keys sections in the configuration files <b>gnuitrc.TERM</b>.</p>

<p><b>gitps</b> is part of the GNU Interactive Tools.</p>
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
<dt><b>-p</b></dt> 
<dd>Pass the remaining arguments to <a href="/docs/linux/man/1-ps/">ps</a>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gitfm</b>(1)</p>
<p><b>gitps</b> and <b>gitfm</b> are documented fully by <i>GNU Interactive Tools</i>, available via the Info system.</p>
 <h2>BUGS</h2>
<p>Please send bug reports to: <br/> <i>gnuit-dev@gnu.org</i></p>
 <h2>AUTHORS</h2>
<p><i>Tudor Hulubei &lt;tudor@cs.unh.edu&gt;</i> <br/> <i>Andrei Pitis &lt;pink@pub.ro&gt;</i> <br/> <i>Ian Beckwith &lt;ianb@erislabs.net&gt; (Current maintainer)</i></p>
