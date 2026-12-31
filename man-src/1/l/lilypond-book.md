---

title: "lilypond-book(1)"
name: "lilypond-book"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lilypond-book/"
description: "lilypond-book – manual page for lilypond-book 2.24.4"
---

<p>lilypond-book – manual page for lilypond-book 2.24.4</p> <h2>SYNOPSIS</h2>
<pre><code>lilypond-book [OPTION]... FILE</code></pre><h2>DESCRIPTION</h2>
<p>Process LilyPond snippets in hybrid HTML, LaTeX, texinfo or DocBook document.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b>, <b>--filter</b>=<i>FILTER</i></dt> 
<dd>pipe snippets through FILTER [default: `convert-ly <b>-n</b> -']</dd> 
<dt><b>-f</b>, <b>--format</b>=<i>FORMAT</i></dt> 
<dd>use output format FORMAT (texi [default], texi-html, latex, html, docbook)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help and exit</dd> 
<dt><b>-I</b>, <b>--include</b>=<i>DIR</i></dt> 
<dd>add DIR to include path</dd> 
<dt><b>--info-images-dir</b>=<i>DIR</i></dt> 
<dd>format Texinfo output so that Info will look for images of music in DIR</dd> 
<dt><b>--left-padding</b>=<i>PAD</i></dt> 
<dd>pad left side of music to align music in spite of uneven bar numbers (in mm) [default: 3.0]</dd> 
<dt><b>--lily-loglevel</b>=<i>LOGLEVEL</i></dt> 
<dd>print lilypond log messages according to LOGLEVEL [default: none]</dd> 
<dt><b>--lily-output-dir</b>=<i>DIR</i></dt> 
<dd>write lily-XXX files to DIR, link into <b>--output</b> dir</dd> 
<dt><b>-l</b>, <b>--loglevel</b>=<i>LOGLEVEL</i></dt> 
<dd>print log messages according to LOGLEVEL (NONE, ERROR, WARNING, PROGRESS [default], DEBUG)</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>DIR</i></dt> 
<dd>write output to DIR</dd> 
<dt><b>-P</b>, <b>--process</b>=<i>COMMAND</i></dt> 
<dd>process ly_files using COMMAND FILE...</dd> 
<dt><b>--redirect-lilypond-output</b></dt> 
<dd>redirect the lilypond output</dd> 
<dt><b>-s</b>, <b>--safe</b></dt> 
<dd>removed; using this option results in an error</dd> 
<dt><b>--skip-lily-check</b></dt> 
<dd>do not fail if no lilypond output is found</dd> 
<dt><b>--skip-png-check</b></dt> 
<dd>do not fail if no PNG images are found for EPS files</dd> 
<dt><b>--use-source-file-names</b></dt> 
<dd>write snippet output files with the same base name as their source file</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>be verbose</dd> 
<dt><b>--version</b></dt> 
<dd>show version number and exit</dd> 
<dt><b>-w</b>, <b>--warranty</b></dt> 
<dd>show warranty and copyright</dd>
</dl> <h3>Options only for the latex and texinfo backends:</h3>
<dl> 
<dt><b>--latex-program</b>=<i>PROG</i></dt> 
<dd>run executable PROG instead of latex or, in case <b>--pdf</b> option is set, instead of pdflatex</dd> 
<dt><b>--texinfo-program</b>=<i>PROG</i></dt> 
<dd>run executable PROG instead of texi2pdf</dd> 
<dt><b>--pdf</b></dt> 
<dd>create PDF files for use with pdftex</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>$ lilypond-book --filter=&quot;tr '[a-z]' '[A-Z]'&quot; BOOK <br/> $ lilypond-book -F &quot;convert-ly --no-version --from=2.0.0 -&quot; BOOK <br/> $ lilypond-book --process='lilypond -I include' BOOK</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs via bug-lilypond@gnu.org</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>lilypond-book</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lilypond-book</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info lilypond-book</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
