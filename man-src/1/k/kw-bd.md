---
title: "kw-bd(1)"
name: "kw-bd"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-bd/"
description: "kw-bd – Build the kernel and deploy it -"
---

<p>kw-bd - Build the kernel and deploy it -</p> <h2>SYNOPSIS</h2>
<pre><code>kw (bd)</code></pre><h2>DESCRIPTION</h2>
<p>Kw bd is expected to run inside a kernel tree. It executes the build, and if there are no errors, it proceeds with deploying the new kernel. It is crucial to highlight that kw bd supports the following deploy options:</p> <ul> <li>--remote &lt;remote&gt;:&lt;port&gt;</li> <li>--local</li> <li>-r, --reboot</li> <li>--no-reboot</li> <li>-m, --modules</li> <li>-f, --force</li> <li>-p, --create-package</li> <li>--verbose</li> <li>-n, --boot-into-new-kernel-once</li>
</ul><p>See the kw deploy man pages for more information.</p>
<p><b>Note:</b></p> <p>This command must be run inside of a kernel tree.</p><h2>EXAMPLES</h2>
<p>For simply executing build and deploy use:</p> 
<pre>kw bd
</pre>
<p>If you want to build and deploy the kernel with --create-package option use:</p> 
<pre>kw bd --reboot
</pre>
