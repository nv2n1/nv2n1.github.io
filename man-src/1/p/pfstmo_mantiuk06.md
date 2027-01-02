---
title: "pfstmo_mantiuk06(1)"
name: "pfstmo_mantiuk06"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfstmo_mantiuk06/"
description: "pfstmo_mantiuk06 – Tone mapping in the contrast domain"
---

<p>pfstmo_mantiuk06 – Tone mapping in the contrast domain</p> <h2>SYNOPSIS</h2>
<pre><code>pfstmo_mantiuk06 [--factor &lt;val&gt;] [--equalize-contrast &lt;val&gt;] [--saturation &lt;val&gt;] [--verbose] [--quiet] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>This command implements two tone mapping operators: <i>contrast</i> <i>mapping</i> and <i>contrast equalization</i>. Both operators can produce very sharp images (sometimes non-photorealistic) while minimizing contrast reversal (halo artifacts). More information on these operators can be found in:</p>
<dl> 
 
<dd>Rafal Mantiuk, Karol Myszkowski, Hans-Peter Seidel.</dd> 
 
<dd>A Perceptual Framework for Contrast Processing of High Dynamic Range Images</dd> 
 
<dd>In: ACM Transactions on Applied Perception 3 (3), pp. 286-308, 2006.</dd> 
 
<dd>http://www.mpi-inf.mpg.de/~mantiuk/contrast_domain/</dd>
</dl>
<p>This version contains several performance improvements made by Ed Brambley.</p>
<p>If you find this TMO useful in your research project, please cite the paper above.</p>
<p>The result of this TMO requires gamma correction.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--<b>equalize-contrast</b> &lt;val&gt;, -<b>e</b> &lt;val&gt;</dt> 
<dd>Use the <i>contrast equalization</i> algorithm. If this option is not specified, the <i>contrast mapping</i> algorithm will be used. The <i>contrast equalization</i> algorithm requires scaling parameter that controls the amount sharpenning, which can range from 0.1 (very sharp) to 1 (less sharp).</dd>
<dd><i>contrast equalization</i> results in very sharp, but also less natural images. <i>contrast equalization</i> may also enhance noise in low-quality images.</dd></dl>
<dl> 
<dt>--<b>factor</b> &lt;val&gt;, -<b>f</b> &lt;val&gt;</dt> 
<dd>Contrast scaling factor (values 0-1) determines how much contrast magnitudes should be reduced. This option cannot be used with <i>equalize-contrast</i>. The lower value results in a sharper image. Default value: 0.3</dd> 
<dt>--<b>saturation</b> &lt;val&gt;, -<b>s</b> &lt;val&gt;</dt> 
<dd>Saturation correction (values 0-2). The lower value results in stronger desaturation. Default value: 0.8</dd> 
<dt>--<b>verbose</b>, -<b>v</b></dt> 
<dd>Print additional information during program execution.</dd> 
<dt>--<b>quiet</b>, -<b>q</b></dt> 
<dd>Do not display progress report.</dd> 
<dt>--<b>help</b>, -<b>h</b></dt> 
<dd>Print list of commandline options.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfstmo_mantiuk06 -f 0.5 | pfsgamma -g 2.2 | pfsout memorial.png</dt> 

<dd>Tone map an image using contrast mapping and save it in the PNG format.</dd></dl>
<dl> 
<dt>pfsin memorial.hdr | pfstmo_mantiuk06 -e 0.5 | pfsgamma -g 2.2 | pfsout memorial.png</dt> 

<dd>The same as above, but use the contrast equalization algorithm.</dd></dl>
<dl> 
<dt>pfsin memorial.hdr | pfstmo_mantiuk06 -f 0.5 -s 1 | pfsview</dt> 

<dd>For optimal results you can output the result to pfsview and manually adjust the dynamic range window. Then save the image in pfsview by selecting 'Save image...' from the 'Frame' menu or pressing 's'.</dd></dl>
<dl> 
<dt>pfsin bridge.jpg --linear | pfsclamp --min 0.007 | pfstmo_mantiuk06 | pfsview</dt> 

<dd>Enhance the low-dynamic range image 'bridge' and view the result. pfsclamp command reduces noise for low code values.</dd></dl> <h2>SEE ALSO</h2>
<p><b>pfsgamma</b>(1) <b>pfsclamp</b>(1) <b>pfsin</b>(1) <b>pfsout</b>(1) <b>pfsview</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to the pfstools discussion group (http://groups.google.com/group/pfstools).</p>
