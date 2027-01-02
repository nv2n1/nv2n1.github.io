---
title: "hvol(1)"
name: "hvol"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hvol/"
description: "hvol – display or change the current HFS volume"
---

<p>hvol – display or change the current HFS volume</p> <h2>SYNOPSIS</h2>
<pre><code>hvol [volume-or-path]</code></pre><h2>DESCRIPTION</h2>
<p>With no arguments, <b>hvol</b> displays the name and path to the &quot;current&quot; HFS volume as well as the names and paths of all previously mounted (&quot;known&quot;) volumes.</p>
<p>With an argument, <b>hvol</b> changes the current volume to be the one specified. Either the name of the volume or the path to its UNIX source can be specified. The volume must have been previously mounted using <b>hmount</b>.</p>
<p>A separate &quot;current working directory&quot; is maintained for each mounted volume. This information is kept in a file named <i>.hcwd</i> in the user's home directory.</p> <h2>SEE ALSO</h2>
<p>hfsutils(1), hmount(1), humount(1)</p> <h2>FILES</h2>
<p>$HOME/.hcwd</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
