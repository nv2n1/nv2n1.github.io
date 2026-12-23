---

title: "msxlint(1)"
name: "msxlint"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msxlint/"
description: "msxlint – detects incorrectly formatted notes lines in a MusiXTeX source file."
---

<p>msxlint – detects incorrectly formatted notes lines in a MusiXTeX source file.</p>
 <h2>SYNOPSIS</h2>
<p>msxlint [-v | --version | -h | --help]</p><p>msxlint [-d | --debug]... [infile[.tex]...]</p><p>If no infiles are specified, standard input is used.</p><h2>USAGE</h2>
<p>The format that notes commands are expected to match is determined by \instrumentnumber and \setstaffs commands, or uses of the \TransformNotes macro defined in musixtnt.tex (see musixdoc.pdf), or re-definitions of the \vnotes macro. Output consists of messages about format errors, with listings of the ill-formatted lines.</p>
 <h2>LIMITATIONS</h2>
<p>User-defined macros are not processed or expanded. Notes commands (\notes, \Notes, etc.) can have line breaks, but other commands must fit on one line.</p> <h2>SEE ALSO</h2>
<p><b>fixmsxpart</b>(1)</p>
<p>musixdoc.pdf</p>
 <h2>AUTHOR</h2>
<p>This program and manual page were written by Bob Tennent &lt;rdt@cs.queensu.ca&gt;.</p>
