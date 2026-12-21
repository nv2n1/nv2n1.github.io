---

title: "lexgrog(1)"
name: "lexgrog"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lexgrog/"
description: "lexgrog – parse header information in man pages"
---

<p>lexgrog – parse header information in man pages</p> <h2>SYNOPSIS</h2>
<pre><code>lexgrog [-m|-c] [-dfw?V] [-E
    encoding] file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>lexgrog</b> is an implementation of the traditional “groff guess” utility in <b>lex</b>. It reads the list of files on its command line as either man page source files or preformatted “cat” pages, and displays their name and description as used by <b>apropos</b> and <b>whatis</b>, the list of preprocessing filters required by the man page before it is passed to <b>nroff</b> or <b>troff</b>, or both.</p>
<p>If its input is badly formatted, <b>lexgrog</b> will print “parse failed”; this may be useful for external programs that need to check man pages for correctness. If one of <b>lexgrog</b>'s input files is “-”, it will read from standard input; if any input file is compressed, a decompressed version will be read automatically.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debugging information.</dd> 
<dt><b>-m</b>, <b>--man</b></dt> 
<dd>Parse input as man page source files. This is the default if neither <b>--man</b> nor <b>--cat</b> is given.</dd> 
<dt><b>-c</b>, <b>--cat</b></dt> 
<dd>Parse input as preformatted man pages (“cat pages”). <b>--man</b> and <b>--cat</b> may not be given simultaneously.</dd> 
<dt><b>-w</b>, <b>--whatis</b></dt> 
<dd>Display the name and description from the man page's header, as used by <b>apropos</b> and <b>whatis</b>. This is the default if neither <b>--whatis</b> nor <b>--filters</b> is given.</dd> 
<dt><b>-f</b>, <b>--filters</b></dt> 
<dd>Display the list of filters needed to preprocess the man page before formatting with <b>nroff</b> or <b>troff</b>.</dd> 
<dt><b>-E</b> <i>encoding</i>, <b>--encoding</b> <i>encoding</i></dt> 
<dd>Override the guessed character set for the page to <i>encoding</i>.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Usage error.</dd> 
<dt><b>2</b></dt> 
<dd><b>lexgrog</b> failed to parse one or more of its input files.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  $ lexgrog man.1
  man.1: &quot;man - an interface to the system reference manuals&quot;
  $ lexgrog -fw man.1
  man.1 (t): &quot;man - an interface to the system reference manuals&quot;
  $ lexgrog -c whatis.cat1
  whatis.cat1: &quot;whatis - display manual page descriptions&quot;
  $ lexgrog broken.1
  broken.1: parse failed</pre> <h2>WHATIS PARSING</h2>
<p><b>mandb</b> (which uses the same code as <b>lexgrog</b>) parses the <b>NAME</b> section at the top of each manual page looking for names and descriptions of the features documented in each. While the parser is quite tolerant, as it has to cope with a number of different forms that have historically been used, it may sometimes fail to extract the required information.</p>
<p>When using the traditional <i>man</i> macro set, a correct <b>NAME</b> section looks something like this:</p>
 <pre>.SH NAME
foo \- program to do something
</pre> <p>Some manual pagers require the ‘\-’ to be exactly as shown; <b>mandb</b> is more tolerant, but for compatibility with other systems it is nevertheless a good idea to retain the backslash.</p>
<p>On the left-hand side, there may be several names, separated by commas. Names containing whitespace will be ignored to avoid pathological behaviour on certain ill-formed <b>NAME</b> sections. The text on the right-hand side is free-form, and may be spread over multiple lines. If several features with different descriptions are being documented in the same manual page, the following form is therefore used:</p>
 <pre>.SH NAME
foo, bar \- programs to do something
.br
baz \- program to do nothing
</pre> <p>(A macro which starts a new paragraph, like <b>.PP</b>, may be used instead of the break macro <b>.br</b>.)</p>
<p>When using the BSD-derived <i>mdoc</i> macro set, a correct <b>NAME</b> section looks something like this:</p>
 <pre>.Sh NAME
.Nm foo
.Nd program to do something
</pre> <p>There are several common reasons why whatis parsing fails. Sometimes authors of manual pages replace ‘.SH NAME’ with ‘.SH MYPROGRAM’, and then <b>mandb</b> cannot find the section from which to extract the information it needs. Sometimes authors include a NAME section, but place free-form text there rather than ‘name \- description’. However, any syntax resembling the above should be accepted.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-apropos/">apropos</a></i>(1), <i><a href="/docs/linux/man/1-man/">man</a></i>(1), <i><a href="/docs/linux/man/1-whatis/">whatis</a></i>(1), <i><a href="/docs/linux/man/8-mandb/">mandb</a></i>(8)</p> <h2>NOTES</h2>
<p><b>lexgrog</b> attempts to parse files containing .so requests, but will only be able to do so correctly if the files are properly installed in a manual page hierarchy.</p> <h2>AUTHOR</h2>
<p>The code used by <b>lexgrog</b> to scan man pages was written by:</p>

<pre>Wilf. (G.Wilford@ee.surrey.ac.uk).
Fabrizio Polacco (fpolacco@debian.org).
Colin Watson (cjwatson@debian.org).</pre>
<p>Colin Watson wrote the current incarnation of the command-line front-end, as well as this man page.</p> <h2>BUGS</h2>
<p>https://gitlab.com/man-db/man-db/-/issues <br/> https://savannah.nongnu.org/bugs/?group=man-db</p>
