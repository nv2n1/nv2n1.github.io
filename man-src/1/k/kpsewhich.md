---

title: "kpsewhich(1)"
name: "kpsewhich"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kpsewhich/"
description: "kpsewhich – standalone path lookup and expansion for kpathsea"
---

<p>kpsewhich – standalone path lookup and expansion for kpathsea</p> <h2>SYNOPSIS</h2>
<pre><code>kpsewhich [options] [filenames]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page is not meant to be exhaustive. The complete documentation for this version of TeX can be found in the info file or manual <i>Kpathsea: A library for path searching</i>.</p>
<p><b>kpsewhich</b> is used as a standalone front-end of the kpathsea library that can be used to examine variables and find files. When the <b>-format</b> option is not given, the search path used when looking for a file is inferred from the name given, by looking for a known extension. If no known extension is found, the search path for TeX source files is used.</p> <h2>OPTIONS</h2>
<p><b>kpsewhich</b> accepts the following options:</p>
<dl> 
<dt><b>-debug</b><i> num</i></dt> 
<dd>Set debugging flags.</dd> 
<dt><b>-D</b><i> num</i></dt> 
<dd>Use a base resolution of <i>num</i>; the default, set by the installer, is typically 600.</dd> 
<dt><b>-dpi</b><i> num</i></dt> 
<dd>As <b>-D</b>.</dd> 
<dt><b>-engine</b><i> string</i></dt> 
<dd>Set <i>$engine</i> in the environment, which is used in some search paths.</dd> 
<dt><b>-expand-braces</b><i> string</i></dt> 
<dd>Print variable and brace expansion of <i>string</i>.</dd> 
<dt><b>-expand-path</b><i> string</i></dt> 
<dd>Print complete path expansion of <i>string</i>.</dd> 
<dt><b>-expand-var</b><i> string</i></dt> 
<dd>Print variable expansion of <i>string</i>.</dd> 
<dt><b>-format</b><i> name</i></dt> 
<dd>Use file type <i>name</i>. See the info manual for a list of valid names, or use the <b>-help</b> option to print the list.</dd> 
<dt><b>-help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>-interactive</b></dt> 
<dd>Ask for additional filenames to look up.</dd> 
<dt><b>-mktex</b><i> fmt</i></dt> 
<dd>enable mktex<i>fmt</i> generation. (<i>fmt</i>=pk/mf/tex/tfm)</dd> 
<dt><b>-mode</b><i> string</i></dt> 
<dd>Set device name for <i>$MAKETEX_MODE</i> to <i>string</i>; no default.</dd> 
<dt><b>-must-exist</b></dt> 
<dd>Search the disk as well as ls-R if necessary.</dd> 
<dt><b>-no-mktex</b><i> fmt</i></dt> 
<dd>disable mktex<i>fmt</i> generation. (<i>fmt</i>=pk/mf/tex/tfm)</dd> 
<dt><b>-path</b><i> string</i></dt> 
<dd>Search in the path <i>string</i>.</dd> 
<dt><b>-progname</b><i> string</i></dt> 
<dd>Set program name to <i>string</i>.</dd> 
<dt><b>-show-path</b><i> name</i></dt> 
<dd>Output search path for file type <i>name</i>. See the info manual for a list of valid names, or use the <b>-help</b> option to print the list.</dd> 
<dt><b>-var-value</b><i> variable</i></dt> 
<dd>Print the expansion of <i>variable</i>.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mktexlsr/">mktexlsr</a></b>(1), <b><a href="/docs/linux/man/1-mktexmf/">mktexmf</a></b>(1), <b><a href="/docs/linux/man/1-mktexpk/">mktexpk</a></b>(1), <b><a href="/docs/linux/man/1-mktextfm/">mktextfm</a></b>(1).</p>
