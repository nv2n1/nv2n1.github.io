---

title: "linkicc(1)"
name: "linkicc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linkicc/"
description: "linkicc – little cms device link generator."
---

<p>linkicc – little cms device link generator.</p> <h2>SYNOPSIS</h2>
<pre><code>linkicc [options] profiles</code></pre><h2>DESCRIPTION</h2>
<p>lcms is a standalone CMM engine, which deals with the color management. It implements a fast transformation between ICC profiles. <b>linkicc</b> is a little cms device link generator.</p>
<p>Links two or more profiles into a single devicelink profile. Colorspaces must be paired except Lab/XYZ, that can be interchanged.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a </b>NUM</dt> 
<dd>Observer adaptation state (abs.col. only), (0..1.0, float value) [defaults to 1.0].</dd> 
<dt><b>-b</b></dt> 
<dd>Black point compensation.</dd> 
<dt><b>-c </b><i>precision</i></dt> 
<dd>Precision (0=LowRes, 1=Normal, 2=Hi-res) [defaults to 1].</dd> 
<dt><b>-d </b><i>description</i></dt> 
<dd>Description text (quotes can be used).</dd> 
<dt><b>-h </b><i>NUM</i></dt> 
<dd>Show summary of options and examples (0=help, 1=Built-in profiles, 2=Examples, 3=Contact information)</dd> 
<dt><b>-k </b><i>inklimit</i></dt> 
<dd>Ink-limiting in % (CMYK only), (0..400.0, float value) [default 400.0].</dd> 
<dt><b>-l</b></dt> 
<dd>Use linearization curves (may affect accuracy).</dd> 
<dt><b>-n </b><i>gridpoints</i></dt> 
<dd>Alternate way to set precision, number of CLUT points.</dd> 
<dt><b>-o </b><i>profile</i></dt> 
<dd>Output devicelink profile [defaults to 'devicelink.icm'].</dd> 
<dt><b>-r </b><i>profileversion</i></dt> 
<dd>Profile version. (CAUTION: may change the profile implementation), (2.0..4.3, float value) [defaults to 4.3].</dd> 
<dt><b>-t </b><i>NUM</i></dt> 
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
<dd>Verbosity level, (0=None, 1=Normal, 2=High, 3=Very High) [defaults to 0].</dd> 
<dt><b>-x</b></dt> 
<dd>Creatively, guess deviceclass of resulting profile.</dd> 
<dt><b>-y </b><i>copyright</i></dt> 
<dd>Copyright notice (quotes can be used) [&quot;No copyright, use freely&quot;].</dd> 
<dt><b>-8</b></dt> 
<dd>Creates 8-bit devicelink.</dd>
</dl> <h2>BUILT-IN PROFILES</h2>
<pre>	*Lab2  -- D50-based v2 CIEL*a*b
	*Lab4  -- D50-based v4 CIEL*a*b
	*Lab   -- D50-based v4 CIEL*a*b
	*XYZ   -- CIE XYZ (PCS)
	*sRGB  -- sRGB color space
	*Gray22 - Monochrome of Gamma 2.2
	*Gray30 - Monochrome of Gamma 3.0
	*null   - Monochrome black for all input
	*Lin2222- CMYK linearization of gamma 2.2 on each channel</pre> <h2>EXAMPLES</h2>
<pre>To create 'devicelink.icm' from a.icc to b.icc:
	linkicc a.icc b.icc
To create 'out.icc' from sRGB to cmyk.icc:
	linkicc -o out.icc *sRGB cmyk.icc
To create a sRGB input profile working in Lab:
	linkicc -x -o sRGBLab.icc *sRGB *Lab
To create a XYZ -&gt; sRGB output profile:
	linkicc -x -o sRGBLab.icc *XYZ *sRGB
To create a abstract profile doing softproof for cmyk.icc:
	linkicc -t1 -x -o softproof.icc *Lab cmyk.icc cmyk.icc *Lab
To create a 'grayer' sRGB input profile:
	linkicc -x -o grayer.icc *sRGB gray.icc gray.icc *Lab
To embed ink limiting into a cmyk output profile:
	linkicc -x -o cmyklimited.icc -k 250 cmyk.icc *Lab
</pre> <h2>NOTES</h2>
<p>For suggestions, comments, bug reports etc. send mail to info@littlecms.com.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jpgicc/">jpgicc</a></b>(1), <b><a href="/docs/linux/man/1-psicc/">psicc</a></b>(1), <b><a href="/docs/linux/man/1-tificc/">tificc</a></b>(1), <b><a href="/docs/linux/man/1-transicc/">transicc</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Shiju p. Nair &lt;shiju.p@gmail.com&gt;, for the Debian project.</p>
