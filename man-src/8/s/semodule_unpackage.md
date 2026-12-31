---
title: "semodule_unpackage(8)"
name: "semodule_unpackage"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semodule_unpackage/"
description: "semodule_unpackage – Extract policy module and file context file from an SELinux policy module package."
---

<p>semodule_unpackage – Extract policy module and file context file from an SELinux policy module package.</p>
 <h2>SYNOPSIS</h2>
<pre><code>semodule_unpackage ppfile modfile [fcfile]</code></pre><h2>DESCRIPTION</h2>
<p>semodule_unpackage is a tool used to extract SELinux policy module file and file context file from an SELinux Policy Package.</p>
 <h2>EXAMPLE</h2>
<pre># Extract the httpd module file from httpd policy package.
$ semodule_unpackage httpd.pp httpd.mod httpd.fc</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-semodule_package/">semodule_package</a>(8)</b></p> <h2>AUTHORS</h2>
<pre>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.
The program was written by Stephen Smalley &lt;stephen.smalley.work@gmail.com&gt;</pre>
