---

title: "mvxattr(1)"
name: "mvxattr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mvxattr/"
description: "mvxattr – Recursively rename extended attributes"
---

<p>mvxattr – Recursively rename extended attributes</p> <h2>SYNOPSIS</h2>
<pre><code>mvxattr {-s STRING, --from=STRING}
    {-d STRING, --to=STRING} [-l, --follow-symlinks]
    [-p, --print] [-v, --verbose] [-f, --force]
    {PATH [PATH ...]}</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b>samba</b>(1) suite.</p>
<p>mvxattr is a simple utility to recursively rename extended attributes.</p>
<p>By default all symlinks are ignored, use <b>-l</b> to follow them.</p> <h2>OPTIONS</h2>
<p>-s STRING, --from=STRING</p>
<p>Source xattr name</p>
<p>-d STRING, --to=STRING</p>
<p>Destination xattr name</p>
<p>-l, --follow-symlinks</p>
<p>Follow symlinks, the default is to ignore them.</p>
<p>-p, --print</p>
<p>Print files where the xattr got renamed.</p>
<p>-v, --verbose</p>
<p>Print files as they are checked.</p>
<p>-f, --force</p>
<p>Force overwriting of destination xattr.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>The mvxattr manpage was written by Ralph Boehme.</p>
