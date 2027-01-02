---
title: "ostree-reset(1)"
name: "ostree-reset"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-reset/"
description: "ostree-reset – Reset a ref to a previous commit"
---

<p>ostree-reset – Reset a ref to a previous commit</p> <h2>SYNOPSIS</h2>
<pre><code>ostree reset {REF} {REF_TO_RESET_TO}</code></pre><h2>DESCRIPTION</h2>
<p>Given a commit, this command will reset the ref to a previous specified commit.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree log my-branch</b></p>
 <pre>        commit 67e382b11d213a402a5313e61cbc69dfd5ab93cb07
        Date:  2014-06-12 13:42:54 +0000
            This is the second commit
        commit ce19c41036cc45e49b0cecf6b157523c2105c4de1c
        Date:  2014-06-12 11:20:08 +0000
            Initial commit</pre> <p><b>$ ostree reset my-branch my-branch^</b></p>
<p><b>$ ostree log my-branch</b></p>
 <pre>        commit ce19c41036cc45e49b0cecf6b157523c2105c4de1c
        Date:  2014-06-12 11:20:08 +0000
            Initial commit</pre>
