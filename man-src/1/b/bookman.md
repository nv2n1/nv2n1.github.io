---

title: "bookman(1)"
name: "bookman"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bookman/"
description: "bookman – Generate a book from man pages"
---

<p><b>bookman </b>- Generate a book from man pages</p> <h2>SYNOPSIS</h2>
<pre><code>bookman [-pPxn] [-o outfile] [-a author] [-d date] [-r release]
[-t title] [-v volume] [-c coverfile] [manfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>bookman</b> compiles a set of man pages files specified by <i>manfile</i> arguments, or if no <i>manfile</i> is given, filenames are read from standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-p</b></b></dt> 
<dd>PDF output format.</dd> 
<dt><b><b>-P</b></b></dt> 
<dd>Postscript output format.</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>X11 previewing, using <b><a href="/docs/linux/man/1-gxditview/">gxditview</a></b>(1).</dd> 
<dt><b><b>-n</b></b></dt> 
<dd>no format, output is direct gtroff intermediate format.</dd> 
<dt><b><b>-o</b> <i>outfile</i></b></dt> 
<dd>Output in file <i>outfile</i>. Default is standard output.</dd> 
<dt><b><b>-a</b> <i>author</i></b></dt> 
<dd>Set the <i>author</i>, on the cover page.</dd> 
<dt><b><b>-d</b> <i>date</i></b></dt> 
<dd>Set the <i>date</i> on the cover page.</dd> 
<dt><b><b>-r</b> <i>release</i></b></dt> 
<dd>Set the book name and <i>release</i> on the cover page.</dd> 
<dt><b><b>-t</b> <i>title</i></b></dt> 
<dd>Set the <i>title</i> on the cover page.</dd> 
<dt><b><b>-v</b> <i>volume</i></b></dt> 
<dd>Specify the name of the <i>volume</i>.</dd> 
<dt><b><b>-c</b> <i>coverfile</i></b></dt> 
<dd>Uses the file <i>coverfile</i> to generate the cover page, i.e. all pages preceding the table of content. <i>coverfile</i> must be in <b><a href="/docs/linux/man/7-groff_ms/">groff_ms</a></b>(7) format.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SOURCE_DATE_EPOCH</b></dt> 
<dd>Unix timestamp that is used for <i>date</i> in header instead of current <i>date</i>.</dd>
</dl> <h2>EXAMPLE</h2>
<p>To build a reference manual from section 2 man, do:</p>

<pre>    $ cd /usr/share/man/man2
    $ bookman -p -t 'Unix Reference Manual' * &gt;book.pdf
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b>mandoc</b>(7), <b><a href="/docs/linux/man/7-groff_ms/">groff_ms</a></b>(7), <b><a href="/docs/linux/man/1-groff/">groff</a></b>(1), <b><a href="/docs/linux/man/1-troff/">troff</a></b>(1), <b><a href="/docs/linux/man/1-grops/">grops</a></b>(1), <b><a href="/docs/linux/man/1-gxditview/">gxditview</a></b>(1), <b><a href="/docs/linux/man/1-ps2pdf/">ps2pdf</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Marc Vertes &lt;mvertes@free.fr&gt;</p>
