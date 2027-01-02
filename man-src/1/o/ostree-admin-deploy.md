---
title: "ostree-admin-deploy(1)"
name: "ostree-admin-deploy"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-deploy/"
description: "ostree-admin-deploy – Checkout a revision as the new default deployment"
---

<p>ostree-admin-deploy – Checkout a revision as the new default deployment</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin deploy [OPTIONS...] {REFSPEC}</code></pre><h2>DESCRIPTION</h2>
<p>Takes a commit or revision REFSPEC, and queues the new deployment as default upon reboot.</p> <h2>OPTIONS</h2>
<p><b>--stateroot</b>=&quot;STATEROOT&quot;</p>
<p>Use a different operating system stateroot than the current one.</p>
<p><b>--os</b>=&quot;STATEROOT&quot;</p>
<p>Alias for --stateroot.</p>
<p><b>--origin-file</b>=&quot;FILENAME&quot;</p>
<p>Use FILENAME as the origin, which is where OSTree will look for updated versions of the tree.</p>
<p><b>--retain</b></p>
<p>Do not delete previous deployment.</p>
<p><b>--retain-pending</b></p>
<p>Do not delete pending deployments.</p>
<p><b>--retain-rollback</b></p>
<p>Do not delete rollback deployments.</p>
<p><b>--not-as-default</b></p>
<p>Append rather than prepend new deployment.</p>
<p><b>--lock-finalization</b></p>
<p>The deployment will not be &quot;finalized&quot; by default on shutdown; to later queue it, use ostree admin lock-finalization --unlock.</p>
<p><b>--karg-proc-cmdline</b></p>
<p>Import current /proc/cmdline.</p>
<p><b>--karg</b>=&quot;NAME=VALUE&quot;</p>
<p>Set kernel argument, like root=/dev/sda1; this overrides any earlier argument with the same name.</p>
<p><b>--karg-append</b>=&quot;NAME=VALUE&quot;</p>
<p>Append kernel argument; useful with e.g. console= that can be used multiple times.</p>
<p><b>--karg-delete</b>=&quot;NAME=VALUE&quot;</p>
<p>Delete kernel argument if exists, can be used multiple times.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree admin status</b></p>
 <pre>        * gnome-ostree 67e382b11d213a402a5313e61cbc69dfd5ab93cb07.0
            origin refspec: gnome-ostree/buildmain/x86_64-runtime
          gnome-ostree ce19c41036cc45e49b0cecf6b157523c2105c4de1ce3.0
            origin refspec: gnome-ostree/buildmain/x86_64-runtime</pre> <p><b>$ ostree admin deploy gnome-ostree/buildmain/x86_64-runtime</b></p>
 <pre>        ostadmin: Creating deployment /ostree/deploy/gnome-ostree/deploy/7e382b11d213a402a5313e61cbc69dfd5ab93cb07.1
        ostadmin: Processing /etc: 3 modified, 0 removed, 29 added
        Transaction complete: bootconfig swap: no deployment count change: 0)</pre> <p><b>$ ostree admin status</b></p>
 <pre>          gnome-ostree 67e382b11d213a402a5313e61cbc69dfd5ab93cb07.1
            origin refspec: gnome-ostree/buildmain/x86_64-runtime
        * gnome-ostree 67e382b11d213a402a5313e61cbc69dfd5ab93cb07.0
            origin refspec: gnome-ostree/buildmain/x86_64-runtime</pre>
