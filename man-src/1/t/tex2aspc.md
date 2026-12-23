---

title: "tex2aspc(1)"
name: "tex2aspc"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tex2aspc/"
description: "tex2aspc – converts conventional MusiXTeX scores to .aspc format for processing by autosp(1)."
---

<p>tex2aspc – converts conventional MusiXTeX scores to .aspc format for processing by <b><a href="/docs/linux/man/1-autosp/">autosp</a></b>(1).</p> <h2>SYNOPSIS</h2>
<p>tex2aspc [-v | --version | -h | --help]</p><p>tex2aspc infile[.tex] [outfile[.aspc]]</p><h2>DESCRIPTION</h2>
<p>This program re-factors (sequences of) conventional note-spacing commands (\notes \Notes \NOtes ...) in a measure into a single \anotes command. This is intended for &quot;legacy&quot; scores in order to take advantage of features only provided by <b><a href="/docs/linux/man/1-autosp/">autosp</a></b>(1), such as &quot;global&quot; skips and processing of TransformNotes commands.</p> <h2>LIMITATIONS</h2>
<p><b>tex2aspc</b> assumes that &amp; and | (rather than \nextinstrument and \nextstaff) are used to separate instruments and staffs.</p>
<p>User-defined macros are not processed or expanded.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autosp/">autosp</a></b>(1)</p>
<p>musixdoc.pdf</p> <h2>AUTHOR</h2>
<p>This program and manual page were written by Bob Tennent &lt;rdt@cs.queensu.ca&gt;.</p>
