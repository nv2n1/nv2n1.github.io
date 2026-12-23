---

title: "gftype(1)"
name: "gftype"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gftype/"
description: "gftype – verify and translate a generic font (gf) bitmap file to plain text"
---

<p>gftype – verify and translate a generic font (gf) bitmap file to plain text</p> <h2>SYNOPSIS</h2>
<pre><code>gftype [-i] [-m] gf_file[gf]
    [output_file]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gftype</b> program translates a <i>gf</i> (generic font) bitmap file output by, typically, <b><a href="/docs/linux/man/1-mf/">mf</a></b>(1), to a file that humans can read. It also serves as a <i>gf</i> file-validating program (i.e., if <b>gftype</b> can read it, it's correct) and as an example of a <i>gf</i>-reading program for other software that wants to read <i>gf</i> files.</p>
<p>The <i>gf_file</i> on the command line must include the resolution, but can omit the suffix &quot;gf&quot;. If no <i>output_file</i> is specified, the output goes to stdout.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<dl> 
<dt><b>-images</b></dt> 
<dd>Includes ASCII art images of the characters in the output.</dd> 
<dt><b>-mnemonics</b></dt> 
<dd>Include a symbolic listing of the <i>gf</i> commands in the output.</dd>
</dl>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>ENVIRONMENT</h2>
<p>The program looks for <i>gf_file</i> using the environment variables GFFONTS, GLYPHFONTS, and TEXFONTS, in that order. If none are set, it uses the system default. See the Kpathsea manual at https://tug.org/kpathsea for the details of the searching.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dvitype/">dvitype</a></b>(1), <b><a href="/docs/linux/man/1-pktype/">pktype</a></b>(1). <br/> Donald E. Knuth et al., <i>Metafontware</i>.</p>
<p>Package page on CTAN: https://ctan.org/pkg/gftype <br/> Section in the Web2c manual: https://tug.org/texinfohtml/web2c.html#gftype-invocation <br/> Typeset source code, including file format descriptions: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>David Fuchs and Don Knuth wrote the program. It was published as part of the <i>Metafontware</i> technical report. Paul Richards originally ported it to Unix.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
