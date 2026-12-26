---

title: "mmroff(1)"
name: "mmroff"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmroff/"
description: "mmroff – reference- and PostScript inclusion-handling front end for GNU roff mm macro package"
---

<p>mmroff - reference- and PostScript inclusion-handling front end for GNU <i>roff mm</i> macro package</p> <h2>Synopsis</h2>
<table> <tr> <td><code>mmroff</code></td> <td>[<b>-x</b>] <i>groff-argument</i> ...</td> </tr>
</table><table> <tr> <td><code>mmroff</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>mmroff</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>mmroff</i> is a simple wrapper for <i>groff</i>, used to expand internal references in <i>mm</i> documents; see <i><a href="/docs/linux/man/7-groff_mm/">groff_mm</a></i>(7). It runs <i>groff</i> with the <b>-mm</b> option twice, first with <b>-z</b> and <b>-rRef=1</b> to populate reference and index files with their corresponding entries, and then without to produce the document. It also handles the inclusion of PostScript images with the <b>PIC</b> macro. Documents that do not use these features of <i>groff mm</i> (the <b>INITI</b>, <b>IND</b>, <b>INDP</b>, <b>INITR</b>, <b>SETR</b>, <b>GETHN</b>, <b>GETPN</b>, <b>GETR</b>, <b>GETST</b>, and <b>PIC</b> macros) do not require <i>mmroff</i>.</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>--version</b> shows version information; both exit afterward.</p>
<dl> 
<dt><b>-x</b></dt> 
<dd>Create or update the reference list file and exit.</dd>
</dl> <h2>Environment</h2>
<p>Normally, the path separator in environment variables ending with <i>PATH</i> is the colon; this may vary depending on the operating system. For example, Windows uses a semicolon instead.</p>
<dl> 
<dt><i>GROFF_BIN_PATH</i></dt> 
<dd>Locate <i>groff</i> commands in these directories, followed by those in <i>PATH</i>. If not set, the installation directory of GNU <i>roff</i> executables, <i>/usr/bin</i>, is searched before <i>PATH</i>.</dd>
</dl> <h2>Exit status</h2>
<p><i>mmroff</i> exits with status <b>0</b> if the <b>--help</b> or <b>--version</b> options were specified, or if <b>-x</b> was specified and the program successfully created or updated the reference list file. It exits with status <b>1</b> if it was unable to create necessary files. Otherwise, it exits with the status of <i>groff</i>.</p> <h2>Authors</h2>
<p><i>mmroff</i> was written by <a href="mailto:jh@axis.se">Jrgen Hgg</a> of Lund, Sweden.</p> <h2>See also</h2>
<p><i><a href="/docs/linux/man/7-groff_mm/">groff_mm</a></i>(7), <i><a href="/docs/linux/man/7-groff_mmse/">groff_mmse</a></i>(7) (only in Swedish locales), <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), <i><a href="/docs/linux/man/1-tbl/">tbl</a></i>(1), <i><a href="/docs/linux/man/1-pic/">pic</a></i>(1), <i><a href="/docs/linux/man/1-eqn/">eqn</a></i>(1)</p>
