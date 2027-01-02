---
title: "hare-tool(1)"
name: "hare-tool"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hare-tool/"
description: "hare-tool – run third-party Hare tools"
---

<p>hare-tool – run third-party Hare tools</p> <h2>SYNOPSIS</h2>
<pre><code>hare tool command [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p><b>hare tool</b> executes a third-party Hare tool named <i>command</i> with the given <i>arguments</i>.</p>
<p>Third-party tools are installed in the &quot;libexec&quot; directory that the toolchain was configured with, which is typically <i>/usr/libexec/hare</i>. Each is prefixed with &quot;hare-&quot;, so on a typical configuration, <b>hare tool example</b> will run <i>/usr/libexec/hare/hare-example</i>.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect <b>hare tool</b>'s execution:</p>

<table> <tr> <td><b>HARE_TOOLPATH</b></td> <td>The list of directories to search for tools within, as a colon-deliminated list of paths. If not provided, will use the above mentioned typical installation directory.</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>hare</b>(1)</p>
