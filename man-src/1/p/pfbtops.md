---

title: "pfbtops(1)"
name: "pfbtops"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfbtops/"
description: "pfbtops – translate PostScript Printer Font Binary files to Printer Font ASCII"
---

<p>pfbtops - translate PostScript Printer Font Binary files to Printer Font ASCII</p> <h2>Synopsis</h2>
<table> <tr> <td><code>pfbtops</code></td> <td>[<i>pfb-file</i>]</td> </tr>
</table><table> <tr> <td><code>pfbtops</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>pfbtops</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>pfbtops</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>pfbtops</i> translates a PostScript Type 1 font in Printer Font Binary (PFB) format to Printer Font ASCII (PFA) format, splitting overlong lines in text packets into smaller chunks. If <i>pfb-file</i> is omitted, the PFB file will be read from the standard input stream. The PFA font will be written on the standard output stream. PostScript fonts for MS-DOS were historically supplied in PFB format. Use of a PostScript Type 1 font with <i>groff</i> requires conversion of its metrics (AFM file) to a <i>groff</i> font description file; see <i><a href="/docs/linux/man/1-afmtodit/">afmtodit</a></i>(1).</p>
<p>The <b>--help</b> option displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p> <h2>See also</h2>
<p><i><a href="/docs/linux/man/1-grops/">grops</a></i>(1), <i><a href="/docs/linux/man/1-gropdf/">gropdf</a></i>(1)</p>
