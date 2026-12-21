---
title: "shadowconfig(8)"
name: "shadowconfig"
section: "8"
letter: "s"
url: "/docs/linux/man/8-shadowconfig/"
description: "shadowconfig – turn shadow passwords on"
---

<p>shadowconfig - turn shadow passwords on</p> <h2>Synopsis</h2>
<table> <tr> <td><code>shadowconfig on</code></td> <td></td> </tr>
</table><h2>Description</h2>
<p><i>shadowconfig on</i> will turn shadow passwords on.</p> <h2>Errors</h2>
<p><b>shadowconfig</b> will print an error message and exit with a nonzero code if it finds anything awry. If that happens, you should correct the error and run it again. Turning shadow passwords on when they are already on is harmless.</p> <h2>Caveats</h2>
<p>Turning shadow passwords off using shadowconfig is not supported anymore.</p> <h2>See also</h2>
<p>Read <i>/usr/share/doc/passwd/README.Debian</i> for a brief introduction to shadow passwords and related features.</p>
