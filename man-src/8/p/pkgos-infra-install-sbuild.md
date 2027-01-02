---
title: "pkgos-infra-install-sbuild(8)"
name: "pkgos-infra-install-sbuild"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pkgos-infra-install-sbuild/"
description: "pkgos-infra-install-sbuild – install a building environment to be used in OpenStack infra."
---

<p>pkgos-infra-install-sbuild – install a building environment to be used in OpenStack infra.</p>
 <h2>SYNOPSIS</h2>
<pre><code>pkgos-infra-install-sbuild</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgos-infra-install-sbuild</b> installs a building environment using sbuild as a builder for the &quot;gbp buildpackage&quot;. The sbuild chroot uses an union FS as this is the fastest backend, and that unionFS scratch disk is stored on tmpfs, as this is the fastest way to run sbuild.</p>
<p>This script is used within the upstream OpenStack infra using a nodepool and zuul deployment. It is not meant to be used by final users.</p>
 <h2>OPTIONS</h2>
<p>The <b>pkgos-infra-install-sbuild</b> does not take any options.</p>
 <h2>BUGS</h2>
<p>No known bugs.</p>
 <h2>AUTHOR</h2>
<p>Script is written by Thomas Goirand &lt;zigo@debian.org&gt;</p>
<dl> 
<dt>Man page is written by Andrii Kroshchenko &lt;akroshchenko@mirantis.com&gt;</dt> 

</dl>
