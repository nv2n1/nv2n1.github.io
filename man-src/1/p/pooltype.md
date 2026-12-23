---

title: "pooltype(1)"
name: "pooltype"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pooltype/"
description: "pooltype – display a WEB pool file"
---

<p>pooltype – display a WEB pool file</p> <h2>SYNOPSIS</h2>
<pre><code>pooltype pool_file</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pooltype</b> program translates a (program-oriented) string pool file from a WEB (.web) literate program to a (human-oriented) text file. Such string pool files are written by <b><a href="/docs/linux/man/1-tangle/">tangle</a></b>(1) when the WEB source uses the double-quoted string feature, as <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) and <b><a href="/docs/linux/man/1-mf/">mf</a></b>(1) do.</p>
<p>The <i>pool_file</i> name must be complete; no adding of default extensions or path searching is done.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>BUGS</h2>
<p>Finding the correct pool file for a given binary turned out to be a rather unreliable operation. In 2008, Taco Hoekwater and others changed all the engines to compile the strings in the binary as part of the compilation. So nowadays there are no pool files on which to run <b>pooltype</b>, apart from the compilation build directory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tangle/">tangle</a></b>(1).</p>
<p>Package page on CTAN: https://ctan.org/pkg/pooltype <br/> Section in the Web2c manual: https://tug.org/texinfohtml/web2c.html#pooltype-invocation <br/> Typeset source code, including the string pool file format description: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>Donald E. Knuth wrote the program and originally ported it to Unix. It was published as part of the <i>TeXware</i> technical report from Stanford.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
