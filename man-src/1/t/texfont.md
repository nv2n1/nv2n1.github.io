---

title: "texfont(1)"
name: "texfont"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texfont/"
description: "texfont – font installation tool for ConTeXt"
---

<p>texfont – font installation tool for ConTeXt</p>
 <h2>SYNOPSIS</h2>
<pre><code>texfont [ OPTION ... ]</code></pre><h2>DESCRIPTION</h2>
<p>TeXFont is a <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) script that helps to set up and install TeX fonts. It was designed for use with ConTeXt, but may also be helpful for users of other formats, like plain TeX or LaTeX. Its use is described in detail in the files <i>mtexfont.pdf</i> and <i>mfont.pdf</i>.</p>
 <h2>OPTIONS</h2>
<p><b>--fontroot</b>=<i>path</i> : texmf font root (automatically determined)</p>
<p><b>--sourcepath</b>=<i>path</i> : when installing, copy from this path (default: .)</p>
<p><b>--sourcepath</b>=<i>auto</i> : locate and use vendor/collection</p>
<p><b>--vendor</b>=<i>name</i> : vendor name (first level directory)</p>
<p><b>--collection</b>=<i>name</i> : font collection (second level directory)</p>
<p><b>--encoding</b>=<i>name</i> : encoding vector (default: texnansi)</p>
<p><b>--slant</b>=<i>s</i> : slant glyphs in font by factor (0.0 - 1.5)</p>
<p><b>--extend</b>=<i>s</i> : extend glyphs in font by factor (0.0 - 1.5)</p>
<p><b>--caps</b>=<i>s</i> : capitalize lowercase chars by factor (0.5 - 1.0)</p>
<p><b>--noligs</b> : remove ligatures</p>
<p><b>--install</b> : copy files from source to font tree</p>
<p><b>--listing</b> : list files on auto sourcepath</p>
<p><b>--remove</b> : remove files on auto sourcepath</p>
<p><b>--makepath</b> : when needed, create the paths</p>
<p><b>--test</b> : use test paths for vendor/collection</p>
<p><b>--show</b> : run tex on texfont.tex</p>
<p><b>--batch</b> : process given batch file</p>
<p><b>--weight</b> : multiple master weight</p>
<p><b>--width</b> : multiple master width</p>
<p><b>--expert</b> : also handle expert fonts</p>
<p><b>--help</b> : show some more info</p> <h2>SEE ALSO</h2>
<ul> <li><b><a href="/docs/linux/man/1-texexec/">texexec</a></b>(1), <b><a href="/docs/linux/man/1-fontinst/">fontinst</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>texshow</b>(1).</li> <li>The ConTeXt Font manual, <i>mfonts.pdf</i> available from PRAGMA ADE ⟨URL: http://www.pragma-ade.com/dir/general/manuals/ ⟩.</li> <li>The TeXFont manual, <i>mtexfont.pdf</i></li> <li>The TeXExec manual, <i>mtexexec.pdf</i>.</li> <li>ConTeXt wiki ⟨URL: http://www.contextgarden.net ⟩.</li> <li>Donald E. Knuth's <i>The TeXbook</i>.  </li>
</ul> <h2>AUTHOR</h2>
<p>This manual page was written by Frank Küster &lt;frank@kuesterei.ch&gt;, for the Debian GNU/Linux system, and modified by Sanjoy Mahajan &lt;sanjoy@mit.edu&gt;. It may be used and modified by others without contacting the authors.</p>
