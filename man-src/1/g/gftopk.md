---

title: "gftopk(1)"
name: "gftopk"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gftopk/"
description: "gftopk – convert generic font (gf) bitmap files to packed font (pk) files"
---

<p>gftopk – convert generic font (gf) bitmap files to packed font (pk) files</p> <h2>SYNOPSIS</h2>
<pre><code>gftopk [-v] gf_file[gf] [pk_file]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gftopk</b> program converts a generic font (<i>gf</i>) bitmap file output by, typically, <b><a href="/docs/linux/man/1-mf/">mf</a></b>(1), to a packed font bitmap file for use by DVI-reading programs; notably, <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1) only supports <i>pk</i> files. Packed font files (<i>pk</i> files) are much smaller than the corresponding <i>gf</i> files.</p>
<p>The <i>gf_file</i> on the command line must include the resolution, but can omit the suffix &quot;gf&quot;. The <i>pk_file</i> defaults to the same (stripped) name as <i>gf_file</i>, and it is placed in the current working directory with the <b>pk</b> suffix replacing <b>gf</b>. For example, the input file <i>/some/directory/cmr10.300gf</i> would become <i>cmr10.300pk</i>.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<p>By default, <b>gftodvi</b> operates silently. With the <b>-v</b> (a.k.a. <b>-verbose</b>) option, some reports are printed on stdout.</p>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>ENVIRONMENT</h2>
<p>The program looks for <i>gf_file</i> using the environment variables GFFONTS, GLYPHFONTS, and TEXFONTS, in that order. If none are set, it uses the system default. See the Kpathsea manual at https://tug.org/kpathsea for the details of the searching.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1), <b><a href="/docs/linux/man/1-gftype/">gftype</a></b>(1), <b><a href="/docs/linux/man/1-pktogf/">pktogf</a></b>(1), <b><a href="/docs/linux/man/1-pktype/">pktype</a></b>(1). <br/> Donald E. Knuth et al., <i>Metafontware</i>.</p>
<p>Package page on CTAN: https://ctan.org/pkg/gftopk <br/> Section in the Web2c manual: https://tug.org/texinfohtml/web2c.html#gftopk-invocation <br/> Typeset source code, including file format descriptions: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>Tomas Rokicki wrote the program. It was published as part of the <i>Metafontware</i> technical report. Paul Richards originally ported it to Unix.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
