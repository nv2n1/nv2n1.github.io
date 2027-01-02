---
title: "ostree-admin-set-default(1)"
name: "ostree-admin-set-default"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-set-default/"
description: "ostree-admin-set-default – Make deployment at a given index the default for the next boot"
---

<p>ostree-admin-set-default – Make deployment at a given index the default for the next boot</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin set-default {INDEX}</code></pre><h2>DESCRIPTION</h2>
<p>Make the deployment at INDEX the default for the next boot.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree admin status</b></p>
 <pre>        * exampleos 67e382b11d213a402a5313e61cbc69dfd5ab93cb07.0
            origin refspec: exampleos/buildmain/x86_64-runtime
          exampleos ce19c41036cc45e49b0cecf6b157523c2105c4de1c.0
            origin refspec: exampleos/buildmain/x86_64-runtime</pre> <p><b>$ ostree admin set-default 1</b></p>
 <pre>        Transaction complete; bootconfig swap: deployment count change: 0</pre> <p><b>$ ostree admin status</b></p>
<p> <br/> exampleos ce19c41036cc45e49b0cecf6b157523c2105c4de1c.0 <br/> origin refspec: exampleos/buildmain/x86_64-runtime <br/> * exampleos 67e382b11d213a402a5313e61cbc69dfd5ab93cb07.0 <br/> origin refspec: exampleos/buildmain/x86_64-runtime</p>
