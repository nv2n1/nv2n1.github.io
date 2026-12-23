---

title: "vptovf(1)"
name: "vptovf"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vptovf/"
description: "vptovf – convert TeX virtual property list (vpl) files to virtual font metric (vf) files"
---

<p>vptovf – convert TeX virtual property list (vpl) files to virtual font metric (vf) files</p> <h2>SYNOPSIS</h2>
<pre><code>vptovf [-verbose]
    vpl_file[.vpl] [vfm_file[.vf]
    [tfm_file[.tfm]]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>vptovf</b> program translates a (plain text) property list file to a pair of (binary) files in vf (virtual font) and tfm (TeX font metric) formats. Thus, a virtual font file can be edited and its exact contents can be displayed mnemonically. New virtual fonts, which map characters as seen by TeX into an arbitrary sequence of low-level typesetting operations, can also be created in this way. See <b><a href="/docs/linux/man/1-vftovp/">vftovp</a></b>(1) for detailed references on virtual fonts.</p>
<p>All three filenames, <i>vpl_file</i>, <i>vf_file</i>, and <i>tfm_file</i>, are extended with the appropriate suffix if necessary. No path searching is done for the <i>vpl_file</i>.</p> <h2>OPTIONS</h2>
<p>By default, the program operates silently. With <b>-verbose</b>, some reports are written to stdout. The standard <b>-help</b> and <b>-version</b> options are also supported.</p>
<p>Font utility topic on CTAN: https://ctan.org/topic/font-util <br/> Package page on CTAN: https://ctan.org/pkg/vptovf <br/> Section in the Web2c manual: https://tug.org/texinfohtml/web2c.html#vptovf-invocation <br/> Typeset source code, including the vpl file format description: https://ctan.org/pkg/knuth-pdf</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pltotf/">pltotf</a></b>(1), <b><a href="/docs/linux/man/1-tftopl/">tftopl</a></b>(1), <b><a href="/docs/linux/man/1-vftovp/">vftovp</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Donald E. Knuth wrote the program, based in part on an idea of David Fuchs, starting with the code for <b><a href="/docs/linux/man/1-pltotf/">pltotf</a></b>(1). Karl Berry adapted it for compilation with <b>web2c</b>.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
