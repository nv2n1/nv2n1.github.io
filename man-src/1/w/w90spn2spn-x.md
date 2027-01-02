---
title: "w90spn2spn.x(1)"
name: "w90spn2spn-x"
section: "1"
letter: "w"
url: "/docs/linux/man/1-w90spn2spn-x/"
description: "w90spn2spn.x – convert wannier90.x spin file between machine-dependent and machine-independent formats"
---

<p>w90spn2spn.x – convert wannier90.x spin file between machine-dependent and machine-independent formats</p> <h2>SYNOPSIS</h2>
<pre><code>w90spn2spn.x action [seedname]</code></pre><h2>OPTIONS</h2>
<p>-u2f, -export <br/> Convert from unformatted (standard) format to formatted format, to export <br/> the spn file on a different machine. <br/> The seedname.spn file is read and the seedname.spn.fmt file is generated.</p>
<p>-f2u, -import <br/> Convert from formatted format to unformatted (standard) format, to import <br/> the spn file seedname.spn.fmt from a different machine. <br/> The seedname.spn.fmt file is read and the seedname.spn file is generated.</p>
