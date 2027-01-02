---
title: "bup-features(1)"
name: "bup-features"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-features/"
description: "bup-features – report the current status and capabilities of bup itself"
---

<p>bup-features – report the current status and capabilities of bup itself</p> <h2>SYNOPSIS</h2>
<pre><code>bup features</code></pre><h2>DESCRIPTION</h2>
<p>bup features reports information about the current bup installation, for example, which version of the Python interpreter is used, whether command line editing is supported by bup ftp, or POSIX ACLs can be saved and restored.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>$ bup features
bup 0.31~a7ff2d5b8c12b24b97858aad1251d28c18f8c1e1
source a7ff2d5b8c12b24b97858aad1251d28c18f8c1e1 2020-07-05 14:54:06 -0500
    Python: 3.7.3
    Command line editing (e.g. bup ftp): yes
    Saving and restoring POSIX ACLs: yes
....
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-version(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Rob Browning <a href="mailto:rlb@defaultvalue.org">rlb@defaultvalue.org</a>.</p>
