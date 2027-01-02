---
title: "statfs(1)"
name: "statfs"
section: "1"
letter: "s"
url: "/docs/linux/man/1-statfs/"
description: "statfs – dump the statfs(2) information for PATH to console in JSON format."
---

<p>statfs – dump the <a href="/docs/linux/man/2-statfs/">statfs</a>(2) information for PATH to console in JSON format.</p> <h2>SYNOPSIS</h2>
<pre><code>statfs PATH</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/2-statfs/">statfs</a>(2) system call returns information about a mounted filesystem in a statfs_t structure. This tool dumps this information in JSON format. It is developed as part of gocryptfs and written in Go.</p>
<p>The statfs_t structure is architecture-dependent. On amd64 it looks like this:</p>
<dl> 
 
<dd> <pre>type Statfs_t struct {
    Type   int64
    Bsize  int64
    Blocks uint64
    Bfree  uint64
    Bavail uint64
    Files  uint64
    Ffree  uint64
    Fsid   struct {
        Val [2]int32
    }
    Namelen int64
    Frsize  int64
    Flags   int64
    Spare   [4]int64
}
    </pre> </dd>
</dl>
<p>See the <a href="/docs/linux/man/2-statfs/">statfs</a>(2) man page for the meaning of these fields, and note that the field names here are acc. to the Go golang.org/x/sys/unix naming convention, and slightly different than in C.</p> <h2>EXAMPLES</h2>
<p>Get the <a href="/docs/linux/man/2-statfs/">statfs</a>(2) information for /tmp:</p>
<dl> 
 
<dd> <pre>$ statfs /tmp
{
    &quot;Type&quot;: 16914836,
    &quot;Bsize&quot;: 4096,
    &quot;Blocks&quot;: 3067428,
    &quot;Bfree&quot;: 3067411,
    &quot;Bavail&quot;: 3067411,
    &quot;Files&quot;: 3067428,
    &quot;Ffree&quot;: 3067381,
    &quot;Fsid&quot;: {
        &quot;Val&quot;: [
            0,
            0
        ]
    },
    &quot;Namelen&quot;: 255,
    &quot;Frsize&quot;: 4096,
    &quot;Flags&quot;: 38,
    &quot;Spare&quot;: [
        0,
        0,
        0,
        0
    ]
}
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-statfs/">statfs</a>(2) gocryptfs(1)</p> <h2>AUTHORS</h2>
<p>github.com/rfjakob.</p>
