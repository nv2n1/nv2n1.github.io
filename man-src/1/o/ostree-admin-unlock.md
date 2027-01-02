---
title: "ostree-admin-unlock(1)"
name: "ostree-admin-unlock"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-unlock/"
description: "ostree-admin-unlock – Prepare the current deployment for hotfix or development"
---

<p>ostree-admin-unlock – Prepare the current deployment for hotfix or development</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin unlock [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>Remove the read-only bind mount on /usr and replace it with a writable overlay filesystem. This default invocation of &quot;unlock&quot; is intended for development/testing purposes. All changes in the overlay are lost on reboot. However, this command also supports &quot;hotfixes&quot;, see below.</p> <h2>OPTIONS</h2>
<p><b>--hotfix</b></p>
<p>If this option is provided, the current deployment will be cloned as a rollback target. This option is intended for things like emergency security updates to userspace components such as sshd. The semantics here differ from the default &quot;development&quot; unlock mode in that reboots will retain any changes (which is what you likely want for security hotfixes).</p>
<p><b>--transient</b></p>
<p>If this option is provided, the overlay filesystem will be mounted read-only. It can still be affected by remounting it as read/write in a new mount namespace. For example:</p> <pre>ostree admin unlock --transient
unshare -m -- sh -c 'mount --options-source=disable -o remount,rw /usr &amp;&amp; touch /usr/myfile'</pre>
