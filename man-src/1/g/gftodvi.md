---

title: "gftodvi(1)"
name: "gftodvi"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gftodvi/"
description: "gftodvi – make proof sheets from generic font bitmap files"
---

<p>gftodvi – make proof sheets from generic font bitmap files</p> <h2>SYNOPSIS</h2>
<pre><code>gftodvi [-overflow-label-offset=real]
    [-verbose] gf_file[gf]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gftodvi</b> program converts a generic font (<i>gf</i>) bitmap file output by, typically, <b><a href="/docs/linux/man/1-mf/">mf</a></b>(1), to a device independent (DVI) file, which can then be typeset using the same software that has already been written for TeX. The characters in the <i>gf</i> file will appear one per page, with labels, titles, and annotations as specified in Appendix H (Hardcopy Proofs) of <i>The Metafontbook</i>.</p>
<p><b>gftodvi</b> uses other fonts in addition to the main <i>gf</i> file. A `gray' font is used to typeset the pixels that actually make up the character. (We wouldn't want all the pixels to be simply black, since then labels, key points, and other information would be lost.) A `title' font is used for the information at the top of the page. A `label' font is used for the labels on key points of the figure. A `slant' font is used to typeset diagonal lines, which otherwise have to be simulated using horizontal and vertical rules. The default gray, title, and label fonts are <i>gray</i>, <i>cmr8</i>, and <i>cmtt10</i>, respectively; there is no default slant font.</p>
<p>To change the default fonts, you can give <b>special</b> commands in your Metafont source file, or you can change the fonts online. An online dialog ensues if you end the <i>gf_file</i> with a `/'. For example, <br/> gftodvi cmr10.300gf/ <br/> Special font substitution: grayfont black <br/> OK; any more? grayfontarea /home/art/don/ <br/> OK; any more? slantfont /home/fonts/slantimagen6 <br/> OK; any more? &lt;RET&gt; <br/> will use <i>/home/art/don/black</i> as the `gray' font and <i>/home/fonts/slantimagen6</i> as the `slant' font (this name indicates a font for lines with slope 1/6 at the resolution of an Imagen printer).</p>
<p>The <i>gf_file</i> on the command line must include the resolution, but can omit the suffix &quot;gf&quot;. The output dvi file has same base name as <i>gf_file</i>, and it is placed in the current working directory with the <b>dvi</b> suffix replacing <b>gf</b>. For example, the input file <i>/some/directory/cmr10.2602gf</i> would become <i>cmr10.dvi</i>.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<p>The argument to <b>-overflow-label-offset</b> specifies the distance from the right edge of the character bounding box at which the overflow equations (if any) are typeset. The value is given in TeX points. The default is a little over two inches.</p>
<p>By default, <b>gftodvi</b> operates silently. With the <b>-verbose</b> option, a banner and progress report are printed on stdout.</p>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>ENVIRONMENT</h2>
<p>The program looks for <i>gf_file</i> using the environment variables GFFONTS, GLYPHFONTS, and TEXFONTS, in that order. If none are set, it uses the system default. See the Kpathsea manual at https://tug.org/kpathsea for the details of the searching.</p> <h2>FILES</h2>
<dl> 
<dt><i>{gray.tfm,slant.tfm,black.tfm,...}</i></dt> 
<dd>The default fonts.</dd> 
<dt><i>{gray.mf,slant.mf,black.mf,...}</i></dt> 
<dd>The Metafont sources.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tex/">tex</a></b>(1), <b><a href="/docs/linux/man/1-mf/">mf</a></b>(1). <br/> Donald E. Knuth, <i>The Metafontbook</i> (Volume C of <i>Computers &amp; Typesetting</i>). <br/> Donald E. Knuth et al., <i>Metafontware</i>.</p>
<p>Package page on CTAN: https://ctan.org/pkg/gftodvi <br/> Section in the Web2c manual: https://tug.org/texinfohtml/web2c.html#gftodvi-invocation <br/> Typeset source code, including file format descriptions: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>Donald E. Knuth wrote and still maintains the program. It was published as part of the <i>Metafontware</i> technical report. Paul Richards originally ported it to Unix.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
