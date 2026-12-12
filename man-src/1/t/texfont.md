---

title: "texfont(1)"
name: "texfont"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texfont/"
description: "texfont – font installation tool for ConTeXt"
---

<p> texfont &#8211; font installation tool for ConTeXt</p>
<h2>SYNOPSIS</h2>
<p> <code>texfont</code> [ <i>OPTION</i> &#8230; ] </p>
<h2>DESCRIPTION</h2>
<p> TeXFont is a <code><a href="/docs/linux/man/1-perl/">perl</a></code>(1) script that helps to set up and install TeX fonts. It was designed for use with ConTeXt, but may also be helpful for users of other formats, like plain TeX or LaTeX. Its use is described in detail in the files <i>mtexfont.pdf</i> and <i>mfont.pdf</i>. </p>
<h2>OPTIONS</h2>
<dl>
<dt> <code>--fontroot</code>=<i>path</i> : texmf font root (automatically determined)</dt>
<dt> <code>--sourcepath</code>=<i>path</i> : when installing, copy from this path (default: .)</dt>
<dt> <code>--sourcepath</code>=<i>auto</i> : locate and use vendor/collection</dt>
<dt> <code>--vendor</code>=<i>name</i> : vendor name (first level directory)</dt>
<dt> <code>--collection</code>=<i>name</i> : font collection (second level</dt>
<dd>directory)</dd>
<dt> <code>--encoding</code>=<i>name</i> : encoding vector (default: texnansi)</dt>
<dt> <code>--slant</code>=<i>s</i> : slant glyphs in font by factor (0.0 &#8211; 1.5)</dt>
<dt> <code>--extend</code>=<i>s</i> : extend glyphs in font by factor (0.0 &#8211; 1.5)</dt>
<dt> <code>--caps</code>=<i>s</i> : capitalize lowercase chars by factor (0.5 &#8211; 1.0)</dt>
<dt> <code>--noligs</code> : remove ligatures</dt>
<dt> <code>--install</code> : copy files from source to font tree</dt>
<dt> <code>--listing</code> : list files on auto sourcepath</dt>
<dt> <code>--remove</code> : remove files on auto sourcepath</dt>
<dt> <code>--makepath</code> : when needed, create the paths</dt>
<dt> <code>--test</code> : use test paths for vendor/collection</dt>
<dt> <code>--show</code> : run tex on texfont.tex</dt>
<dt> <code>--batch</code> : process given batch file</dt>
<dt> <code>--weight</code> : multiple master weight</dt>
<dt> <code>--width</code> : multiple master width</dt>
<dt> <code>--expert</code> : also handle expert fonts</dt>
<dt> <code>--help</code> : show some more info</dt>
</dl>
<h2>SEE ALSO</h2>
<dl>
<dt>&bull;</dt>
<dd> <code><a href="/docs/linux/man/1-texexec/">texexec</a></code>(1), <code><a href="/docs/linux/man/1-fontinst/">fontinst</a></code>(1), <code><a href="/docs/linux/man/1-perl/">perl</a></code>(1), <code>texshow</code>(1).</dd>
<dt>&bull;</dt>
<dd>The ConTeXt Font manual, <i>mfonts.pdf</i> available from PRAGMA ADE &lt;URL: <a rel="nofollow" href="http://www.pragma-ade.com/dir/general/manuals/">http://www.pragma-ade.com/dir/general/manuals/</a> &gt;.</dd>
<dt>&bull;</dt>
<dd> The TeXFont manual, <i>mtexfont.pdf</i></dd>
<dt>&bull;</dt>
<dd> The TeXExec manual, <i>mtexexec.pdf</i>.</dd>
<dt>&bull;</dt>
<dd> ConTeXt wiki &lt;URL: <a rel="nofollow" href="http://www.contextgarden.net">http://www.contextgarden.net</a> &gt;.</dd>
<dt>&bull;</dt>
<dd> Donald E. Knuth&#8217;s <i>The TeXbook</i>. </dd>
</dl>
<h2>AUTHOR</h2>
<p> This manual page was written by Frank K&uuml;ster &lt;frank [at] kuesterei.ch&gt;, for the Debian GNU/Linux system, and modified by Sanjoy Mahajan &lt;sanjoy [at] mit.edu&gt;. It may be used and modified by others without contacting the authors. </p>
