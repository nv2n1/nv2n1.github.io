---

title: "chktex(1)"
name: "chktex"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chktex/"
description: "chktex – finds typographic errors in LaTeX."
---

<p> chktex &#8211; finds typographic errors in LaTeX. </p>
<h2>SYNOPSIS</h2>
<p> <code>chktex</code> <i>[-hiqrW] [-v[0-&#8230;]] [-l &lt;rcfile&gt;] [-[wemn] &lt;[1-42]|all&gt;]</i> <i>[-d[0-&#8230;]] [-p &lt;name&gt;] [-o &lt;outfile&gt;] [-[btxgI][0|1]]</i> <code>file1 file2 &#8230;</code></p>
<h2>DESCRIPTION</h2>
<p> <i>chktex</i> finds typographic errors in <i>LaTeX</i></p>
<h2>OPTIONS</h2>
<p> Miscellaneous options:</p>
<dl>
<dt><code>-h --help</code></dt>
<dd> Print a help screen.</dd>
<dt><code>-i --license</code></dt>
<dd> Show distribution information.</dd>
<dt><code>-l --localrc</code></dt>
<dd> Read local .chktexrc formatted file.</dd>
<dt><code>-d --debug</code></dt>
<dd> Debug information. Give it a number.</dd>
<dt><code>-r --reset</code></dt>
<dd> Reset settings to default.</dd></dl>
<p> Muting warning messages:</p>
<dl>
<dt><code>-w --warnon</code></dt>
<dd> Makes msg # given a warning and turns it on.</dd>
<dt><code>-e --erroron</code></dt>
<dd> Makes msg # given an error and turns it on.</dd>
<dt><code>-m --msgon</code></dt>
<dd> Makes msg # given a message and turns it on.</dd>
<dt><code>-n --nowarn</code></dt>
<dd> Mutes msg # given.</dd>
<dt><code>-L --nolinesupp</code></dt>
<dd> Do not allow per-line suppressions. These are TeX comments of the form <i>% chktex ##.</i> </dd>
</dl>
<p> Output control flags:</p>
<dl>
<dt><code>-v --verbosity</code></dt>
<dd> How errors are displayed. Default 1, 0=Less, 2=Fancy, 3=lacheck.</dd>
<dt><code>-V --pipeverb</code></dt>
<dd> How errors are displayed when stdout != tty. Defaults to the same as -v.</dd>
<dt><code>-s --splitchar</code></dt>
<dd> String used to split fields when doing -v0</dd>
<dt><code>-o --output</code></dt>
<dd> Redirect error report to a file.</dd>
<dt><code>-q --quiet</code></dt>
<dd> Shuts up about version information.</dd>
<dt><code>-p --pseudoname</code></dt>
<dd> Input file-name when reporting.</dd>
<dt><code>-f --format</code></dt>
<dd> Format to use for output </dd>
</dl>
<p> Boolean switches (1 -&gt; enables / 0 -&gt; disables):</p>
<dl>
<dt><code>-b --backup</code></dt>
<dd> Backup output file.</dd>
<dt><code>-x --wipeverb</code></dt>
<dd> Ignore contents of `erb&#8217; commands.</dd>
<dt><code>-g --globalrc</code></dt>
<dd> Read global .chktexrc file.</dd>
<dt><code>-I --inputfiles</code></dt>
<dd> Execute \input statements.</dd>
<dt><code>-H --headererr</code></dt>
<dd> Show errors found in front of egin{document}</dd></dl>
<dl>
<dt><code>-W --version</code></dt>
<dd> Version information </dd>
</dl>
<p> If no LaTeX files are specified on the command line, we will read from stdin. For explanation of warning/error messages, please consult the main document /usr/share/doc/chktex/ChkTeX.dvi.gz. </p>
<h2>DISTRIBUTION</h2>
<p> Copyright (C) 1996 Jens T. Berger Thielemann </p>
<p> This program is free software; you can redistribute it and/or modify it under the terms of the <i>GNU General Public License</i> as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. </p>
<p> This program is distributed in the hope that it will be useful, but <code>WITHOUT ANY WARRANTY;</code> without even the implied warranty of <code>MERCHANTABILITY</code> or <code>FITNESS FOR A PARTICULAR PURPOSE.</code> See the <i>GNU General Public License</i> for more details. </p>
<p> You should have received a copy of the <code>GNU General Public License</code> along with this program; if not, write to the <i>Free Software Foundation, Inc.,</i> 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA </p>
<h2>ENVIRONMENT</h2>
<p> No environment variables are used.</p>
<h2>FILES</h2>
<p> None.</p>
<h2>AUTHOR</h2>
<p> Jens T. Berger Thielemann, <i>&lt;jensthi [at] ifi.uio.no&gt;</i> </p>
<p> This manual page was cobbled together by Clint Adams &lt;schizo [at] debian.org&gt;, based on the output of &quot;chktex &#8211;help&quot; and <a href="/docs/linux/man/1-deweb/">deweb</a>(1).</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-deweb/">deweb</a>(1), <a href="/docs/linux/man/1-chkweb/">chkweb</a>(1)</code> </p>
