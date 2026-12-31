---

title: "xelatex-unsafe(1)"
name: "xelatex-unsafe"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xelatex-unsafe/"
description: "xetex-unsafe, xelatex-unsafe – run xe(la)latex unsafely"
---

<p>xetex-unsafe, xelatex-unsafe – run xe(la)latex unsafely</p> <h2>SYNOPSIS</h2>
<pre><code>xetex-unsafe [xetex-options] xelatex-unsafe [xetex-options]</code></pre><h2>DESCRIPTION</h2>
<p><b>xetex-unsafe</b> (<b>xelatex-unsafe</b>) runs XeTeX (XeLaTeX) unsafely; specifically, using the <b>dvipdfmx-unsafe.cfg</b> configuration file.</p>
<p>As of TeX Live 2022, doing this is necessary only when running XeTeX on documents using PSTricks features which require transparency. We strongly recommend using Lua(La)TeX with PSTricks instead of XeTeX in this case.</p>
<p>At all costs, avoid using this, or any, unsafe invocation with documents off the net or that are otherwise untrusted in any way.</p> <h2>WHY?</h2>
<p>You might well ask why using transparency features is unsafe in XeTeX. The answer lies in the implementation history of Ghostscript, starting as a PostScript interpreter before PDF was invented, when it was acceptable to abort on an error, whereas with PDF, it must keep going. The transparency operators, if abused in relation to this error recovery, can cause internal inconsistencies in Ghostscript's state.</p>
<p>Thus, to be safe, we must disallow transparency with Ghostscript by default. The <b>xdvipdfmx</b> backend for XeTeX calls Ghostscript under certain circumstances, notably when using PSTricks. <b>(x)dvipdfmx</b> itself is not a PostScript interpreter, which is exactly what PSTricks requires.</p>
<p>Thus, to enable transparency, <b>xe(la)tex-unsafe</b> run XeTeX with arguments to the <b>xdvipdfmx</b> backend (-output-driver=&quot;xdvipdfmx -i dvipdfmx-unsafe.cfg -q -E&quot;) to use <b>dvipdfmx-unsafe.cfg</b>, which in turn tells Ghostscript to enable the transparency operators (-dALLOWPSTRANSPARENCY). They're disabled by default.</p>
<p>There have been further complications related to reading from the filesystem, but as of TL22, these have been solved. The transparency issue cannot be solved without a different Ghostscript implementation, and the Ghostscript developers say they have no timeline for this.</p>
<p>To repeat the above: when using PSTricks and transparency, we strongly recommend playing it safe and using Lua(La)TeX instead of Xe(La)TeX.</p> <h2>OPTIONS</h2>
<p>All command-line arguments except <b>--help</b> and <b>--version</b> are passed to Xe(La)TeX.</p> <h2>BUGS</h2>
<p>For more about XeTeX: https://tug.org/xetex</p>
<p>For more about PSTricks: https://tug.org/PSTricks</p>
<p>Email for xe(la)tex-unsafe specifically: https://lists.tug.org/dvipdfmx</p>
