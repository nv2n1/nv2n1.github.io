---
title: "sbuild-destroychroot(8)"
name: "sbuild-destroychroot"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sbuild-destroychroot/"
description: "sbuild-destroychroot – destroy sbuild chroot"
---

<p>sbuild-destroychroot – destroy sbuild chroot</p> <h2>SYNOPSIS</h2>
<pre><code>sbuild-destroychroot [-h|--help | -V|--version] CHROOT</code></pre><h2>DESCRIPTION</h2>
<p><b>sbuild-destroychroot</b> instructs the user which commands to run to remove a chroot as it was created by <b>sbuild-createchroot</b>. This command will not make any changes to the system by itself.</p> <h2>OPTIONS</h2> <h3>Actions</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this manual.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.</dd>
</dl> <h3>Chroot selection</h3>
<dl> 
<dt><b>CHROOT</b></dt> 
<dd>The chroot to use. Note that ‘o’, ‘s’, ‘t’, ‘u’ and ‘e’ may be used as abbreviations for ‘oldstable’, ‘stable’, ‘testing’, ‘unstable’ and ‘experimental’, respectively.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To receive instructions on how to remove an <i>unstable</i> chroot:</p>
<p>% <b>sbuild-destroychroot unstable</b><b>↵</b> <br/>
</p> <h2>AUTHORS</h2>
<pre>Johannes Schauer Marin Rodrigues.</pre> <h2>COPYRIGHT</h2>
<pre>Copyright © 2016 Johannes Schauer Marin Rodrigues &lt;josch@debian.org&gt;.</pre> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1).</p>
