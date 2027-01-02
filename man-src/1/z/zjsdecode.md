---
title: "zjsdecode(1)"
name: "zjsdecode"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zjsdecode/"
description: "zjsdecode – Decode a ZjStream into human readable form."
---

<p>zjsdecode – Decode a ZjStream into human readable form.</p> <h2>SYNOPSIS</h2>
<pre><code>zjsdecode [options] &lt;zjs-file</code></pre><h2>DESCRIPTION</h2>
<p><b>zjsdecode</b> decodes a ZjStream into human readable form.</p>
<p>A ZjStream is the printer language used by some Minolta/QMS and HP printers, such as the 2300DL and LJ-1000.</p>
<p>More information on Zenographics ZjStream can be found at:</p>

<p>http://ddk.zeno.com</p>
 <h2>COMMAND LINE OPTIONS</h2>
<p>These are the options that can appear on the command line.</p>
<dl> 
<dt><b>-d </b><i>basename</i></dt> 
<dd>Basename of .pbm file for saving decompressed planes.</dd> 
<dt><b>-r </b><i>basename</i></dt> 
<dd>Basename of .jbg file for saving raw planes</dd> 
<dt><b>-h</b></dt> 
<dd>Print hex file offsets.</dd> 
<dt><b>-o</b></dt> 
<dd>Print file offsets.</dd> 
<dt><b>-p</b></dt> 
<dd>Don't do 4 byte padding</dd> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Set Debug level [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Decode an ZjStream file created by foo2zjs.</p>

<pre>$ zjsdecode &lt; testpage.zm
ZJT_START_DOC, 3 items
        ZJI_PAGECOUNT, 0 (0x0)
        ZJI_DMDUPLEX, 1 (0x1)
        ZJI_QUANTITY, 1 (0x1)
ZJT_START_PAGE, 17 items
        ZJI_0x17, 0 (0x0)
        ZJI_0x16, 1 (0x1)
        ZJI_VIDEO_X, 10200 (0x27d8)
        ZJI_VIDEO_Y, 6600 (0x19c8)
        ZJI_VIDEO_BPP, 1 (0x1)
        ZJI_RASTER_X, 10200 (0x27d8)
        ZJI_RASTER_Y, 6600 (0x19c8)
        ZJI_OFFSET_X, 0 (0x0)
        ZJI_OFFSET_Y, 0 (0x0)
        ZJI_NBIE, 1 (0x1)
        ZJI_RESOLUTION_X, 1200 (0x4b0)
        ZJI_RESOLUTION_Y, 600 (0x258)
        ZJI_DMDEFAULTSOURCE, 7 (0x7)
        ZJI_DMCOPIES, 1 (0x1)
        ZJI_DMPAPER, 1 (0x1)
        ZJI_DMMEDIATYPE, 1 (0x1)
        ZJI_MINOLTA_PAGE_NUMBER, 1 (0x1)
ZJT_JBIG_BIH, 0 items
        Data: 20 bytes
                DL = 0, D = 0, P = 1, - = 0, XY = 10200 x 6600
                L0 = 128, MX = 16, MY = 0
                Order   = 3  ILEAVE SMID
                Options = 92  LRLTWO TPDON TPBON DPON
                52 stripes, 0 layers, 1 planes
ZJT_JBIG_BID, 0 items
        Data: 65536 bytes
ZJT_JBIG_BID, 0 items
        Data: 29120 bytes
ZJT_END_JBIG, 0 items
ZJT_END_PAGE, 0 items
ZJT_END_DOC, 0 items
</pre>
 <h2>FILES</h2>
<p><b>/usr/bin/zjsdecode</b></p> <h2>SEE ALSO</h2>
<p><b>foo2zjs-wrapper</b>(1), <b>foo2zjs</b>(1), <b>jbg2pbm</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2zjs.rkkda.com/</p>
