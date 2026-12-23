---

title: "pktogf(1)"
name: "pktogf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pktogf/"
description: "pktogf – convert packed font files to generic font files (both bitmaps)"
---

<p>pktogf – convert packed font files to generic font files (both bitmaps)</p> <h2>SYNOPSIS</h2>
<pre><code>pktogf [-v] pk_file [gf_file]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pktogf</b> program converts a packed font bitmap file (<i>pk</i>) to a generic font bitmap file (<i>gf</i>). Packed font files are much smaller than the corresponding <i>gf</i> files, but you may want to convert to <i>gf</i> in order to use <b><a href="/docs/linux/man/1-gftype/">gftype</a></b>(1) and <b><a href="/docs/linux/man/1-gftodvi/">gftodvi</a></b>(1) utility programs.</p>
<p>The <i>pk_file</i> on the command line must include the resolution, but can omit the suffix &quot;pk&quot;. The <i>gf_file</i> defaults to the same base name as <i>pk_file</i>, and it is placed in the current working directory with the <b>gf</b> suffix replacing <b>pk</b>. For example, the input file <i>/some/directory/io.300pk</i> would become <i>io.300gf</i>.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing. By default, <b>pktogf</b> operates silently. With the <b>-v</b> (a.k.a. <b>-verbose</b>) option, the version number of the program and statistics about the unpacking are output to stdout.</p>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>ENVIRONMENT</h2>
<p>The program looks for <i>pk_file</i> using the environment variables PKFONTS, TEXPKS, GLYPHFONTS, and TEXFONTS, in that order. If none are set, it uses the system default. See the Kpathsea manual at https://tug.org/kpathsea for the details of the searching.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gftodvi/">gftodvi</a></b>(1), <b><a href="/docs/linux/man/1-gftopk/">gftopk</a></b>(1), <b><a href="/docs/linux/man/1-gftype/">gftype</a></b>(1), <b><a href="/docs/linux/man/1-pktype/">pktype</a></b>(1). <br/> Donald E. Knuth et al., <i>Metafontware</i>.</p>
<p>Package page on CTAN: https://ctan.org/pkg/pktogf <br/> Section in the Web2c manual: https://tug.org/texinfohtml/web2c.html#pktogf-invocation <br/> Typeset source code, including file format descriptions: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>Tomas Rokicki wrote the program. Pierre MacKay adapted it for compilation with web2c.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
