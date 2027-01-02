---
title: "htmltoc(1)"
name: "htmltoc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htmltoc/"
description: "htmltoc – add table of contents to HTML document"
---

<p>htmltoc – add table of contents to HTML document</p> <h2>SYNOPSIS</h2>
<pre><code>htmltoc [-2345] [file]</code></pre><h2>DESCRIPTION</h2>
<p><i>htmltoc</i> adds a table of contents to the HTML document named on the command line or provided as standard input. The table of contents is inserted between <b>&lt;tableofcontents&gt;</b> and <b>&lt;/tableofcontents&gt;,</b> which must appear on lines by themselves. Any text between those two markers is <i>discarded.</i> These markers are inserted automatically by the <i>sl2h</i>(1) filter.</p>
<p>The table of contents includes only headers at levels 2, 3, 4, and 5. This can be changed by using a command-line option, e.g., <b>-123456789P to include all possible headers.</b></p> <h2>BUGS</h2>
<p><i>htmltoc</i> can't cope with a header that is split across multiple lines, even though this is legal HTML.</p> <h2>SEE ALSO</h2>
<p><i>nowebfilters</i>(7), <i>sl2h</i>(1)</p> <h2>VERSION</h2>
<p>This man page is from <i>noweb</i> version 2.12.</p> <h2>AUTHOR</h2>
<p>Norman Ramsey, Tufts University. Internet address <b>Norman.Ramsey@tufts.edu</b>. <br/> Noweb home page at <b>http://www.cs.tufts.edu/~nr/noweb</b>.</p>

<p>Stephen Parker provided a preliminary version.</p>
