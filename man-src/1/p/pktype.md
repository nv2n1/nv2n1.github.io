---

title: "pktype(1)"
name: "pktype"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pktype/"
description: "pktype – verify and translate a packed font (pk) bitmap file to plain text"
---

<p>pktype – verify and translate a packed font (pk) bitmap file to plain text</p> <h2>SYNOPSIS</h2>
<pre><code>pktype pk_file[pk]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pktype</b> program translates a packed font file (<i>pk</i>) output by, for example, <b><a href="/docs/linux/man/1-gftopk/">gftopk</a></b>(1), to a file that humans can read. It also serves as a <i>pk</i> file-validating program (i.e., if <b>pktype</b> can read it, it's correct) and as an example of a <i>pk</i>-reading program for other software that wants to read <i>pk</i> files.</p>
<p>The input <i>pk_file</i> on the command line may omit the suffix &quot;pk&quot;. The plain text translation is always written to standard output.</p>
<p>The output file gives a compact encoding of the packed encoding, using conventions described in the source code. Run lengths of black pixels alternate with parenthesized run lengths of white pixels, and brackets are used to indicate when a row should be repeated.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<p>The standard <b>-help</b> and <b>-version</b> options are supported.</p> <h2>ENVIRONMENT</h2>
<p>The program looks for <i>pk_file</i> using the environment variables PKFONTS, TEXPKS, GLYPHFONTS, and TEXFONTS, in that order. If none are set, it uses the system default. See the Kpathsea manual at https://tug.org/kpathsea for the details of the searching.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dvitype/">dvitype</a></b>(1), <b><a href="/docs/linux/man/1-gftopk/">gftopk</a></b>(1), <b><a href="/docs/linux/man/1-gftype/">gftype</a></b>(1). <br/> Donald E. Knuth et al., <i>Metafontware</i>.</p> <h2>AUTHORS</h2>
<p>Tomas Rokicki wrote the program. Donald E. Knuth originally ported it to Unix. Pierre MacKay originally adapted it for compilation with Web2c.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
