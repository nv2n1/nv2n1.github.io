---
title: "lavadecode(1)"
name: "lavadecode"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lavadecode/"
description: "lavadecode – Decode a LAVAFLOW stream into human readable form."
---

<p>lavadecode – Decode a LAVAFLOW stream into human readable form.</p> <h2>SYNOPSIS</h2>
<pre><code>lavadecode [options] &lt;lavaflow-file</code></pre><h2>DESCRIPTION</h2>
<p><b>lavadecode</b> decodes a LAVAFLOW stream into human readable form.</p>
<p>A LAVAFLOW stream is the printer language used by some Konica Minolta printers, such as the KM magicolor 2530 DL.</p>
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
<p>Decode an LAVAFLOW stream file created by foo2lava.</p>

<pre>$ lavadecode -h &lt; testpage.prn
     0: \033%-12345X@PJL JOB NAME=&quot;stdin&quot;
    1f: \033%-12345X@PJL JOB USERNAME=&quot;&quot;
    3d: \033%-12345X@PJL JOB TIMESTAMP=&quot;07/20/2007&quot;
    66: \033%-12345X@PJL JOB OSINFO=&quot;Linux/2.6.20-1.2316.fc5&quot;
    99: \033%-12345X@PJL ENTER LANGUAGE=LAVAFLOW
    bf: \033E                  RESET
    c1: \033&amp;l0S               DUPLEX: [off]
    c6: \033&amp;l0G
    cb: \033&amp;u1200D            X RESOLUTION: [1200]
    d3: \033&amp;l1X               COPIES: [1]
    d8: \033&amp;x1X               TRANSMIT ONCE COPIES: [1]
    dd: \033&amp;l0O               ORIENTATION: [port]
    e2: \033*r1U               NBIE: [1]
    e7: \033*g8W               BW/COLOR: [8]
                                fmt=2 np=1
                                BLACK:  X=1200, Y=600, unk=0, #=4(2)
    f4: \033*b1234M            COMPRESSION: [1234] (JBIG)
    fc: \033&amp;l2A               PAGE SIZE: [letter]
   101: \033&amp;l255H             PAPER SOURCE: [auto]
   108: \033&amp;l0M               MEDIA TYPE: [plain]
   10d: \033&amp;l0E               TOP MARGIN: [0]
   112: \033*r9792S            X RASTER: [9792,0x2640]
   11a: \033*r6400T            Y RASTER: [6400,0x1900]
   122: \033&amp;l0U
   127: \033&amp;l0Z
   12c: \033*p200X             X OFFSET: [200]
   133: \033*p200Y             Y OFFSET: [200]
   13a: \033*r1A               [Page 1]
   13f: \033*b20V              [black]
                                DL = 0, D = 0, P = 1, - = 0, XY = 9792 x 6400
                                L0 = 128, MX = 0, MY = 0
                                Order   = 3  ILEAVE SMID
                                Options = 92  LRLTWO TPDON TPBON DPON
                                50 stripes, 0 layers, 1 planes
   159: \033*b65536V           JBIG data (first) [65536,0x10000]
                         ff 02 c2 79 54 3e be e1 a0 de 08 9a b1 d2 c2 59
                        ... ae 88 ef a7 c7 96 d3 96 a6 d7 2c 06 38 75 22 44
 10162: \033*b26432W           JBIG data (end) [26432,0x6740]
                         0e 89 66 ce 01 41 41 41 41 41 41 41 41 41 41 41
                        ... 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
 168ab: \033*x3887138K         BLACK DOTS: [3887138]
 168b6: \033*x58781662W        BLACK WHITEDOTS: [58781662]
 168c2: \033*rC                END PAGE
 168c6: \033&amp;l0H               PAPER SOURCE: [eject]
 168cb: \033E                  RESET
 168cd: \033%-12345X
</pre>
 <h2>FILES</h2>
<p><b>/usr/bin/lavadecode</b></p> <h2>SEE ALSO</h2>
<p><b>foo2lava-wrapper</b>(1), <b>foo2lava</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2lava.rkkda.com/</p>
