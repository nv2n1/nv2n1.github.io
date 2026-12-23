---

title: "odvitype(1)"
name: "odvitype"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odvitype/"
description: "dvitype, odvitype – translate a dvi file for humans to read"
---

<p>dvitype, odvitype – translate a dvi file for humans to read</p> <h2>SYNOPSIS</h2>
<pre><code>dvitype dvi_file[.dvi]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dvitype</b> program translates a DVI (DeVice Independent) file output by (for example) <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) or <b><a href="/docs/linux/man/1-gftodvi/">gftodvi</a></b>(1), to a file that humans can read. It also serves as a DVI file-validating program (i.e., if <b>dvitype</b> can read it, it's correct) and as an example of a DVI-processing program for future device drivers.</p>
<p>The output from <b>dvitype</b> can include all commands, just the important ones, or none at all (in which case only errors are reported). A subinterval of pages may be selected, the magnification and resolution of the ``output device'' may be changed, and so on.</p>
<p>The <b>.dvi</b> extension is supplied if omitted from <i>dvi_file</i>. The output goes to stdout.</p>
<p>The <b>odvitype</b> program does the same job for Omega/Aleph's output, modified to support their <i>.ofm</i> font format.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<dl> 
<dt><b>-dpi=</b><i>real</i></dt> 
<dd>Set resolution to <i>real</i> pixels per inch; default 300.0.</dd> 
<dt><b>-magnification=</b><i>number</i></dt> 
<dd>Override existing magnification with <i>number</i>.</dd> 
<dt><b>-max-pages=</b><i>number</i></dt> 
<dd>Process <i>number</i> pages; default one million.</dd> 
<dt><b>-output-level=</b><i>number</i></dt> 
<dd>Verbosity level, from 0 to 4; default 4.</dd> 
<dt><b>-page-start=</b><i>page-spec</i></dt> 
<dd>Start at <i>page-spec</i>, for example `2' or `5.*.-2'.</dd> 
<dt><b>-show-opcodes</b></dt> 
<dd>Show numeric opcodes (in decimal).</dd>
</dl>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>ENVIRONMENT</h2>
<p>The environment variable TEXFONTS is used to search for the TFM files used in the DVI file. See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for the details of the searching. If TEXFONTS is not set, it uses the system default.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gftype/">gftype</a></b>(1), <b><a href="/docs/linux/man/1-pktype/">pktype</a></b>(1). <br/> Donald E. Knuth, <i>TeXware</i>.</p>
<p>DVI structure topic on CTAN: https://ctan.org/topic/dvi-struc <br/> Package page on CTAN: https://ctan.org/pkg/dvitype <br/> Section in the Web2c manual: https://tug.org/texinfohtml/web2c.html#dvitype-invocation <br/> Typeset source code, including the DVI file format description: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>Donald E. Knuth wrote the program, based on work by David Fuchs. It was published as part of the <i>TeXware</i> technical report from Stanford. Howard Trickey and Pavel Curtis originally ported it to Unix. Yannis Haralambous and John Plaice created the Omega version.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
