---
title: "ostree-admin-status(1)"
name: "ostree-admin-status"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-status/"
description: "ostree-admin-status – List deployments"
---

<p>ostree-admin-status – List deployments</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin status</code></pre><h2>DESCRIPTION</h2>
<p>Lists the deployments available to be booted into. Includes osname, the checksum followed by the deploy serial, and the refspec. An asterisk indicates the current booted deployment.</p> <h2>OPTIONS</h2>
<p><b>--sysroot</b>=&quot;PATH&quot;</p>
<p>Create a new OSTree sysroot at PATH</p>
<p><b>-V, --verify</b></p>
<p>Print the commit verification status</p>
<p><b>--json</b></p>
<p>Output in JSON format.</p>
<p><b>-S, --skip-signatures</b></p>
<p>Skip signatures in output</p>
<p><b>-D, --is-default</b></p>
<p>Output the string default if the default deployment is the booted one, not-default if we are booted in a non-default deployment (e.g. the user interactively chose a different entry in the bootloader menu, or the bootloader rolled back automatically, etc.). If we are not in a booted OSTree system, an error is returned.</p>
<p><b>-v, --verbose</b></p>
<p>Print debug information during command processing</p>
<p><b>--version</b></p>
<p>Print version information and exit</p> <h2>EXAMPLE</h2>
<p><b>$ ostree admin status</b></p>
 <pre>        * gnome-ostree 67e382b11d213a402a5313e61cbc69dfd5ab93cb07.0
            origin refspec: gnome-ostree/buildmain/x86_64-runtime
          gnome-ostree ce19c41036cc45e49b0cecf6b157523c2105c4de1c.0
            origin refspec: gnome-ostree/buildmain/x86_64-runtime</pre>
