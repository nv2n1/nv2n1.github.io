---
title: "ddstdecode(1)"
name: "ddstdecode"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddstdecode/"
description: "ddstdecode – Decode a Ricoh DDST stream into human readable form."
---

<p>ddstdecode – Decode a Ricoh DDST stream into human readable form.</p> <h2>SYNOPSIS</h2>
<pre><code>ddstdecode [options] &lt;ddst-file</code></pre><h2>DESCRIPTION</h2>
<p><b>ddstdecode</b> decodes a Ricoh DDST stream into human readable form.</p>
<p>A Ricoh DDST stream is the printer language used by some Ricoh printers. From what I can tell, it is <a href="/docs/linux/man/1-pbmtojbg/">pbmtojbg</a>(1) wrapped with some PJL.</p>
 <h2>COMMAND LINE OPTIONS</h2>
<p>These are the options that can appear on the command line.</p>
<dl> 
<dt><b>-d </b><i>basename</i></dt> 
<dd>Basename of .pbm file for saving decompressed planes.</dd> 
<dt><b>-h</b></dt> 
<dd>Print hex file offsets.</dd> 
<dt><b>-o</b></dt> 
<dd>Print file offsets.</dd> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Set Debug level [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Decode an Ricoh DDST stream file created by a Ricoh SP112.</p>

<pre>$ ddstdecode -h ~/testpage-ricoh-sp112.prn
     0:  33%-12345X@PJL
     f: @PJL SET TIMESTAMP=2017/03/16 16:53:16
    37: @PJL SET FILENAME=testpage.pdf
    57: @PJL SET COMPRESS=JBIG
    6f: @PJL SET USERNAME=rick
    87: @PJL SET COVER=OFF
    9b: @PJL SET HOLD=OFF
    ae: @PJL SET PAGESTATUS=START
    c9: @PJL SET COPIES=1
    dc: @PJL SET MEDIASOURCE=TRAY1
    f8: @PJL SET MEDIATYPE=PLAINRECYCLE
   119: @PJL SET PAPER=LETTER
   130: @PJL SET PAPERWIDTH=5100
   14a: @PJL SET PAPERLENGTH=6600
   165: @PJL SET RESOLUTION=600
   17e: @PJL SET IMAGELEN=60604
   197: DDST_JBIG_DATA_BEGIN 60604 bytes
                DL = 0, D = 0, P = 1, - = 0, XY = 5100 x 6600
                L0 = 128, MX = 0, MY = 0
                Order   = 3  ILEAVE SMID
                Options = 72  LRLTWO TPBON
                52 stripes, 0 layers, 1 planes
  ee53: DDST_JBIG_DATA_END
  ee53: @PJL SET DOTCOUNT=1765571
  ee6e: @PJL SET PAGESTATUS=END
  ee87: @PJL EOJ
  ee91:  33%-12345X
</pre>
 <h2>FILES</h2>
<p><b>/usr/bin/ddstdecode</b></p> <h2>SEE ALSO</h2>
<p><b>foo2ddst-wrapper</b>(1), <b>foo2ddst</b>(1), <b><a href="/docs/linux/man/1-pbmtojbg/">pbmtojbg</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2xqx.rkkda.com/</p>
