---

title: "chktex(1)"
name: "chktex"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chktex/"
description: "chktex – finds typographic errors in LaTeX."
---

<p>chktex – finds typographic errors in LaTeX.</p> <h2>SYNOPSIS</h2>
<pre><code>chktex [-hiqrW] [-v[0-...]] [-l &lt;rcfile&gt;] [-[wemn] &lt;[1-42]|all&gt;] [-d[0-...]] [-p &lt;name&gt;] [-o &lt;outfile&gt;] [-[btxgI][0|1]] file1 file2 ...</code></pre><h2>DESCRIPTION</h2>
<p><i>chktex</i> finds typographic errors in <i>LaTeX</i></p> <h2>OPTIONS</h2>
<p>Miscellaneous options:</p>
<dl> 
<dt><b>-h --help</b></dt> 
<dd>Print a help screen.</dd> 
<dt><b>-i --license</b></dt> 
<dd>Show distribution information.</dd> 
<dt><b>-l --localrc</b></dt> 
<dd>Read local .chktexrc formatted file.</dd> 
<dt><b>-d --debug</b></dt> 
<dd>Debug information. Give it a number.</dd> 
<dt><b>-r --reset</b></dt> 
<dd>Reset settings to default.</dd>
</dl>
<p>Muting warning messages:</p>
<dl> 
<dt><b>-w --warnon</b></dt> 
<dd>Makes msg # given a warning and turns it on.</dd> 
<dt><b>-e --erroron</b></dt> 
<dd>Makes msg # given an error and turns it on.</dd> 
<dt><b>-m --msgon</b></dt> 
<dd>Makes msg # given a message and turns it on.</dd> 
<dt><b>-n --nowarn</b></dt> 
<dd>Mutes msg # given.</dd> 
<dt><b>-L --nolinesupp</b></dt> 
<dd>Do not allow per-line suppressions. These are TeX comments of the form <i>% chktex ## .</i>  </dd>
</dl>
<p>Output control flags:</p>
<dl> 
<dt><b>-v --verbosity</b></dt> 
<dd>How errors are displayed. Default 1, 0=Less, 2=Fancy, 3=lacheck.</dd> 
<dt><b>-V --pipeverb</b></dt> 
<dd>How errors are displayed when stdout != tty. Defaults to the same as -v.</dd> 
<dt><b>-s --splitchar</b></dt> 
<dd>String used to split fields when doing -v0</dd> 
<dt><b>-o --output</b></dt> 
<dd>Redirect error report to a file.</dd> 
<dt><b>-q --quiet</b></dt> 
<dd>Shuts up about version information.</dd> 
<dt><b>-p --pseudoname</b></dt> 
<dd>Input file-name when reporting.</dd> 
<dt><b>-f --format</b></dt> 
<dd>Format to use for output  </dd>
</dl>
<p>Boolean switches (1 -&gt; enables / 0 -&gt; disables):</p>
<dl> 
<dt><b>-b --backup</b></dt> 
<dd>Backup output file.</dd> 
<dt><b>-x --wipeverb</b></dt> 
<dd>Ignore contents of `\verb' commands.</dd> 
<dt><b>-g --globalrc</b></dt> 
<dd>Read global .chktexrc file.</dd> 
<dt><b>-I --inputfiles</b></dt> 
<dd>Execute \input statements.</dd> 
<dt><b>-H --headererr</b></dt> 
<dd>Show errors found in front of \begin{document}</dd> 
<dt><b>-W --version</b></dt> 
<dd>Version information  </dd>
</dl>
<p>If no LaTeX files are specified on the command line, we will read from stdin. For explanation of warning/error messages, please consult the main document /usr/share/doc/chktex/ChkTeX.dvi.gz.</p>
 <h2>DISTRIBUTION</h2>
<p>Copyright (C) 1996 Jens T. Berger Thielemann</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the <i>GNU General Public License</i> as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but <b>WITHOUT ANY WARRANTY;</b> without even the implied warranty of <b>MERCHANTABILITY</b> or <b>FITNESS FOR A PARTICULAR PURPOSE.</b> See the <i>GNU General Public License</i> for more details.</p>
<p>You should have received a copy of the <b>GNU General Public License</b> along with this program; if not, write to the <i>Free Software Foundation, Inc.,</i> 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
 <h2>ENVIRONMENT</h2>
<p>No environment variables are used.</p> <h2>FILES</h2>
<p>None.</p> <h2>AUTHOR</h2>
<p>Jens T. Berger Thielemann, <i>&lt;jensthi@ifi.uio.no&gt;</i></p>
<p>This manual page was cobbled together by Clint Adams &lt;schizo@debian.org&gt;, based on the output of &quot;chktex --help&quot; and <a href="/docs/linux/man/1-deweb/">deweb</a>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-deweb/">deweb</a>(1), <a href="/docs/linux/man/1-chkweb/">chkweb</a>(1)</b></p>
