---

title: "xetex(1)"
name: "xetex"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xetex/"
description: "xetex – extended TeX with native support for Unicode, OpenType, system fonts"
---

<p>xetex – extended TeX with native support for Unicode, OpenType, system fonts</p> <h2>SYNOPSIS</h2>
<pre><code>xetex [options] [&amp;format]
    [file|\commands]</code></pre><h2>DESCRIPTION</h2>
<p>XeTeX (<b>xetex</b>) is a TeX engine with native support for Unicode, OpenType, and system-installed fonts, using third-party libraries such as ICU, HarfBuzz, and FreeType. It outputs an extended dvi format (xdv), which by default is translated to pdf by <b><a href="/docs/linux/man/1-xdvipdfmx/">xdvipdfmx</a></b>(1).</p>
<p>XeTeX includes the e-TeX extensions and many extensions from pdfTeX, sometimes using different primitive names.</p> <h2>OPTIONS</h2>
<p>For the common TeX command-line options and handling, see <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1). The following XeTeX-specific options are also supported:</p>
<dl> 
<dt><b>-no-pdf</b></dt> 
<dd>Generate XeTeX's extended DVI (.xdv) output instead of pdf.</dd> 
<dt><b>-output-driver</b><i> cmd</i></dt> 
<dd>Run <i>cmd</i> instead of xdvipdfmx to translate xdv to pdf.</dd> 
<dt><b>-papersize</b><i> string</i></dt> 
<dd>Set pdf media size to <i>string</i>.</dd>
</dl>
<p>Options removed: <b>-draftmode</b>, <b>-enc</b>, <b>-ipc</b>, <b>-ipc-start</b>, <b>-translate-file</b>.</p> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) and <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1).</p> <h2>FILES</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1). Also:</p>
<dl> 
<dt><i>$TEXMFMAIN/tex/generic/tex-ini-files/xetex.ini</i></dt> 
<dd>The driver file that builds the plain format file for XeTeX, <i>xetex.fmt</i>, in TeX Live.</dd>
</dl> <h2>BUGS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tex/">tex</a></b>(1), <b><a href="/docs/linux/man/1-dvipdfmx/">dvipdfmx</a></b>(1), <b><a href="/docs/linux/man/1-etex/">etex</a></b>(1), <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b><a href="/docs/linux/man/1-luatex/">luatex</a></b>(1), <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1).</p>
<p><i>TUGboat</i> articles by Jonathan Kew: https://tug.org/TUGboat/listauthor.html#Kew,Jonathan <br/> Home page: https://tug.org/xetex <br/> XeTeX package page on CTAN: https://ctan.org/pkg/xetex <br/> XeTeX reference manual: https://ctan.org/pkg/xetexref <br/> Web2c manual: https://tug.org/web2c <br/> Kpathsea manual: https://tug.org/kpathsea <br/> Sources for the TeX-world literate programs, as pdf, including XeTeX: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>XeTeX was created and is maintained by Jonathan Kew and others. It is released as part of TeX Live. This manual page was written by Karl Berry. It is released to the public domain.</p>
<p>Bug reports: https://sourceforge.net/p/xetex/bugs/ <br/> Public discussion list for pdfTeX-specific issues: https://lists.tug.org/pdftex <br/> Public discussion list for TeX Live: https://lists.tug.org/tex-live <br/> Public discussion list for all things TeX: https://lists.tug.org/texhax</p>
