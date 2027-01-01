---

title: "convert-ly(1)"
name: "convert-ly"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convert-ly/"
description: "convert-ly – manual page for convert-ly 2.24.4"
---

<p>convert-ly – manual page for convert-ly 2.24.4</p> <h2>SYNOPSIS</h2>
<pre><code>convert-ly [OPTION]... FILE</code></pre><h2>DESCRIPTION</h2>
<p>Update LilyPond input to newer version. By default, update from the version taken from the \version command, to the current LilyPond version. If FILE is `-', read from standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help and exit</dd> 
<dt><b>-f</b>, <b>--from</b>=<i>VERSION</i></dt> 
<dd>start from VERSION [default: \version found in file]</dd> 
<dt><b>-e</b>, <b>--edit</b></dt> 
<dd>edit in place</dd> 
<dt><b>-l</b>, <b>--loglevel</b>=<i>LOGLEVEL</i></dt> 
<dd>Print log messages according to LOGLEVEL (NONE, ERROR, WARNING, PROGRESS (default), DEBUG)</dd> 
<dt><b>-n</b>, <b>--no-version</b></dt> 
<dd>do not add \version command if missing</dd> 
<dt><b>-c</b>, <b>--current-version</b></dt> 
<dd>force updating \version number to 2.24.4</dd> 
<dt><b>-d</b>, <b>--diff-version-update</b></dt> 
<dd>only update \version number if file is modified</dd> 
<dt><b>-s</b>, <b>--show-rules</b></dt> 
<dd>show rules [default: <b>-f</b> 0, <b>-t</b> 2.24.4]</dd> 
<dt><b>-t</b>, <b>--to</b>=<i>VERSION</i></dt> 
<dd>convert to VERSION [default: 2.24.4]</dd> 
<dt><b>-b</b>, <b>--backup-numbered</b></dt> 
<dd>make a numbered backup [default: filename.ext~]</dd> 
<dt><b>-w</b>, <b>--warranty</b></dt> 
<dd>show warranty and copyright</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>$ convert-ly -e old.ly <br/> $ convert-ly --from=2.3.28 --to=2.5.21 foobar.ly &gt; foobar-new.ly</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs via bug-lilypond@gnu.org</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>convert-ly</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>convert-ly</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info convert-ly</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
