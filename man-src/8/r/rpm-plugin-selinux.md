---
title: "rpm-plugin-selinux(8)"
name: "rpm-plugin-selinux"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpm-plugin-selinux/"
description: "rpm-plugin-selinux – SELinux plugin for the RPM Package Manager"
---

<p>rpm-plugin-selinux – SELinux plugin for the RPM Package Manager</p> <h2>DESCRIPTION</h2>
<p>The plugin sets SELinux contexts for installed files and executed scriptlets. It needs SELinux to be enabled to work but will work in both enforcing and permissive mode.</p> <h2>CONFIGURATION</h2>
<p>The plugin can be disabled temporarily by passing <b>--nocontexts</b> at the <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) command line or setting the transaction flag <b>RPMTRANS_FLAG_NOCONTEXTS</b> in the API.</p>
<p>See <b>rpm-plugins</b>(8) on how to control plugins in general.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm-plugins</b>(8)</p>
