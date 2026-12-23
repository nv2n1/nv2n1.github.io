---

title: "dt2dv(1)"
name: "dt2dv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dt2dv/"
description: "dt2dv – convert a DTL text representation of a TeX DVI file to a binary DVI file"
---

<p>dt2dv – convert a DTL text representation of a TeX DVI file to a binary DVI file</p> <h2>SYNOPSIS</h2>
<p>dt2dv [-debug] [-group] [-si] [-so] [input-DTL-file] [output-DVI-file]</p><p>In the absence of the -si and -so options, both file arguments are required in the order input-DTL-file output-DVI-file. But also see the OPTIONS section below. No default file extensions are supplied.</p><h2>DESCRIPTION</h2>
<p><b>dt2dv</b> converts a text representation of a TeX DVI file, usually produced by the companion <b><a href="/docs/linux/man/1-dv2dt/">dv2dt</a></b>(1) utility, back to a binary DVI file. DTL (<i>DVI Text Language</i>) files can be edited, with care, and then restored to DVI form for processing by any TeX DVI driver program. In DTL files, font directory names and font names are preceded by a length field, which must be updated if the names are modified.</p>
<p><b><a href="/docs/linux/man/1-dvitype/">dvitype</a></b>(1) can also display a textual representation of DVI files, but in some implementations at least, it cannot be used in batch mode, and its output is not well-suited for conversion back to a DVI file.</p>
<p>The format of TeX DVI files is fully described in Donald E. Knuth, <i>TeX: The Program</i>, Addison-Wesley (1986), ISBN 0-201-13437-3, as well as in the <b><a href="/docs/linux/man/1-dvitype/">dvitype</a></b>(1) literate program source code. Brief descriptions of the DTL and DVI formats are given in <b><a href="/docs/linux/man/1-dv2dt/">dv2dt</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-debug</b></dt> 
<dd>Turn on detailed debugging output.</dd> 
<dt><b>-group</b></dt> 
<dd>Expect each DTL command to be in parentheses.</dd> 
<dt><b>-si</b></dt> 
<dd>Read all DTL commands from standard input.</dd> 
<dt><b>-so</b></dt> 
<dd>Write all DVI commands to standard output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dv2dt/">dv2dt</a></b>(1), <b><a href="/docs/linux/man/1-dvitype/">dvitype</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p> <h2>FILES</h2>
<dl> 
<dt><i>*.dvi</i></dt> 
<dd>binary TeX DVI file.</dd> 
<dt><i>*.dtl</i></dt> 
<dd>text representation of a TeX DVI file in <i>DVI Text Language</i> format.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>dt2dv</b> and <b><a href="/docs/linux/man/1-dv2dt/">dv2dt</a></b>(1) were written by</p> <pre>Geoffrey Tobin
Department of Electronic Engineering
La Trobe University
Bundoora, Victoria 3083
Australia
Tel: +61 3 479 3736
FAX: +61 3 479 3025
Email: &lt;G.Tobin@ee.latrobe.edu.au&gt;</pre> <p>These manual pages were written primarily by</p> <pre>Nelson H. F. Beebe, Ph.D.
Center for Scientific Computing
Department of Mathematics
University of Utah
Salt Lake City, UT 84112
Tel: +1 801 581 5254
FAX: +1 801 581 4148
Email: &lt;beebe@math.utah.edu&gt;</pre>
