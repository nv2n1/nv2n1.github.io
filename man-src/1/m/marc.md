---
title: "marc(1)"
name: "marc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-marc/"
description: "marc – archive merger"
---

<p>marc – archive merger</p> <h2>SYNOPSIS</h2>
<pre><code>marc tgtarc srcarc [ files ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Reads <i>files</i> from the arc archive <i>srcarc</i> and add them to the arc archive <i>tgtarc</i>.</p> <h2>HISTORY</h2>
<p><i>Arc</i> has been in use in the CP/M and MSDOS world for many years. Thom Henderson developed the original version, but it is important to note that <i>arc</i> is based on the file compression theories developed by Huffman, Welch, Knott, Knuth, and many other scientists. This implementation is based on version 5.21 of the MSDOS program.</p> <h2>BUGS</h2>
<p><i>Arc</i> behaves just like the PC version of the program; all functions of the &quot;usage&quot; display are working. Full compatibility with PC ARC files is maintained, the price for which is that <i>arc</i> doesn't like long filenames, and can only archive files with names of up to 12 characters. It will *sometimes* do The Right Thing with them, but I suggest you put long-winded filenames in a &quot;shar&quot; before <i>arc</i>ing them.</p>
<p>There shouldn't be any problems, (hah!) but if you find any, please send them to me at:</p>
<p>	hyc@hanauma.jpl.nasa.gov</p>
 <h2>AUTHORS</h2>
<p>Original MSDOS program by Thom Henderson <br/> COPYRIGHT(C) 1985-87 by System Enhancement Associates. You may copy and distribute this program freely, under the terms of the General Public License.</p>
<p>Original Lempel-Zev code derived from compress 4.0. Modified to support Squashing by Dan Lanciani (ddl@harvard.edu) Ported from MSDOS by Howard Chu, with help from John Gilmore (hoptoad!gnu), James Turner (daisy!turner) and others.</p>
