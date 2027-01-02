---
title: "sbuild-unhold(1)"
name: "sbuild-unhold"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbuild-unhold/"
description: "sbuild-hold – hold packages in an sbuild chroot"
---

<p>sbuild-hold – hold packages in an sbuild chroot</p> <h2>SYNOPSIS</h2>
<pre><code>sbuild-hold [-h|--help | -V|--version] CHROOT [PACKAGE1 [PACKAGE2 [PACKAGEn]]]
sbuild-unhold [-h|--help | -V|--version] CHROOT [PACKAGE1 [PACKAGE2 [PACKAGEn]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>sbuild-hold</b> and <b>sbuild-unhold</b> set and unset the dpkg hold status for the specified packages, respectively.</p> <h2>OPTIONS</h2> <h3>Actions</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this manual.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.</dd>
</dl> <h3>Chroot and package selection</h3>
<dl> 
<dt><b>CHROOT</b></dt> 
<dd>The chroot to use. Note that ‘o’, ‘s’, ‘t’, ‘u’ and ‘e’ may be used as abbreviations for ‘oldstable’, ‘stable’, ‘testing’, ‘unstable’ and ‘experimental’, respectively.</dd> 
<dt><b>PACKAGE</b></dt> 
<dd>The packages for which the hold status is to be changed.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To hold the libc6 package in the <i>unstable</i> chroot:</p>
<p>% <b>sbuild-hold unstable libc6</b><b></b> <br/>
</p> <h2>AUTHORS</h2>
<pre>Roger Leigh.</pre> <h2>COPYRIGHT</h2>
<pre>Copyright © 2006–2007 Roger Leigh &lt;rleigh@debian.org&gt;.</pre> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1).</p>
