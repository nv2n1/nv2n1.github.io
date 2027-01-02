---
title: "terraingenerator(1)"
name: "terraingenerator"
section: "1"
letter: "t"
url: "/docs/linux/man/1-terraingenerator/"
description: "terraingenerator – program to combine the terrains"
---

<p>terraingenerator – program to combine the terrains</p> <h2>SYNOPSIS</h2>
<pre><code>terraingenerator [{-h | --help} | {-v | --version} | {--overwrite} | {-e | --embed-image} | {-c T1 [T2 [Tn...]] | --combine T1 [T2 [Tn...]]} | {-s TS1 [TS2 [TSn...]] | --source TS1 [TS2 [TSn...]]} | {-o OUT | --output OUT} | {-p T1 [T2 [Tn...]] | --priority T1 [T2 [Tn...]]}]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>terraingenerator</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>terraingenerator</b> is a program that combines terrains and outputs a tileset</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show version of program.</p>
<p><b>--overwrite</b></p>
<p>Target is overwritten rather than extended.</p>
<p><b>-e</b>, <b>--embed-image</b></p>
<p>Tile images will be embedded in the TSX file instead of being saved as a separated PNG file.</p>
<p><b>-c </b><b></b><i>T1</i><b> </b><b>[</b><i>T2</i> <i>[Tn...]</i>], <b>--combine </b><b></b><i>T1</i><b> </b><b>[</b><i>T2</i> <i>[Tn...]</i>]</p>
<p>Specify the terrains to combine together (all combinations)</p>
<p><b>-s </b><b></b><i>TS1</i><b> </b><b>[</b><i>TS2</i> <i>[TSn...]</i>], <b>--source </b><b></b><i>TS1</i><b> </b><b>[</b><i>TS2</i> <i>[TSn...]</i>]</p>
<p>Add source tilesets, order is not important.</p>
<p><b>-p </b><b></b><i>OUT</i>, <b>--output </b><b></b><i>OUT</i></p>
<p>Specify output tileset filename.</p>
<p><b>-p </b><b></b><i>T1</i><b> </b><b>[</b><i>T2</i> <i>[Tn...]</i>], <b>--priority </b><b></b><i>T1</i><b> </b><b>[</b><i>T2</i> <i>[Tn...]</i>]</p>
<p>Add terrain names to priority list (T1 &lt; T2 &lt; Tn)</p> <h2>BUGS</h2>
<p>The upstreams BTS can be found at <b>https://github.com/bjorn/tiled/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b>tiled</b>(1), <b>tmxviewer</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Ying-Chun Liu</b> &lt;paulliu@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 Ying-Chun Liu (PaulLiu) <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
