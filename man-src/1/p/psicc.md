---

title: "psicc(1)"
name: "psicc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psicc/"
description: "psicc – little cms PostScript converter."
---

<p>psicc – little cms PostScript converter.</p> <h2>SYNOPSIS</h2>
<pre><code>psicc [options]</code></pre><h2>DESCRIPTION</h2>
<p>lcms is a standalone CMM engine, which deals with the color management. It implements a fast transformation between ICC profiles. <b>psicc</b> is a little cms PostScript converter.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Black point compensation (CRD only).</dd> 
<dt><b>-c </b><i>precision</i></dt> 
<dd>Precision (0=LowRes, 1=Normal, 2=Hi-res) (CRD only) [defaults to 1].</dd> 
<dt><b>-i </b><i>profile</i></dt> 
<dd>Input profile: Generates Color Space Array (CSA).</dd> 
<dt><b>-n </b><i>gridpoints</i></dt> 
<dd>Alternate way to set precision, number of CLUT points (CRD only).</dd> 
<dt><b>-o </b><i>profile</i></dt> 
<dd>Output profile: Generates Color Rendering Dictionary(CRD).</dd> 
<dt><b>-t </b><i>intent</i></dt> 
<dd>Intent (0=Perceptual, 1=Colorimetric, 2=Saturation, 3=Absolute) [defaults to 0].</dd> 
<dt><b>-u</b></dt> 
<dd>Do NOT generate resource name on CRD.</dd>
</dl> <h2>NOTES</h2>
<p>For suggestions, comments, bug reports etc. send mail to info@littlecms.com.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jpgicc/">jpgicc</a></b>(1), <b><a href="/docs/linux/man/1-linkicc/">linkicc</a></b>(1), <b><a href="/docs/linux/man/1-tificc/">tificc</a></b>(1), <b><a href="/docs/linux/man/1-transicc/">transicc</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Shiju p. Nair &lt;shiju.p@gmail.com&gt;, for the Debian project.</p>
