---
title: "ruscreen(1)"
name: "ruscreen"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ruscreen/"
description: "rscreen – monitor and restart remote screen session"
---

<p>rscreen – monitor and restart remote screen session</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rscreen</code></td> <td>[<i>autossh</i> or <i>ssh options</i>] &lt;[<i>user</i>@]<i>host</i>&gt;</td> </tr>
</table><table> <tr> <td><code>ruscreen</code></td> <td>[<i>autossh</i> or <i>ssh options</i>] &lt;[<i>user</i>@]<i>host</i>&gt;</td> </tr>
</table><table> <tr> <td><code>rtmux</code></td> <td>[<i>autossh</i> or <i>ssh options</i>] &lt;[<i>user</i>@]<i>host</i>&gt;</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>rscreen</b>/<b>ruscreen</b>/<b>rtmux</b> is a script to use <b>autossh</b> to open up a remote <b>screen</b>, <b>screen -U</b> or <b>tmux</b> session, or reconnect to an existing one.</p>
<p>Based on autossh's original <b>rscreen</b> example script as installed on Debian systems into <i>/usr/share/doc/autossh/examples/rscreen</i>, but with more generally usable defaults.</p>
<p><b>ruscreen</b> and <b>rtmux</b> are just symbolic links to the <b>rscreen</b> script and the script checks under which name it has been called.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/1-autossh/">autossh</a></b>(1), <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1), <b><a href="/docs/linux/man/1-tmux/">tmux</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p><b>rscreen</b> was written by Carson Harding (2002) and Axel Beckert (2011).</p>
 <h2>COPYRIGHT</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are freely permitted.</p>
