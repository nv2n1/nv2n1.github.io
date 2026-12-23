---

title: "pltotf(1)"
name: "pltotf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pltotf/"
description: "pltotf – convert a property list (pl) file to TeX font metric (tfm) format"
---

<p>pltotf – convert a property list (pl) file to TeX font metric (tfm) format</p> <h2>SYNOPSIS</h2>
<pre><code>pltotf [-verbose] pl_file[.pl]
    [tfm_file[.tfm]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pltotf</b> program translates a (plain text) property list file to a (binary) TeX font metric file. Thus, after editing the property list file, a revised tfm file can be generated for use with, for example, <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p>
<p>The <i>pl_file</i> is extended with &quot;.pl&quot; if it lacks a suffix. No path searching is done.</p>
<p>If no <i>tfm_file</i> is given, the basename of <i>pl_file</i> with suffix &quot;.tfm&quot; is used; otherwise, <i>tfm_file</i> is extended with &quot;.tfm&quot; if it lacks a suffix.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<p>By default, <b>pltotf</b> operates silently. With the <b>-v</b> (a.k.a. <b>-verbose</b>) option, some reports are printed on stdout.</p>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tftopl/">tftopl</a></b>(1). <br/> Donald E. Knuth, <i>TeXware</i>.</p>
<p>Font utility topic on CTAN: https://ctan.org/topic/font-util <br/> Package page on CTAN: https://ctan.org/pkg/pltotf <br/> Section in the Web2c manual: https://tug.org/texinfohtml/web2c.html#pltotf-invocation <br/> Typeset source code, including the PL file format description: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>Donald E. Knuth wrote the program. It was published as part of the <i>TeXware</i> technical report from Stanford. Howard Trickey, Pavel Curtis, and Richard Furuta originally ported it to Unix.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
