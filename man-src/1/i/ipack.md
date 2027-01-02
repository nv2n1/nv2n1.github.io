---
title: "ipack(1)"
name: "ipack"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipack/"
description: "ipack – Manipulate Flex files containing Shapes"
---

<p>ipack – Manipulate Flex files containing Shapes</p>
 <h2>SYNOPSIS</h2>
<p>ipack -c SCRIPT</p><p>ipack -x SCRIPT</p><p>ipack -u SCRIPT</p><h2>DESCRIPTION</h2>
<p>Flex files containing Shapes are used for the storage visual elements by the games <i>Exult</i> supports. While <b>expack</b>(1) can operate on such files, using <b>ipack</b> is more comfortable. It can extract images from the Flex file directly into PNG-format, and create or update Flex files from a list of PNG files.</p>
<p>The first parameter determines the mode of operation:</p>

<dl> 
<dt><b>-c</b> Creation</dt> 
<dd>New Flex and palette files are created according to the instructions contained in the <i>SCRIPT</i> file.  </dd> 
<dt><b>-u</b> Update</dt> 
<dd>Works like Creation, but updates an existing Flex file.  </dd> 
<dt><b>-x</b> Extraction</dt> 
<dd>The contents of the Flex file described in the <i>SCRIPT</i> file are extracted as PNG is dissected into its contents, as described in this script file.  </dd>
</dl> <h3>Script File Format</h3>
<p>Empty lines, and lines starting with a pound sign (<b>#</b>) are ignored.</p>
<p>The names of the associated Flex archive and palette files are given in lines containing optional whitespace, one of the tokens <b>archive</b> or <b>palette</b>, whitespace, and the filename.</p>
<p>Other lines define one shape each, and must begin with an image slot number, followed by a slash (<b>/</b>), the number of frames, a colon (<b>:</b>), and finally the PNG file specification. The numbers may be given either in decimal, in octal prefixed with <b>0</b>; or in hexadecimal prefixed with <b>0x</b>. The file specification consists of the filename <i>PREFIX</i>, optionally followed by a number and direction in brackets, optionally followed by whitespace and the word <b>flat</b>.</p>
<p>Per default, each shape corresponds to a number of PNG files (one for each frame) named <i>PREFIXnn</i><b>.png</b> with <i>nn</i> replaced by the frame number. If the optional bracket expression is used in the specification the Shape corresponds to a single PNG file instead. This file contains all frames, each of which is 8 by 8 pixels in size, arranged next to each other in a rectangular grid. The number in the bracket expression gives the size of this grid in the direction indicated. The direction can be either <b>down</b> or <b>across</b>.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>ipack -c island.scr</b></dt> 
<dd>Creates a Flex file and a palette file as specified by <b>island.scr</b>.  </dd> 
<dt><b>ipack -x island.scr</b></dt> 
<dd>Extracts all components described in <b>island.scr</b> from the Flex file given therein.  </dd>
</dl> <h3>Example script</h3>
<p># script file for island.flx <br/> archive island.flx <br/> # put the palette into this file <br/> palette island.pal <br/> # the zeroth image has 32 frames in the files <br/> # zero00.png to zero31.png <br/> 0/32:zero <br/> # image 5 consists of 22 frames stored in file <br/> # five.png in a grid 5 frames across (which means <br/> # 5 rows of which the last holds only 2 frames) <br/> 5/22:five(5 across) flat <br/> # image 4 consists of 12 frames stored in file <br/> # four.png in a 3 by 4 grid <br/> 4/12:four(4 down) flat <br/> # images 1 to 3 are unspecified</p>
 <h2>BUGS</h2>
<p>Tiled Shapes are currently extracted into multiple PNG files, not a single file as expected during Create/Update.</p>
 <h2>AUTHOR</h2>
<p>This manpage was written by Robert Bihlmeyer. It may be freely redistributed and modified under the terms of the GNU General Public License version 2 or higher.</p>
 <h2>SEE ALSO</h2>
<p><b>expack</b>(1), <b>exult</b>(6)</p>
