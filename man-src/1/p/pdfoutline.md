---

title: "pdfoutline(1)"
name: "pdfoutline"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfoutline/"
description: "pdfoutline – add outlines (aka bookmarks) to PDF files"
---

<p>pdfoutline – add outlines (aka bookmarks) to PDF files</p>
 <h2>SYNOPSIS</h2>
<pre><code>pdfoutline input.pdf outlines.txt output.pdf</code></pre><h2>DESCRIPTION</h2>
<p><b>pdfoutline</b> reads input file given as first argument, adds outlines from text file given as second argument, and saves result to file with name given as third argument.</p>
<p>File with outlines information should consist of lines in the following format: <br/>
</p> <pre><i>&lt;level&gt;</i> <i>&lt;page&gt;</i> Outline text</pre> <p><i>&lt;level&gt;</i> and <i>&lt;page&gt;</i> should be integers. Each field should be separated by exactly one space symbol. All values for <i>&lt;level&gt;</i> should be greater or equal than that of the first line. Page numeration starts with 1.</p>
<p>Outlines file can contain comments that start with # in first column. Comments and empty lines are ignored. The text is expected to be in UTF-8 encoding.</p> <h2>OPTIONS</h2>
<p><b>pdfoutline</b> accepts no options.</p> <h2>EXAMPLES</h2>
<p>Here is example of outlines data file: <br/>
</p> <pre>0 1 Document title
1 1 Chapter 1
2 1 Chapter 1.1
2 2 Chapter 1.2
1 3 Chapter 2</pre> <p>Using this file will result in outlines like the following: <br/>
</p> <pre>Document title
+-Chapter 1
| +-Chapter 1.1
| +-Chapter 1.2
+-Chapter 2</pre> <h2>BUGS</h2>
<p>Due to a bug in Perl library <b>PDF::API2 v2.039</b> and earlier, some Unicode characters are handled incorrectly and cause outline string corruptions. For example, everything after the CJK character U+4E0A (上) will get corrupted in the PDF output because its UTF-16 encoding contains byte 0x0A, which happens to be an ASCII newline character.</p>
<p>For user convenience, this <b>pdfoutline</b> version includes a workaround that should allow flawless operation down to <b>PDF::API2 v2.034</b>. Users of even earlier versions should upgrade <b>PDF::API2</b>.</p> <h2>AUTHOR</h2>
<p><b>pdfoutline</b> author is Ievgenii Meshcheriakov &lt;eugen@debian.org&gt; <br/> <b>pdfoutline</b> is part of <b>fntsample</b> and can be downoaded from &lt;https://github.com/eugmes/fntsample&gt;.</p>
