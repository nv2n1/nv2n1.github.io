---
title: "nodefs(1)"
name: "nodefs"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nodefs/"
description: "nodefs – find definitions in noweb file"
---

<p>nodefs – find definitions in noweb file</p> <h2>SYNOPSIS</h2>
<pre><code>nodefs [-auto lang] [-showauto] file ...</code></pre><h2>DESCRIPTION</h2>
<p><i>nodefs</i> is an auxiliary tool that produces output for use with the <b>-indexfrom</b> option of <i>noweave</i>(1). <i>nodefs</i> searches a <i>noweb</i> file for identifier definitions, printing the identifiers on standard output, one per line. If the <b>-auto <i>lang</i></b> option is given, <i>nodefs</i> tries to discover definitions automatically, assuming the program is written in language <i>lang</i>. The <b>-showauto</b> option displays permissible values of <i>lang</i>, which vary but may include <b>tex</b> or <b>icon</b>.</p>
<p>For a complete description of using <i>nodefs</i> together with <i>noweave</i>(1) and <i>noindex</i>(1), see the man page for <i>noindex</i>(1).</p> <h2>SEE ALSO</h2>
<p><i>noweave</i>(1), <i>noweb</i>(1), <i>noindex</i>(1)</p> <h2>VERSION</h2>
<p>This man page is from <i>noweb</i> version 2.12.</p> <h2>AUTHOR</h2>
<p>Norman Ramsey, Tufts University. Internet address <b>Norman.Ramsey@tufts.edu</b>. <br/> Noweb home page at <b>http://www.cs.tufts.edu/~nr/noweb</b>.</p>
