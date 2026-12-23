---

title: "mktextfm(1)"
name: "mktextfm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mktextfm/"
description: "mktextfm – create a TFM file for a font"
---

<p>mktextfm – create a TFM file for a font</p> <h2>SYNOPSIS</h2>
<pre><code>mktextfm [options] font</code></pre><h2>DESCRIPTION</h2>
<p><b>mktextfm</b> is used to generate a tfm file from the Metafont source files for <i>font</i>, or <b><a href="/docs/linux/man/1-hbf2gf/">hbf2gf</a></b>(1), if possible. If <i>destdir</i> is given, the generated file will be installed there, otherwise a (rather complicated) heuristic is used. If the tfm file already exists in the destination location, this is reported and nothing is done.</p>
<p>If a GF (Generic Font) bitmap file is also generated, as is typical with ΜF, it is converted to PK (Packed Font) and installed similarly.</p>
<p>The full pathname of the generated file is printed on standard output.</p>
<p>If available, the <b><a href="/docs/linux/man/1-mf-nowin/">mf-nowin</a></b>(1) variant of Metafont is used to generate fonts to avoid the possibility of online display.</p>
<p><b>mktextfm</b> is typically called by other programs, via Kpathsea, rather than from the command line.</p> <h2>OPTIONS</h2>
<p><b>mktextfm</b> accepts the following options:</p>
<dl> 
<dt><b>--destdir</b><i> dir</i></dt> 
<dd>A directory name. If the directory is absolute, it is used as-is. Otherwise, it is appended to the root destination directory set in the script.</dd> 
<dt><b>--help</b></dt> 
<dd>Print help message and exit successfully.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit successfully.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>One environment variable is specific to <b>mktextfm</b>: <b>MF_MODE_EXTRA_INFO</b>. If this is set to a non-empty value, a Metafont macro <b>mode_include_extra_info</b> will be invoked when the font is made. The standard <b>modes.mf</b> file defines this, as of modes.mf version 4.0, released in 2020. This causes the so-called Xerox-world information, notably including the <b>CODINGSCHEME</b> for the font, to be included in the tfm file. (This is not done by default since it is too intrusive to redefine the necessary primitives, per Don Knuth.) The <b><a href="/docs/linux/man/1-mftrace/">mftrace</a></b>(1) program, for example, can use this to get a clue about the font encoding, although the information is not always perfectly definitive or unambiguous.</p>
<p>For more about the encodings of Metafont fonts, see the section ``Bitmap font encodings'' in the Dvips manual (e.g., https://tug.org/texinfohtml/dvips.html).</p>
<p>The many other environment variables and various configuration files that control a TeX system also affect the behavior of <b>mktextfm</b>, as usual.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mf/">mf</a></b>(1), <b><a href="/docs/linux/man/1-mktexmf/">mktexmf</a></b>(1), <b><a href="/docs/linux/man/1-mktexpk/">mktexpk</a></b>(1).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: tex-k@tug.org (https://lists.tug.org/tex-k) <br/> TeX Live home page: https://tug.org/texlive/</p>
