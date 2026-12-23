---

title: "prepmx(1)"
name: "prepmx"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prepmx/"
description: "prepmx – preprocessor for PMX, easy music typesetting program"
---

<p>prepmx – preprocessor for PMX, easy music typesetting program</p> <h2>SYNOPSIS</h2>
<pre><code>prepmx [options] jobname [outdir/]
    [stylefile]</code></pre><h2>DESCRIPTION</h2>
<p><b>M-Tx</b> is an easy to use preprocessor language for the <b>PMX</b> music typesetting program, aimed at people who are not experts. For an easy example, have a look at the following example:</p>
<p> <br/> c2+ e4 g | b4d- c1 d c2 | <br/> c8 g+ e g c- g+ e g | d g f g c- g+ e g |</p>
<p>For syntax reference, please look at the M-Tx manual written by Dirk Laurie, the creator of the M-Tx language and the author of <b><a href="/docs/linux/man/1-prepmx/">prepmx</a></b>(1), its command-line utility.</p>
<p><b>prepmx</b> processes the file <i>jobname</i>.mtx to generate <i>jobname</i>.pmx. You can then process this file using the <b><a href="/docs/linux/man/1-pmxab/">pmxab</a></b>(1) command, which is a preprocessor for MusiXTeX.</p>
<p><i>outdir/</i> is the directory where `pmx' will put the final .tex file. Note that the trailing slash is mandatory. You can provide a <i>stylefile</i> for M-Tx. If omitted, the file `mtxstyle.txt' in the current directory is used, if there is one.</p> <h2>OPTIONS</h2>
<p>Options can also be specified in a `Options:' line in the preamble, which takes precedence over the command line.</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>disable unbeamVocal</dd> 
<dt><b>-c</b></dt> 
<dd>disable doChords</dd> 
<dt><b>-D</b></dt> 
<dd>enable debugMode</dd> 
<dt><b>-f</b></dt> 
<dd>enable solfaNoteNames</dd> 
<dt><b>-i</b></dt> 
<dd>enable ignoreErrors</dd> 
<dt><b>-m</b></dt> 
<dd>disable doLyrics</dd> 
<dt><b>-n</b></dt> 
<dd>enable instrumentNames</dd> 
<dt><b>-t</b></dt> 
<dd>disable doUptext</dd> 
<dt><b>-u</b></dt> 
<dd>disable uptextOnRests</dd> 
<dt><b>-v</b></dt> 
<dd>enable beVerbose</dd> 
<dt><b>-w</b></dt> 
<dd>enable pedanticWarnings</dd> 
<dt><b>-</b><i>n</i></dt> 
<dd>select Special Case <i>n</i></dd> 
<dt><b>-H</b></dt> 
<dd>print enabled status of all options</dd>
</dl> <h2>EXIT STATUS</h2>
<p>If no error was found, <b>prepmx</b> exits with return code 0. In case of an error, the line number of the processed line is returned. This may not always be the line containing the actual error. A return status of 10000 means that the input file was empty or could not be opened.</p> <h2>SEE ALSO</h2>
<p><b>M-Tx</b> User's Guide (mtxdoc.pdf) <br/> <a href="/docs/linux/man/1-pmxab/">pmxab</a>(1), <a href="/docs/linux/man/1-musixtex/">musixtex</a>(1)</p> <h2>AUTHORS</h2>
<p>prepmx was written by Dirk Laurie &lt;dirk.laurie@gmail.com&gt;. This manual page was written by Roland Stigge &lt;stigge@antcom.de&gt; for the Debian project. It was revised and extended by Nis Martensen &lt;nis.martensen@web.de&gt; and Bob Tennent &lt;rdt@cs.queensu.ca&gt;.</p>
