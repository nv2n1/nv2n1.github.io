---
title: "overlay-share(8)"
name: "overlay-share"
section: "8"
letter: "o"
url: "/docs/linux/man/8-overlay-share/"
description: "overlay-share – Utility to bind mount directory into subhost."
---

<p>overlay-share – Utility to bind mount directory into subhost.</p> <h2>SYNOPSIS</h2>
<pre><code>overlay-share path subhostname</code></pre><h2>DESCRIPTION</h2>
<p><b>overlay-share</b> is a utility command script for bind-mounting a directory into a subhost under the same pathname.</p> <h2>OPTIONS</h2>
<p>no options.</p> <h2>EXAMPLES</h2>  <pre># overlay-share /home/guest example</pre> <p>The above bind-mounts the main host’s directory tree /home/guest into the subhost example and thereby making that directory subtree shared between the subhost and the main host.</p> <h2>SEE ALSO</h2>
<p><b>overlay-boot</b>, <b>overlay-stop</b></p>
