---

title: "isutf8(1)"
name: "isutf8"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isutf8/"
description: "isutf8 – check whether files are valid UTF-8"
---

<p>isutf8 – check whether files are valid UTF-8</p> <h2>SYNOPSIS</h2>
<pre><code>isutf8 [-hqliv] [--help] [--quiet]
    [--list] [--invert] [--verbose] [[file...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>isutf8</b> checks whether files are syntactically valid UTF-8. Input is either files named on the command line, or the standard input. Notices about files with invalid UTF-8 are printed to standard output.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Print out a help summary.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Don't print messages telling which files are invalid UTF-8, merely indicate it with the exit status.</p>
<p><b>-l</b>, <b>--list</b></p>
<p>Print only the names of files containing invalid UTF-8.</p>
<p><b>-i</b>, <b>--invert</b></p>
<p>Invert the selection: list UTF-8 compatible files.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Also print an hexdump-like view of the error and some context.</p> <h2>EXIT STATUS</h2>
<p>If the file is valid UTF-8, the exit status is zero. If the file is not valid UTF-8, or there is some error, the exit status is non-zero.</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius, Julien Palard</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-utf8/">utf8</a></b>(7)</p>
