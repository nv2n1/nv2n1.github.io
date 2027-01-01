---
title: "brooktree(4)"
name: "brooktree"
section: "4"
letter: "b"
url: "/docs/linux/man/4-brooktree/"
description: "bktr – Brooktree Bt848/849/878/879 and Pinnacle PCTV video capture driver"
---

<p><code>bktr</code> – Brooktree Bt848/849/878/879 and Pinnacle PCTV video capture driver</p> <h2>SYNOPSIS</h2>
<p>device bktr</p><p>device iicbus device iicbb device smbus</p><h2>DESCRIPTION</h2>
<p>The <code>bktr</code> driver provides support for PCI <i>video</i> capture and <i>VBI</i> capture on low cost, high performance boards. The driver is based on the Matrox Meteor driver and uses the same API. The <code>bktr</code> driver should support most video cards based on the <i>Brooktree Bt848/849/878/879 Video Capture Chip</i>. Also supported are most <i>Pinnacle PCTV</i> video cards. Furthermore, the driver supports <i>FM Radio</i> if the tuner supports it.</p>
<p>The driver currently supports the following features:</p> <pre>PCI to PCI dma transfer
clipping
yuv
rgb16
rgb24
rgb32</pre> <p>On the supported cards, tuners and other components are interconnected with an I2C bus. The Brooktree848 chips act as a master device on the bus to control them. Therefore, iicbus(4), iicbb(4) and smbus(4) controller declarations are mandatory to activate <code>bktr</code> support.</p>
<p>The following kernel parameters may be used to further configure the driver:</p>
<p><i>options BROOKTREE_ALLOC_PAGES=xxx</i> specifies the number of contiguous pages to allocate when successfully probed. The default number of pages allocated by the kernel is 216. This means that there are (216*4096) bytes available for use.</p> <pre><code>options BROOKTREE_SYSTEM_DEFAULT=BROOKTREE_PAL</code>
<code>options BROOKTREE_SYSTEM_DEFAULT=BROOKTREE_NTSC</code></pre><p>One of these options can be used to set the default video format for the driver. This fixed random hangs and lockups with the VideoLogic Captivator PCI card.</p><p>The following sysctls may be used to further configure the driver:</p>
<p><i>sysctl hw.bt848.card=nnnn</i> This can be used to override the card make which was detected at boot time. ‘<code>nnnn</code>’ is set to an integer from 1 to 23 taken from the following table:</p>

<dl> 
<dt>MIRO</dt> 
<dd>1</dd> 
<dt>HAUPPAUGE</dt> 
<dd>2</dd> 
<dt>STB</dt> 
<dd>3</dd> 
<dt>INTEL</dt> 
<dd>4</dd> 
<dt>IMS_TURBO</dt> 
<dd>5</dd> 
<dt>AVER_MEDIA</dt> 
<dd>6</dd> 
<dt>OSPREY</dt> 
<dd>7</dd> 
<dt>NEC_PK</dt> 
<dd>8</dd> 
<dt>IO_GV</dt> 
<dd>9</dd> 
<dt>FLYVIDEO</dt> 
<dd>10</dd> 
<dt>ZOLTRIX</dt> 
<dd>11</dd> 
<dt>KISS</dt> 
<dd>12</dd> 
<dt>VIDEO_HIGHWAY_XTREME</dt> 
<dd>13</dd> 
<dt>ASKEY_DYNALINK_MAGIC_TVIEW</dt> 
<dd>14</dd> 
<dt>LEADTEK</dt> 
<dd>15</dd> 
<dt>TERRATVPLUS</dt> 
<dd>16</dd> 
<dt>IO_BCTV3</dt> 
<dd>17</dd> 
<dt>AOPEN_VA1000</dt> 
<dd>18</dd> 
<dt>PINNACLE_PCTV_RAVE</dt> 
<dd>19</dd> 
<dt>PIXELVIEW_PLAYTV_PAK</dt> 
<dd>20</dd> 
<dt>TERRATVALUE</dt> 
<dd>21</dd> 
<dt>PIXELVIEW_PLAYTV_PRO_REV_4C</dt> 
<dd>22</dd> 
<dt>Bt848_MAX</dt> 
<dd>23</dd>
</dl>
<p><i>sysctl hw.bt848.tuner=nnnn</i> This can be used to override the tuner make which was detected at boot time. ‘<code>nnnn</code>’ is set to an integer from 0 to 16 taken from the following table:</p>

