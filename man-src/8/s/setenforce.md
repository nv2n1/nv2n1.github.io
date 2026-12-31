---
title: "setenforce(8)"
name: "setenforce"
section: "8"
letter: "s"
url: "/docs/linux/man/8-setenforce/"
description: "setenforce – modify the mode SELinux is running in"
---

<p>setenforce – modify the mode SELinux is running in</p> <h2>SYNOPSIS</h2>
<pre><code>setenforce [Enforcing|Permissive|1|0]</code></pre><h2>DESCRIPTION</h2>
<p>Use <b>Enforcing</b> or <b>1</b> to put SELinux in enforcing mode. <br/> Use <b>Permissive</b> or <b>0</b> to put SELinux in permissive mode.</p>
<p>If SELinux is disabled and you want to enable it, or SELinux is enabled and you want to disable it, please see <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Dan Walsh, &lt;dwalsh@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-getenforce/">getenforce</a></b>(8), <b><a href="/docs/linux/man/8-selinuxenabled/">selinuxenabled</a></b>(8)</p>
