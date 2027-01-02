---
title: "w90chk2chk.x(1)"
name: "w90chk2chk-x"
section: "1"
letter: "w"
url: "/docs/linux/man/1-w90chk2chk-x/"
description: "w90chk2chk.x – convert wannier90.x checkpoint file between machine-dependent and machine-independent formats"
---

<p>w90chk2chk.x – convert wannier90.x checkpoint file between machine-dependent and machine-independent formats</p> <h2>SYNOPSIS</h2>
<pre><code>w90chk2chk.x [options] [seedname]</code></pre><h2>OPTIONS</h2>
<p>-u2f, -export <br/> Convert from unformatted (standard) format to formatted format, to export <br/> the checkpoint file on a different machine. <br/> The seedname.chk file is read and the seedname.chk.fmt file is generated.</p>
<p>-f2u, -import <br/> Convert from formatted format to unformatted (standard) format, to import <br/> the checkpoint file seedname.chk.fmt from a different machine. <br/> The seedname.chk.fmt file is read and the seedname.chk file is generated.</p>
<p>seedname <br/> If a seedname string is given the code will read its input from a file <br/> seedname.chk. The default value is wannier. One can also equivalently <br/> provide the string seedname.chk instead of seedname.</p>
