---

title: "yuvycsnoise(1)"
name: "yuvycsnoise"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yuvycsnoise/"
description: "yuvycsnoise – Noise filter specialized for NTSC Y/C separation noise"
---

<p>yuvycsnoise – Noise filter specialized for NTSC Y/C separation noise</p>
 <h2>SYNOPSIS</h2>
<pre><code>yuvycsnoise [-t] [-m t|b|i|c] [-S MIN] [-T ERRT[,MAXT]] [-B ERRB[,MAXB]] [-I ERRI[,MAXI]] [-C ERRC[,MAXC]]</code></pre><h2>DESCRIPTION</h2>
<p>If video capture hardware has only a poor Y/C separator, at vertical stripe (especially red/blue), noises appear which seem checker flag and bright/dark invert per 1 frame. <b>yuvycsnoise</b> reduces noises of this type.</p>
 <h2>OPTIONS</h2>
<p><b>yuvycsnoise</b> accepts the following options:</p>
<dl> 
<dt><b>-t</b></dt> 
<dd>test. Instead of noise reduction, noises will be marked as black pixel.</dd> 
<dt><b>-m</b><i> METHOD</i></dt> 
<dd>(default: <b>tbic</b>). <br/> Select method. <i>METHOD</i> is string in which each character mean method. <br/> <b>t</b>: 'triframe' method of luma noise reduction. <br/> <b>b</b>: 'biframe' method of luma noise reduction. <br/> <b>i</b>: 'infield' method of luma noise reduction. <br/> <b>c</b>: chroma noise reduction. use 3 frames as 'triframe'.</dd> 
<dt><b>-S</b><i> MIN</i></dt> 
<dd>(default: 4). <br/> Set minimum threshold of luma/chroma difference which is treated as noise.</dd> 
<dt><b>-T</b><i> ERRT</i><b>[,</b><i>MAXT]</i></dt> 
<dd>(default: 32,255).</dd> 
<dt><b>-B</b><i> ERRB</i><b>[,</b><i>MAXB]</i></dt> 
<dd>(default: 32,255).</dd> 
<dt><b>-I</b><i> ERRI</i><b>[,</b><i>MAXI]</i></dt> 
<dd>(default: 16,255).</dd> 
<dt><b>-C</b><i> ERRC</i><b>[,</b><i>MAXC]</i></dt> 
<dd>(default: 12,255). <br/> Set threshold of luma/chroma difference of each methods. <i>ERRx</i> is maximum error of luma/chroma of pixels around target pixel, which should be same if target contain noise. <i>MAXx</i> is maximum threshold of luma/chroma difference of target pixel from luma/chroma after noise reduced.  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>yuvycsnoise</b> was written by Kawamata/Hitoshi. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net/</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1)</p>