<dl> 
<dt>NO_TUNER</dt> 
<dd>0</dd> 
<dt>TEMIC_NTSC</dt> 
<dd>1</dd> 
<dt>TEMIC_PAL</dt> 
<dd>2</dd> 
<dt>TEMIC_SECAM</dt> 
<dd>3</dd> 
<dt>PHILIPS_NTSC</dt> 
<dd>4</dd> 
<dt>PHILIPS_PAL</dt> 
<dd>5</dd> 
<dt>PHILIPS_SECAM</dt> 
<dd>6</dd> 
<dt>TEMIC_PALI</dt> 
<dd>7</dd> 
<dt>PHILIPS_PALI</dt> 
<dd>8</dd> 
<dt>PHILIPS_FR1236_NTSC</dt> 
<dd>9 /* These have FM Radio support */</dd> 
<dt>PHILIPS_FR1216_PAL</dt> 
<dd>10 /* These have FM Radio support */</dd> 
<dt>PHILIPS_FR1236_SECAM</dt> 
<dd>11 /* These have FM Radio support */</dd> 
<dt>ALPS_TSCH5</dt> 
<dd>12</dd> 
<dt>ALPS_TSBH1</dt> 
<dd>13</dd> 
<dt>MT2032</dt> 
<dd>14</dd> 
<dt>LG_TPI8PSB12P_PAL</dt> 
<dd>15</dd> 
<dt>Bt848_MAX</dt> 
<dd>16</dd>
</dl> <h2>HARDWARE</h2>
<p>The <code>bktr</code> driver supports video capture cards based on the Brooktree Bt848/849/878/879 chips, as well as Pinnacle PCTV cards, including:</p>

<ul> <li>AOpen VA1000</li> <li>AVerMedia AVerTV Studio</li> <li>AVerMedia TF/FM-98</li> <li>ATI TV Wonder VE</li> <li>Hauppauge WinCast/TV</li> <li>Hauppauge WinTV-Go-FM</li> <li>Hauppauge WinTV-pci</li> <li>Hauppauge WinTV-radio</li> <li>Intel Smart Video Recorder III</li> <li>KWORLD PCI TV Tuner</li> <li>Miro PC TV</li> <li>Pinnacle PCTV Pro</li> <li>Pinnacle PCTV Rave</li> <li>PixelView PlayTV PAK</li> <li>PixelView PlayTV Pro (rev 4C, 9D)</li> <li>SIGMA TV II</li> <li>STB TV PCI Television Tuner</li> <li>Super TV Tuner</li> <li>TerraTec TValue</li> <li>V-Stream XPERT TV-PVR 878</li> <li>Video Highway XTreme</li> <li>VideoLogic Captivator PCI</li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/usr/ports/multimedia/fxtv</dt> 
<dd>A TV and Camera display program utilizing the bktr driver - requires that <i>The X Window System</i> and <i>The Ports Collection</i> also be installed.</dd> 
<dt>/usr/ports/audio/xmradio</dt> 
<dd>An FM Radio Tuner for cards which have an FM Radio tuner fitted - requires that <i>The X Window System</i> and <i>The Ports Collection</i> also be installed. It also requires <i>Motif</i> or the <i>lesstif</i> port.</dd>
</dl> <h2>SEE ALSO</h2>
<p>meteor(4)</p> <h2>HISTORY</h2>
<p>The <code>bktr</code> driver first appeared in FreeBSD 2.2.</p> <h2>AUTHORS</h2>
<p>This driver is based on the work of Jim Lowe &lt;<a href="mailto:james@miller.cs.uwm.edu">james@miller.cs.uwm.edu</a>&gt;, Mark Tinguely &lt;<a href="mailto:tinguely@plains.nodak.edu">tinguely@plains.nodak.edu</a>&gt;, Amancio Hasty &lt;<a href="mailto:hasty@star-gate.com">hasty@star-gate.com</a>&gt;, Roger Hardiman &lt;<a href="mailto:roger@FreeBSD.org">roger@FreeBSD.org</a>&gt; and a bunch of other people. Support for Pinnacle PCTV Rave cards was added by Branko Lankester &lt;<a href="mailto:branko@euro.net">branko@euro.net</a>&gt;.</p>
