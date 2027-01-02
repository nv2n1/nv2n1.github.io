---
title: "ostree-admin-undeploy(1)"
name: "ostree-admin-undeploy"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-undeploy/"
description: "ostree-admin-undeploy – Delete deployment at a given index"
---

<p>ostree-admin-undeploy – Delete deployment at a given index</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin undeploy {INDEX}</code></pre><h2>DESCRIPTION</h2>
<p>Deletes the deployment at INDEX. INDEX must be in range and not reference the currently booted deployment.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree admin status</b></p>
 <pre>        * gnome-ostree 67e382b11d213a402a5313e61cbc69dfd5ab93cb07.0
            origin refspec: gnome-ostree/buildmain/x86_64-runtime
          gnome-ostree ce19c41036cc45e49b0cecf6b157523c2105c4de1c.0
            origin refspec: gnome-ostree/buildmain/x86_64-runtime</pre> <p><b>$ ostree admin undeploy 1</b></p>
 <pre>        Transaction complete; bootconfig swap: no deployment count change: -1)
        Freed objects: 326.5 kB
        Deleted deployment ce19c41036cc45e49b0cecf6b157523c2105c4de1c.0</pre> <p><b>$ ostree admin status</b></p>
 <pre>        * gnome-ostree 67e382b11d213a402a5313e61cbc69dfd5ab93cb07.0
            origin refspec: gnome-ostree/buildmain/x86_64-runtime</pre>
