---

title: "pbmclean(1)"
name: "pbmclean"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pbmclean/"
description: "pbmclean – despeckle a PBM image"
---

<p>pbmclean – despeckle a PBM image</p>
 <h2>SYNOPSIS</h2>
<pre><code>pbmclean [-minneighbors=N]
    [-black|-white] [-extended] [pbmfile]</code></pre><h2>OPTION USAGE</h2>
<p>You can use the minimum unique abbreviation of the options. You can use two hyphens instead of one. You can separate an option name from its value with white space instead of an equals sign.</p>
 <h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pbmclean</b> cleans up a PBM image of random specks. It reads a PBM image as input and outputs a PBM that is the same as the input except with isolated pixels inverted.</p>
<p>You can use <b>pbmclean </b> to clean up &quot;snow&quot; on bitmap images.</p>
<p>There are two ways <b>pbmclean</b> can define &quot;isolated&quot; pixels: simple and extended. When you specify <b>-extended</b>, <b>pbmclean</b> uses extended; otherwise it uses basic.</p>
 <h3>Basic Mode</h3>
<p>In basic mode, <b>pbmclean</b> looks at each pixel individually, and any pixel that doesn't have at least a minimum number of pixels of the same color touching it is considered isolated and <b>pbmclean</b> erases it.</p>
<p>The <b>-minneighbors</b> option specifies the minimum number of neighboring pixels of the same color for a pixel <i>not</i> to be considered isolated.</p>
<p>For example, if <b>-minneighbors</b> is two and there are two contiguous black pixels in an otherwise white field, each of those pixels is isolated, so <b>pbmclean</b> erases them - turns both white.</p>
<p>The default minimum 1 pixel - <b>pbmclean</b> flips only completely isolated pixels.</p>
<p>(A <b>-minneighbors</b> value greater than 8 generates a completely inverted image (but use <b>pnminvert</b> to do that) -- or a completely white or completely black image with the <b>-black</b> or <b>-white</b> option).</p>
<p><b>pbmclean</b> considers the area beyond the edges of the image to be white. (This matters when you consider pixels right on the edge of the image).</p>
<p><b>pbmclean</b> does not distinguish between foreground and background; by default, it flips isolated pixels of either color. But you can specify <b>-black</b> or <b>-white</b> to have it flip only pixels of one color.</p>
 <h3>Extended Mode</h3>
<p>In extended mode, <b>pbmclean</b> erases all blobs which don't have the specified minimum number of pixels. A blob is a set of contiguous pixels of the foreground color. The minimum number of pixels is one plus the <b>-minneighbors</b> value. You specify the foreground color with <b>-black</b> and <b>-white</b> (default is black).</p>
<p>For example, if <b>-minneighbors</b> is 2 and the foreground color is black, and the image contains a straight line 4 pixels long, <b>pbmclean</b> erases that -- turns all four pixels white. <b>pbmclean</b> also erases 4 pixels in a square or L-shape.</p>
<p>The default <b>-minneighbors</b> is 4, so a blob must have at least 5 pixels to escape <b>pbmclean</b>'s purge.</p>
<p>Extended mode was new in Netpbm 10.56 (September 2011).</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pbmclean</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-black</b></dt> 
 
<dt><b>-white</b></dt> 
<dd>Flip pixels of the specified color. By default, if you specify neither <b>-black</b> nor <b>-white</b>, <b>pbmclean</b> flips both black and white pixels which do not have sufficient identical neighbors. If you specify <b>-black</b>, <b>pbmclean</b> leaves the white pixels alone and just erases isolated black pixels. Vice versa for <b>-white</b>. You may specify both <b>-black</b> and <b>-white</b> to get the same as the default behavior.  </dd> 
<dt><b>-minneighbors=</b><i>N</i></dt> 
<dd>This determines how many pixels must be in a cluster in order for <b>pbmclean</b> to consider them legitimate and not clean them out of the image. See Description . <p>Before December 2001, <b>pbmclean</b> accepted <b>-</b><i>N</i> instead of <b>-minneighbors</b>. Before Netpbm 10.27 (March 2005), <b>-minneighbors</b> was <b>-minneighbor</b>.</p>  </dd> 
<dt><b>-extended</b></dt> 
<dd><b>pbmclean</b> uses extended, as opposed to basic, isolated pixel detection. <p>This option was new in Netpbm 10.56 (September 2011).</p>    </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pbm</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 1990 by Angus Duggan Copyright (C) 1989 by Jef Poskanzer. Copyright (C) 2001 by Michael Sternberg.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. This software is provided &quot;as is&quot; without express or implied warranty.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pbmclean.html</b></dd>
</dl>
