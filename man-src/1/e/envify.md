---
title: "envify(1)"
name: "envify"
section: "1"
letter: "e"
url: "/docs/linux/man/1-envify/"
description: "envify – execute a command in the environment saved with envstore"
---

<p><code>envify</code> – execute a command in the environment saved with envstore</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>envify</code></td> <td><var>command</var> [<var>args ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>envify</code> loads the environment saved by <code>envstore</code> and then executes <var>command</var>.</p>
<p>Any arguments specified afterwards will be passed to the command (as one would expect).</p> <h2>LIMITATIONS</h2>
<p>The envstore(1) limitations for null bytes apply here as well.</p> <h2>SEE ALSO</h2>
<p>envstore(1)</p>
