---
title: "debsigs-installer(1)"
name: "debsigs-installer"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsigs-installer/"
description: "debsigs-installer – process signatures in .deb packages"
---

<p>debsigs-installer – process signatures in .deb packages</p> <h2>SYNOPSIS</h2>
<pre><code>debsigs-installer file [file...]</code></pre><h2>DESCRIPTION</h2>
<p><b>debsigs-installer</b> is designed to be called in an automated fashion from an installer. It is given one or more files on the command line. For each file, it will apply the origin signature and make sure that the resulting package verifies (it will fail to verify if it is missing one of the other required signatures). It will try its best to do either an all or nothing approach; that is, if there is a problem with any .deb, all of them will be unmodified and error code is returned. It can assure this for all except system call failures (can't copy files, etc.) If success is returned, all files should be assumed to have succeeded. If failure is returned, all files should be assumed to have failed.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>BUGS</h2>
<p>This program isn't finished yet. It uses hard-coded values for the key ID, key type (see <b>debsigs</b>(1)), keyring file, and temporary directory.</p> <h2>AUTHOR</h2>
<p>John Goerzen &lt;jgoerzen@progenylinux.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>debsig-verify</b>(1), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1)</p>
