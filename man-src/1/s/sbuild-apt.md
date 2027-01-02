---
title: "sbuild-apt(1)"
name: "sbuild-apt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbuild-apt/"
description: "sbuild-apt – run apt-get or apt-cache in an sbuild chroot"
---

<p>sbuild-apt – run apt-get or apt-cache in an sbuild chroot</p> <h2>SYNOPSIS</h2>
<pre><code>sbuild-apt [-h|--help | -V|--version] CHROOT (apt-get|apt-cache) [ARG1 [ARG2 [ARGn...]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>sbuild-apt</b> runs <b>apt-get</b>(1) or <b>apt-cache</b>(1) inside the specified chroot, along with any additional arguments.</p> <h2>OPTIONS</h2> <h3>Actions</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this manual.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.</dd>
</dl> <h3>Chroot selection</h3>
<dl> 
<dt><b>CHROOT</b></dt> 
<dd>The chroot to run the command in. Note that ‘o’, ‘s’, ‘t’, ‘u’ and ‘e’ may be used as abbreviations for ‘oldstable’, ‘stable’, ‘testing’, ‘unstable’ and ‘experimental’, respectively.</dd>
</dl> <h3>APT options</h3>
<dl> 
<dt><b>apt-get</b></dt> 
<dd>Run apt-get.</dd> 
<dt><b>apt-cache</b></dt> 
<dd>Run apt-cache.</dd> 
<dt><b>ARG</b></dt> 
<dd>Additional arguments to pass to apt-get or apt-cache.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To update the APT package lists in the <i>unstable</i> chroot:</p>
<p>% <b>sbuild-apt unstable apt-get update</b><b></b></p>
<p>Note that <b>sbuild-update</b>(1) is a more convenient method for doing the above.</p> <h2>AUTHORS</h2>
<pre>Roger Leigh.</pre> <h2>COPYRIGHT</h2>
<pre>Copyright © 2006–2008 Roger Leigh &lt;rleigh@debian.org&gt;.</pre> <h2>SEE ALSO</h2>
<p><b>apt-cache</b>(1), <b>apt-get</b>(1), <b>sbuild</b>(1), <b>sbuild-update</b>(1), <b>sbuild-upgrade</b>(1).</p>
