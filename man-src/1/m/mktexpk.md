---

title: "mktexpk(1)"
name: "mktexpk"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mktexpk/"
description: "mktexpk – create a PK file for a font"
---

<p>mktexpk – create a PK file for a font</p> <h2>SYNOPSIS</h2>
<pre><code>mktexpk [options] font [redirect]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page is not meant to be exhaustive. The complete documentation for this version of TeX can be found in the info file or manual <i>Kpathsea: A library for path searching</i>.</p>
<p><b>mktexpk</b> is used to generate a <i>pk</i> file from the Metafont source files or type1 sources for <i>font</i>, if possible.</p>
<p>If <i>redirect</i> is given, it must be string of the form <b>&gt;&amp;</b><i>n</i> where <i>n</i> is the number of the file descriptor which is to receive, instead of standard output, the name of the generated file.</p>
<p><b>mktexpk</b> is typically called by other programs, rather than from the command line.</p> <h2>OPTIONS</h2>
<p><b>mktexpk</b> accepts the following options:</p>
<dl> 
<dt><b>--bdpi</b><i> num</i></dt> 
<dd>Set the base device resolution.</dd> 
<dt><b>--dpi</b><i> num</i></dt> 
<dd>Generate the font at resolution <i>num</i>.</dd> 
<dt><b>--help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>--mag</b><i> mag</i></dt> 
<dd>The Metafont magnification that corresponds to the combination of <i>bdpi</i> and <i>dpi</i> that has been specified.</dd> 
<dt><b>--mfmode</b><i> mode</i></dt> 
<dd>The Metafont mode to use.</dd> 
<dt><b>--destdir</b><i> dir</i></dt> 
<dd>A directory name. If the directory is absolute, it is used as-is. Otherwise, it is appended to the root destination directory set in the script.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>BUGS</h2>
<p>If the <i>mode</i> is not specified, <b>mktexpk</b> tries to determine it from <i>bdpi</i>. The manner in which this is done is primitive. Since <i>bpdi</i> doesn't provide sufficient information to uniquely determine a <i>mode</i> it is strongly recommended that it be specified explicitly.</p>
<p>If the <i>mode</i> and <i>bpdi</i> don't match, the <i>mode</i> is discarded.</p>
<p>The <i>dpi</i> parameter is redundant, but is not checked for consistency. Worse, the program will fail if the wrong <i>dpi</i> is specified.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mktexmf/">mktexmf</a></b>(1), <b><a href="/docs/linux/man/1-mktextfm/">mktextfm</a></b>(1).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: tex-k@tug.org (https://lists.tug.org/tex-k) <br/> TeX Live home page: https://tug.org/texlive/</p>
