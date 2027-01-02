---
title: "humount(1)"
name: "humount"
section: "1"
letter: "h"
url: "/docs/linux/man/1-humount/"
description: "humount – remove an HFS volume from the list of known volumes"
---

<p>humount – remove an HFS volume from the list of known volumes</p> <h2>SYNOPSIS</h2>
<pre><code>humount [volume-name-or-path]</code></pre><h2>DESCRIPTION</h2>
<p><b>humount</b> is used to forget about an HFS volume previously mounted with <b>hmount</b>. Either the volume's name or the UNIX path to the volume may be used to specify the volume. If no name or path is given, the current volume is assumed.</p> <h2>NOTES</h2>
<p>It is not strictly necessary to use this command. It does not affect any physical volumes; it only updates the file named <i>.hcwd</i> in the user's home directory used to keep track of the currently known HFS volumes.</p> <h2>SEE ALSO</h2>
<p>hfsutils(1), hmount(1)</p> <h2>FILES</h2>
<p>$HOME/.hcwd</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
