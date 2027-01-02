---
title: "hbpldecode(1)"
name: "hbpldecode"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hbpldecode/"
description: "hbpldecode – Decode a HBPL stream into human readable form."
---

<p>hbpldecode – Decode a HBPL stream into human readable form.</p> <h2>SYNOPSIS</h2>
<pre><code>hbpldecode [options] &lt;hbpl-file</code></pre><h2>DESCRIPTION</h2>
<p><b>hbpldecode</b> decodes a HBPL stream into human readable form. HBPL is Host Based Printer Language.</p>
<p>There are two versions of HBPL in existence.</p>
<p>Version one is an HBPL stream with JBIG2 (?) data. This data is used by the Dell 1250c, Dell C1660w, Epson AcuLaser C1700, Fuji-Xerox cp105b, and similar printers. These printers are unsupported.</p>
<p>Version two is an HBPL stream with JBIG encoded data. This data is used by the Xerox WorkCentre 6015, Fuji Xerox DocuPrint CM205, Dell 1355c, and similar printers. These printers are supported by foo2hbpl2-wrapper et al.</p>
<p>Both versions can be decoded by hbpldecode.</p>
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
<p>Decode an HBPL stream file, version 1.</p>

<pre>$ hbpldecode -h 1250c-mono.prn 
     0:    \033%-12345X@PJL JOB MODE=PRINTER
    1f:    @PJL SET STRINGCODESET=UTF8
    3b:    @PJL COMMENT DATE=06/01/2011
    58:    @PJL COMMENT TIME=13:28:30
    73:    @PJL COMMENT DNAME=empty - Notepad
    96:    @PJL SET JOBATTR=&quot;@LUNA=rick&quot;
    b4:    @PJL SET COPIES=1
    c6:    @PJL SET QTY=1
    d5:    @PJL SET JOBATTR=&quot;@TRCH=OFF&quot;
    f2:    @PJL SET DUPLEX=OFF
   106:    @PJL SET BINDING=LONGEDGE
   120:    @PJL SET RENDERMODE=GRAYSCALE
   13e:    @PJL SET ECONOMODE=OFF
   155:    @PJL SET RET=ON
   165:    @PJL SET JOBATTR=&quot;@IREC=OFF&quot;
   182:    @PJL SET JOBATTR=&quot;@HOAD=I0A00020F&quot;
   1a5:    @PJL SET JOBATTR=&quot;@JOAU=rick&quot;
   1c3:    @PJL SET JOBATTR=&quot;@CNAM=RICK-VB&quot;
   1e4:    @PJL SET IWAMANUALDUP=OFF
   1fe:    @PJL SET IWAJAMRECOVERY=AUTO
   21b:    @PJL SET JOBATTR=&quot;@MSIP=NORMAL&quot;
   23b:    @PJL SET PAPERDIRECTION=SEF
   257:    @PJL SET RESOLUTION=600
   26f:    @PJL SET BITSPERPIXEL=8
   287:    @PJL SET JOBATTR=&quot;@DRDM=RASTER&quot;
   2a7:    @PJL SET JOBATTR=&quot;@TCPR=33&quot;
   2c3:    @PJL SET JOBATTR=&quot;@TUCR=33&quot;
   2df:    @PJL SET JOBATTR=&quot;@TTRC=33&quot;
   2fb:    @PJL SET JOBATTR=&quot;@TSCR=33&quot;
   317:    @PJL SET JOBATTR=&quot;@GCPR=33&quot;
   333:    @PJL SET JOBATTR=&quot;@GUCR=33&quot;
   34f:    @PJL SET JOBATTR=&quot;@GTRC=33&quot;
   36b:    @PJL SET JOBATTR=&quot;@GSCR=33&quot;
   387:    @PJL SET JOBATTR=&quot;@ICPR=34&quot;
   3a3:    @PJL SET JOBATTR=&quot;@IUCR=34&quot;
   3bf:    @PJL SET JOBATTR=&quot;@ITRC=34&quot;
   3db:    @PJL SET JOBATTR=&quot;@ISCR=34&quot;
   3f7:    @PJL SET JOBATTR=&quot;@TDFT=0&quot;
   412:    @PJL SET JOBATTR=&quot;@GDFT=0&quot;
   42d:    @PJL SET JOBATTR=&quot;@IDFT=0&quot;
   448:    @PJL ENTER LANGUAGE=HBPL
   461:    RECTYPE 'A' [0x41]:
   462:         81 a1: 0x0
   465:         82 a2: 0x7
   469:         83 a2: 0x1
   46d:    RECTYPE 'C' [0x43]:
   46e:         91 a1: 0x0
   471:         92 a1: 0x1
   474:         93 a1: 0x1
   477:         94 a1: 0x0
   47a:         95 c2: 0x0
   480:         96 a1: 0x0
   483:         97 c3: 0x0
   489:         98 a1: 0x0
   48c:         99 a4: 1 [PAGECNT]
   492:         9a c4: 5104x6600 [WxH]
   49c:         9b a1: 0x0
   49f:         9c a1: 0x1
   4a2:         9d a1: 0x9
   4a5:         9e a1: 0x2
   4a8:         9f a1: 0x5
   4ab:         a0 a1: 0x8
   4ae:         a1 a1: 0x0
   4b1:         a2 c4: 5104x6600 [WxH]
   4bb:    RECTYPE 'Q' [0x51]:
   4bc:    RECTYPE 'R' [0x52]:
   4bd:         a3 a1: 0x0
   4c0:         a4 a2: 6457 (0x1939) bytes of data...
  1dfe:    RECTYPE 'S' [0x53]:
  1dff:    RECTYPE 'D' [0x44]:
  1e00:    RECTYPE 'B' [0x42]:
  1dff:    \033%-12345X@PJL EOJ
