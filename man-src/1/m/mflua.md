---

title: "mflua(1)"
name: "mflua"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mflua/"
description: "MFLua – manual page for MFLua 2.71828182-1.0.1-alpha (TeX Live 2026)"
---

<p>MFLua – manual page for MFLua 2.71828182-1.0.1-alpha (TeX Live 2026)</p> <h2>SYNOPSIS</h2>
<pre><code>mflua [OPTION]... [MFNAME[.mf]] [COMMANDS]
mflua [OPTION]... RST-LINE
mflua [OPTION]... &amp;BASE ARGS</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Run MFLua on MFNAME, usually creating MFNAME.tfm and MFNAME.NNNNgf, where NNNN is the resolution of the specified mode (2602 by default). Any following COMMANDS are processed as Metafont input, after MFNAME is read. If the first line of MFNAME is %&amp;BASE, and BASE is an existing .base file, use it. Else use `NAME.base', where NAME is the program invocation name, most commonly `mf'.</dd> 
 
<dd>Alternatively, if the first non-option argument begins with a backslash, interpret all non-option arguments as a line of Metafont input.</dd> 
 
<dd>Alternatively, if the first non-option argument begins with a &amp;, the next word is taken as the BASE to read, overriding all else. Any remaining arguments are processed as above.</dd> 
 
<dd>If no arguments or options are specified, prompt for input.</dd>
</dl>
<p><b>-base</b>=<i>BASENAME</i> use BASENAME instead of program name or a %&amp; line [-no]-file-line-error disable/enable file:line:error style messages <b>-halt-on-error</b> stop processing at the first error <b>-ini</b> be inimf, for dumping bases; this is implicitly</p>
<dl> 
 
<dd>true if the program name is `inimf'</dd>
</dl>
<p><b>-interaction</b>=<i>STRING</i> set interaction mode (STRING=batchmode/nonstopmode/</p>
<dl> 
 
<dd>scrollmode/errorstopmode)</dd>
</dl>
<p><b>-jobname</b>=<i>STRING</i> set the job name to STRING <b>-kpathsea-debug</b>=<i>NUMBER</i> set path searching debugging flags according to</p>
<dl> 
 
<dd>the bits of NUMBER</dd>
</dl>
<p>[-no]-mktex=FMT disable/enable mktexFMT generation (FMT=mflua) <b>-output-directory</b>=<i>DIR</i> use existing DIR as the directory to write files in [-no]-parse-first-line disable/enable parsing of first line of input file <b>-progname</b>=<i>STRING</i> set program (and base) name to STRING <b>-recorder</b> enable filename recorder <b>-translate-file</b>=<i>TCXNAME</i> use the TCX file TCXNAME <b>-8bit</b> make all characters printable by default <b>-help</b> display this help and exit <b>-version</b> output version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Email bug reports to luigi.scarso@gmail.com.</p>
<p>kpathsea version 6.4.2 <br/> Copyright 2026 L. Scarso. <br/> There is NO warranty. Redistribution of this software is covered by the terms of both the MFLua copyright and the Lesser GNU General Public License. <br/> For more information about these matters, see the file named COPYING and the MFLua source. <br/> Primary author of MFLua: L. Scarso.</p>
