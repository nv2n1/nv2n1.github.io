---

title: "transicc(1)"
name: "transicc"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transicc/"
description: "transicc – little cms ColorSpace conversion calculator."
---

<p>transicc – little cms ColorSpace conversion calculator.</p> <h2>SYNOPSIS</h2>
<pre><code>transicc [options] [CGATSINPUT] [CGATSOUTPUT]</code></pre><h2>DESCRIPTION</h2>
<p>lcms is a standalone CMM engine, which deals with the color management. It implements a fast transformation between ICC profiles. <b>transicc</b> is a lcms ColorSpace conversion calculator.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Black point compensation.</dd> 
<dt><b>-c </b><i>NUM</i></dt> 
<dd>Precalculates transform (0=Off, 1=Normal, 2=Hi-res, 3=LoRes) [defaults to 1].</dd> 
<dt><b>-d </b><i>NUM</i></dt> 
<dd>Observer adaptation state (abs.col. only), (0..1.0, float value) [defaults to 0.0].</dd> 
<dt><b>-e</b></dt> 
<dd>Encoded representation of numbers is not float (Option <b>-w</b>=use 16 bits, Option <b>-x</b>=hexadecimal).</dd> 
<dt><b>-g</b></dt> 
<dd>Marks out-of-gamut colors on softproof.</dd> 
<dt><b>-i </b><i>profile</i></dt> 
<dd>Input profile (defaults to sRGB).</dd> 
<dt><b>-l</b></dt> 
<dd>Transform by device-link profile.</dd> 
<dt><b>-m </b><i>NUM</i></dt> 
<dd>SoftProof intent (0,1,2,3) [defaults to 0].</dd> 
<dt><b>-n</b></dt> 
<dd>Terse output, intended for pipe usage.</dd> 
<dt><b>-o </b><i>profile</i></dt> 
<dd>Output profile (defaults to sRGB).</dd> 
<dt><b>-q</b></dt> 
<dd>Quantize CGATS to 8 bits.</dd> 
<dt><b>-s</b></dt> 
<dd>Bounded mode.</dd> 
<dt><b>-t NUM</b></dt> 
<dd>Rendering intent</dd>
</dl> <pre>0=Perceptual [default]
1=Relative colorimetric
2=Saturation
3=Absolute colorimetric
10=Perceptual preserving black ink
11=Relative colorimetric preserving black ink
12=Saturation preserving black ink
13=Perceptual preserving black plane
14=Relative colorimetric preserving black plane
15=Saturation preserving black plane</pre> 
<dl> 
<dt><b>-v </b><i>verbosity</i></dt> 
<dd>Verbosity level, (0=None, 1=Normal, 2=High, 3=Very High) [defaults to 1].</dd> 
<dt><b>-w</b></dt> 
<dd>Use 16 bits.</dd> 
<dt><b>-x</b></dt> 
<dd>Hexadecimal.</dd> 
<dt>You can use '*Lab' and '*xyz' as built-in profiles.</dt> 

</dl> <h2>NOTES</h2>
<p>For suggestions, comments, bug reports etc. send mail to info@littlecms.com.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jpgicc/">jpgicc</a></b>(1), <b><a href="/docs/linux/man/1-linkicc/">linkicc</a></b>(1), <b><a href="/docs/linux/man/1-psicc/">psicc</a></b>(1), <b><a href="/docs/linux/man/1-tificc/">tificc</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Shiju p. Nair &lt;shiju.p@gmail.com&gt;, for the Debian project.</p>