</pre><p>Decode an HBPL stream file, version 2.</p>
<pre>$ hbpldecode -h 6015c-color.prn
     0:     33%-12345X@PJL JOB NAME=PRINTER
    20:    @PJL SET JOBATTR=&quot;HOST:dual.rkkda.org&quot;
    48:    @PJL SET JOBATTR=&quot;USER:rick&quot;
    66:    @PJL SET JOBATTR=&quot;DOCU:(stdin)&quot;
    87:    @PJL SET JOBATTR=&quot;OWNR:rick&quot;
    a5:    @PJL SET DUPLEX=OFF
    ba:    @PJL SET MEDIASOURCE=0
    d2:    @PJL SET RENDERMODE=COLOR
    ed:    @PJL SET RESOLUTION=600
   106:    @PJL SET BITSPERPIXEL=2
   11f:    @PJL SET COPIES=1
   132:    @PJL ENTER LANGUAGE=HBPL
   14c:    RECTYPE JP [Job Parameters]
00000000: 1b 4a 50 04 01 00 00 01  00 00 00 00 00 00 00 00  .JP..... ........
00000010: b0 bd ac 43 00 f0 cf 08  f4 9f ac 43 59 ba a0 43  ...C.... ...CY..C
00000020: f4 9f ac 43 00 e0 cd 08  9c ba a0 43 00 f0 cf 08  ...C.... ...C....
00000030: 00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ........ ........
   18c:    RECTYPE PS [Page Start]
00000000: 1b 50 53 3c 00 14 00 00  06 19 00 00 00 78 f4 01  .PS&lt;.... .....x..
00000010: 90 03 00 00 04 01 01 00  58 02 e0 00 00 00 e0 00  ........ X.......
00000020: 00 00 e0 00 00 00 f0 00  00 00 00 00 00 00 00 00  ........ ........
00000030: 00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ........ ........
                w,h=5120x6406 res=600 color=1
                mediatype=Plain(1) papersize=Letter(4)
   1cc:    Cyan BIH:
                DL = 0, D = 0, P = 1, - = 0, XY = 10240 x 6406
                L0 = 128, MX = 0, MY = 0
                Order   = 0 
                Options = 64  LRLTWO
                51 stripes, 0 layers, 1 planes
                ...cyan data skipped...
   2ac:    Magenta BIH:
                DL = 0, D = 0, P = 1, - = 0, XY = 10240 x 6406
                L0 = 128, MX = 0, MY = 0
                Order   = 0 
                Options = 64  LRLTWO
                51 stripes, 0 layers, 1 planes
                ...magenta data skipped...
   38c:    Yellow BIH:
                DL = 0, D = 0, P = 1, - = 0, XY = 10240 x 6406
                L0 = 128, MX = 0, MY = 0
                Order   = 0 
                Options = 64  LRLTWO
                51 stripes, 0 layers, 1 planes
                ...yellow data skipped...
   46c:    Black BIH:
                DL = 0, D = 0, P = 1, - = 0, XY = 10240 x 6406
                L0 = 128, MX = 0, MY = 0
                Order   = 0 
                Options = 64  LRLTWO
                51 stripes, 0 layers, 1 planes
                ...black data skipped...
   55c:    RECTYPE PE [Page End]
00000000: 1b 50 45 3c 00 00 00 00  77 00 00 00 7c 00 00 00  .PE&lt;.... w...|...
00000010: 08 e0 cd 08 00 00 00 00  9c 55 ac bf f4 9f ac 43  ........ .U.....C
00000020: e0 a3 ac 43 00 00 00 00  19 00 00 00 75 9e 99 43  ...C.... ....u..C
00000030: 00 21 99 43 00 00 00 00  01 00 00 00 9a 0e 99 43  .!.C.... .......C
   59c:    \033%-12345X@PJL EOJ
</pre>
 <h2>FILES</h2>
<p><b>/usr/bin/hbpldecode</b></p> <h2>SEE ALSO</h2>
<p><b>foo2hbpl2-wrapper</b>(1), <b>foo2hbpl2</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> Peter Korf &lt;peter@niendo.de&gt; <br/> http://foo2hbpl.rkkda.com/</p>
