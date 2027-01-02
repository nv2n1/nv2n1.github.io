---
title: "mgpembed(1)"
name: "mgpembed"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mgpembed/"
description: "mgpembed – generate an embedded MagicPoint file"
---

<p><code>mgpembed</code> – generate an embedded MagicPoint file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mgpembed</code></td> <td>[<code>-o</code> <var>outfile</var>] <var>mgpfile</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mgpembed</code> is a converter from a MagicPoint file <var>mgpfile</var> to a embedded MagicPoint file. A embedded MagicPoint file is suitable to give a presentation file to other guys via Email or via Web because external references (except shell commands) are resolved. <code>-o</code> option specifies that the output will be saved to <var>outfile</var>. Otherwise, the standard output is used.</p> <h2>SEE ALSO</h2>
<p>mgp(1)</p>
