---
title: "jigsum-sha256(1)"
name: "jigsum-sha256"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jigsum-sha256/"
description: "jigsum-sha256 – List SHA256 sums of files in jigdo's base64-like format"
---

<p>jigsum-sha256 – List SHA256 sums of files in jigdo's base64-like format</p> <h2>SYNOPSIS</h2>
<pre><code>jigsum-sha256 [files]...</code></pre><h2>DESCRIPTION</h2>
<p>jigsum-sha256 will read in all the files specified and write the SHA256sum of each file to stdout (similarly to the sha256sum program), but in the jigdo base64-like format rather than the normal hexadecimal format.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>$ jigsum-sha256 *.c</dt> 

</dl>
<p>6b1p4RxnXXvIKBZXxxvMgIlX76TWk2sKPkPQRzrcqDM endian.c</p>
<p>4TAt89kzHPPPb31RIkpn7cJojhJDX8qGcYAhvk2p_MM extract-data.c</p>
<p>zV4oGNmpSOQvB4yfUd82WhIQW8xFbUoE-IUMCwsOiK4 jig-base64.c</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jigdo-file/">jigdo-file</a></b>(1), <b>jigit</b>(1), <b>jigdump</b>(1) and <b><a href="/docs/linux/man/1-mkimage/">mkimage</a></b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2019 Steve McIntyre (steve@einval.com)</p>
<p>jigsum-sha256 may be copied under the terms and conditions of version 2 of the GNU General Public License, as published by the Free Software Foundation (Cambridge, MA, USA).</p> <h2>AUTHOR</h2>
<p>Written by Steve McIntyre (steve@einval.com)</p>
