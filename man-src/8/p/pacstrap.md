---
title: "pacstrap(8)"
name: "pacstrap"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pacstrap/"
description: "pacstrap – install packages to the specified new root directory"
---

<p>pacstrap – install packages to the specified new root directory</p> <h2>SYNOPSIS</h2>
<pre><code>pacstrap [options] root [packages...]</code></pre><h2>DESCRIPTION</h2>
<p>pacstrap is designed to create a new system installation from scratch. The specified packages will be installed into a given directory after setting up some basic mountpoints. By default, the host system’s pacman signing keys and mirrorlist will be used to seed the chroot.</p>
<p>If no packages are specified to be installed, the <i>base</i> metapackage will be installed.</p> <h2>OPTIONS</h2>
<p><b>-C</b> &lt;config&gt;</p>
<p>Use an alternate config file for pacman.</p>
<p><b>-c</b></p>
<p>Use the package cache on the host, rather than the target.</p>
<p><b>-D</b></p>
<p>Skip pacman dependency checks.</p>
<p><b>-G</b></p>
<p>Avoid copying the host’s pacman keyring to the target.</p>
<p><b>-i</b></p>
<p>Prompt for package confirmation when needed (run interactively).</p>
<p><b>-K</b></p>
<p>Initialize an empty pacman keyring in the target (implies <i>-G</i>).</p>
<p><b>-M</b></p>
<p>Avoid copying the host’s mirrorlist to the target.</p>
<p><b>-N</b></p>
<p>Run in unshare mode. This will use <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1) to create a new mount and user namespace, allowing regular users to create new system installations.</p>
<p><b>-P</b></p>
<p>Copy the host’s pacman config to the target.</p>
<p><b>-U</b></p>
<p>Use pacman -U to install packages. Useful for obtaining fine-grained control over the installed packages.</p>
<p><b>-h</b></p>
<p>Output syntax and command line options.</p> <h2>SEE ALSO</h2>
<p><b>pacman</b>(8)</p>
