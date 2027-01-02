---
title: "kmscon-launch-gui(1)"
name: "kmscon-launch-gui"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmscon-launch-gui/"
description: "kmscon-launch-gui – Launch graphical sessions from kmscon TTY session"
---

<p>kmscon-launch-gui – Launch graphical sessions from kmscon TTY session</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kmscon-launch-gui</code></td> <td>[<i>argument</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>kmscon-launch-gui</b> can be used to launch graphical sessions from within kmscon TTY sessions.</p>
<p>For example, instead of calling:</p>

<pre>$<b> startx</b>
</pre><p>The user should use the following command instead within kmscon-enabled TTY:</p>

<pre>$<b> kmscon-launch-gui startx</b>
</pre><h2>BUGS</h2>
<p><b>kmscon-launch-gui</b> may have bugs. Please report any bugs you encountered back to kmscon upstream.</p> <h2>SEE ALSO</h2>
<p><b>kmscon</b>(1)</p>
