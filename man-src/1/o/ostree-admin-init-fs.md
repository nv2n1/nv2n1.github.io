---
title: "ostree-admin-init-fs(1)"
name: "ostree-admin-init-fs"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-init-fs/"
description: "ostree-admin-init-fs – Initialize a new root filesystem"
---

<p>ostree-admin-init-fs – Initialize a new root filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin init-fs [OPTIONS...] {PATH}</code></pre><h2>DESCRIPTION</h2>
<p>Initialize an empty physical root filesystem in the designated PATH, with normal toplevels and correct permissions for each directory. Primarily useful for operating system installers.</p> <h2>OPTIONS</h2>
<p><b>--modern</b></p>
<p>Equivalent to --epoch=1.</p>
<p><b>--epoch</b></p>
<p>This accepts an integer value in the range [0-1], inclusive. The default is zero for compatibility.</p><p>When set to 1, the command will skip adding a number of toplevel &quot;API filesystems&quot; such as /proc to the toplevel of the physical root. These should be unnecessary, as they should only be mounted in the final deployment root. The main exception is /boot, which may need to be mounted in some setups before the target root.</p>
<p>Epoch 2 is the same as 1, except that the toplevel ostree directory is mode 0700, denying access from unprivileged code. This is a new recommended best practice as it avoids access to old configuration files in /etc in previous deployments, as well as potentially old setuid binaries in /ostree/repo.</p> <h2>EXAMPLE</h2>
<p><b>$ mkdir /example</b></p>
<p><b>$ ostree admin init-fs --epoch=1 /example</b></p>
<p><b>$ ls /example </b></p>
<p><i>boot</i>  </p>
