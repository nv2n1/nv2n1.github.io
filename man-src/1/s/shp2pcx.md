---
title: "shp2pcx(1)"
name: "shp2pcx"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shp2pcx/"
description: "shp2pcx – extract images from a Shape (SHP) file into PCX files"
---

<p>shp2pcx – extract images from a Shape (SHP) file into PCX files</p>
 <h2>SYNOPSIS</h2>
<pre><code>shp2pcx SHAPE PREFIX PALETTE</code></pre><h2>DESCRIPTION</h2>
<p><b>shp2pcx</b> converts all frames contained in a Shape file into PCX-format image files. Shape files are used for storage of all visible elements (from UI buttons to terrain features) of the games <i>Exult</i> supports.</p>
<p><i>SHAPE</i> is the name of the Shape file acting as the source. Frames contained therein are saved as PCX files named <i>PREFIXnn</i><b>.pcx</b> with <i>nn</i> replaced by the frame number (counting from zero). All PCX files get their palette from <i>PALETTE</i>.</p>
<p>Before extraction the number of frames, and the Shape's origin coordinates are shown. Additionally, extraction progress is communicated by printing a message containing the resulting file's name for every processed frame.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>shp2pcx orc.shp orc std.pal</b></dt> 
<dd>Takes the frames contained in the Shape file <b>orc.shp</b>, and saves them with the palette from <b>std.pal</b> into PCX files <b>orc00.pcx</b>, <b>orc01.pcx</b>, <b>orc02.pcx</b>, etc.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Robert Bihlmeyer. It may be freely redistributed and modified under the terms of the GNU General Public License version 2 or higher.</p>
 <h2>SEE ALSO</h2>
<p><b>exult</b>(6), <b><a href="/docs/linux/man/1-pcxtoppm/">pcxtoppm</a></b>(1), <b>splitshp</b>(1)</p>
