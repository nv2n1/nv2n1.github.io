---

title: "tificc(1)"
name: "tificc"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tificc/"
description: "tificc – little cms ICC profile applier for TIFF."
---

<p>tificc – little cms ICC profile applier for TIFF.</p> <h2>SYNOPSIS</h2>
<pre><code>tificc [options] input.tif output.tif</code></pre><h2>DESCRIPTION</h2>
<p>lcms is a standalone CMM engine, which deals with the color management. It implements a fast transformation between ICC profiles. <b>tificc</b> is a little cms ICC profile applier for TIFF.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Handle channels &gt; 4 as alpha.</dd> 
<dt><b>-b</b></dt> 
<dd>Black point compensation.</dd> 
<dt><b>-c </b><i>NUM</i></dt> 
<dd>Precalculates transform (0=Off, 1=Normal, 2=Hi-res, 3=LoRes) [defaults to 1].</dd> 
<dt><b>-d </b><i>NUM</i></dt> 
<dd>Observer adaptation state (abs.col. only), (0..1.0, float value) [defaults to 0.0].</dd> 
<dt><b>-e</b></dt> 
<dd>Embed destination profile.</dd> 
<dt><b>-g</b></dt> 
<dd>Marks out-of-gamut colors on softproof.</dd> 
<dt><b>-h </b><i>NUM</i></dt> 
<dd>Show summary of options and examples (0=help, 1=Examples, 2=Built-in profiles, 3=Contact information)</dd> 
<dt><b>-i profile</b></dt> 
<dd>Input profile (defaults to sRGB).</dd> 
<dt><b>-k </b><i>inklimit</i></dt> 
<dd>Ink-limiting in % (CMYK only), (0..400.0, float value) [default 400.0].</dd> 
<dt><b>-l profile</b></dt> 
<dd>Transform by device-link profile.</dd> 
<dt><b>-m TODO: check if values outside 0..3 are possible</b></dt> 
<dd>SoftProof intent [defaults to 0].</dd> 
<dt><b>-n</b></dt> 
<dd>Ignore embedded profile on input.</dd> 
<dt><b>-o </b><i>profile</i></dt> 
<dd>Output profile (defaults to sRGB).</dd> 
<dt><b>-p </b><i>profile</i></dt> 
<dd>Soft proof profile.</dd> 
<dt><b>-s </b><i>newprofile</i></dt> 
<dd>Save embedded profile as <i>newprofile</i>.</dd> 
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
<dt><b>-v</b></dt> 
<dd>Verbose.</dd> 
<dt><b>-w </b><i>NUM</i></dt> 
<dd>Output depth (8, 16 or 32). Use 32 for floating-point.</dd>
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
<pre>To color correct from scanner to sRGB:
	tificc -iscanner.icm in.tif out.tif
To convert from monitor1 to monitor2:
	tificc -imon1.icm -omon2.icm in.tif out.tif
To make a CMYK separation:
	tificc -oprinter.icm inrgb.tif outcmyk.tif
To recover sRGB from a CMYK separation:
	tificc -iprinter.icm incmyk.tif outrgb.tif
To convert from CIELab TIFF to sRGB
	tificc -i*Lab in.tif out.tif</pre> <h2>NOTES</h2>
<p>For suggestions, comments, bug reports etc. send mail to info@littlecms.com.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jpgicc/">jpgicc</a></b>(1), <b><a href="/docs/linux/man/1-linkicc/">linkicc</a></b>(1), <b><a href="/docs/linux/man/1-psicc/">psicc</a></b>(1), <b><a href="/docs/linux/man/1-transicc/">transicc</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Shiju p. Nair &lt;shiju.p@gmail.com&gt;, for the Debian project. Modified by Marti Maria to reflect further changes.</p>
