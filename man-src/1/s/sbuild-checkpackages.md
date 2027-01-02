---
title: "sbuild-checkpackages(1)"
name: "sbuild-checkpackages"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbuild-checkpackages/"
description: "sbuild-checkpackages – check the package list in a sbuild chroot against a reference list"
---

<p>sbuild-checkpackages – check the package list in a sbuild chroot against a reference list</p> <h2>SYNOPSIS</h2>
<pre><code>sbuild-checkpackages [-h|--help | -V|--version | -l|--list | -s|--set] CHROOT</code></pre><h2>DESCRIPTION</h2>
<p><b>sbuild-checkpackages</b> compares the package list in an sbuild chroot (dpkg status file) against a reference list of packages. The differences between the two lists are displayed, showing the changes to remove and install in order to return the chroot to match the reference list.</p>
<p>The reference list may be set from the dpkg status file; this must be done initially in order to have a baseline reference for comparison. The chroot should only include <b>essential</b> and <b>build-essential</b> packages, plus the extra packages that sbuild needs such as <b>fakeroot</b>.</p> <h2>OPTIONS</h2> <h3>Actions</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this manual.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List the differences between the installed packages and the reference file.</dd> 
<dt><b>-s</b>, <b>--set</b></dt> 
<dd>Set the reference file from the currently installed package list.</dd>
</dl> <h3>Chroot selection</h3>
<dl> 
<dt><b>CHROOT</b></dt> 
<dd>The chroot to use. Note that ‘o’, ‘s’, ‘t’, ‘u’ and ‘e’ may be used as abbreviations for ‘oldstable’, ‘stable’, ‘testing’, ‘unstable’ and ‘experimental’, respectively.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To set the reference file in the <i>unstable</i> chroot:</p>
<p>% <b>sbuild-checkpackages unstable --set</b><b></b> <br/>
</p>
<p>To show the differences in the <i>unstable</i> chroot:</p>
<p>% <b>sbuild-checkpackages unstable --list</b><b></b> <br/>
</p> <h2>AUTHORS</h2>
<pre>Roger Leigh.</pre> <h2>COPYRIGHT</h2>
<pre>Copyright © 2006–2008 Roger Leigh &lt;rleigh@debian.org&gt;.</pre> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1).</p>
