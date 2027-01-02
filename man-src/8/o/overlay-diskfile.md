---
title: "overlay-diskfile(8)"
name: "overlay-diskfile"
section: "8"
letter: "o"
url: "/docs/linux/man/8-overlay-diskfile/"
description: "overlay-diskfile – Support for using diskfile filesystem."
---

<p>overlay-diskfile – Support for using diskfile filesystem.</p> <h2>SYNOPSIS</h2>
<pre><code>overlay-diskfile mount/path [ diskfile [ index ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>overlay-diskfile</b> is a support script for pre-mounting a diskfile to provide the LOWER or UPPER filesystem for a subhost. It is typically used in the subhost configuration to be invoked as part of determining the filesystem path.</p> <h2>OPTIONS</h2>
<p>no options.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Use a whole diskfile filesystem as LOWER</b> <br/>
</p>  <pre>LOWER=!overlay-diskfile mnt/ disk.img</pre> <p>The above mounts the disk.img filesystem onto mnt and provides that as the LOWER filesystem.</p>
<p><b>Example 2. Use a diskfile partition 2 as LOWER</b> <br/>
</p>  <pre>LOWER=!overlay-diskfile mnt/ disk.img 2</pre> <p>The above mounts the second partition onto mnt and provides that as the LOWER filesystem.</p>
<p><b>Example 3. Use a subtree of a diskfile partition 2 as LOWER</b> <br/>
</p>  <pre>LOWER=!overlay-diskfile mnt/some/path disk.img 2</pre> <p>The above mounts the second partition onto mnt and provides the path mnt/some/path that as the LOWER filesystem.</p>
<p><b>Example 4. Use second partition diskfile filesystem subtrees for UPPER and WORK.</b> <br/>
</p>  <pre>UPPER=!overlay-diskfile mnt/some/upper/path disk.img 2
WORK= mnt/some/work/path</pre> <p>The above mounts the second partition of disk.img and uses mnt/some/upper/path as UPPER and mnt/some/work/path as WORK. Note that UPPER and WORK must always be subtrees from the same filesystem.</p> <h2>SEE ALSO</h2>
<p><b>overlay-boot</b>, <b>overlay-stop</b></p>
