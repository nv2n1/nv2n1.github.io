---

title: "odvicopy(1)"
name: "odvicopy"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odvicopy/"
description: "dvicopy, odvicopy – produce modified copy of DVI file"
---

<p>dvicopy, odvicopy – produce modified copy of DVI file</p> <h2>SYNOPSIS</h2>
<pre><code>dvicopy [options] [infile[.dvi]
    [outfile[.dvi]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>dvicopy</b> reads a DVI file, expands any references to virtual fonts to base fonts, and writes the resulting DVI file. Thus you can use virtual fonts even if your DVI processor does not support them, by passing the documents through <b>dvicopy</b> first.</p>
<p>The <b>odvitype</b> program does the same job for Omega/Aleph's output, modified to support their <i>.ofm</i> font format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-magnification=</b><i>NUMBER</i></dt> 
<dd>Override existing magnification with <i>NUMBER</i>.</dd> 
<dt><b>-max-pages=</b><i>NUMBER</i></dt> 
<dd>Process <i>NUMBER</i> pages; default one million.</dd> 
<dt><b>-page-start=</b><i>PAGE-SPEC</i></dt> 
<dd>Start at <i>PAGE-SPEC</i>, for example `2' or `5.*.-2'.</dd>
</dl>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dviselect/">dviselect</a></b>(1), <b><a href="/docs/linux/man/1-dvitype/">dvitype</a></b>(1).</p>
<p>DVI processor topic on CTAN: https://ctan.org/topic/dvi-proc <br/> Package page on CTAN: https://ctan.org/pkg/dvicopy <br/> Section in the Web2c manual: https://tug.org/texinfohtml/web2c.html#dvicopy-invocation <br/> Typeset source code: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>Peter Breitenlohner wrote the program. Klaus Guntermann originally ported it to Unix. Yannis Haralambous and John Plaice created the Omega version.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
