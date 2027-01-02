---
title: "postw90.x(1)"
name: "postw90-x"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postw90-x/"
description: "postw90.x – compute properties of Wannier functions"
---

<p>postw90.x – compute properties of Wannier functions</p>
<p>The information on the calculated Wannier functions is read from the checkpoint seedname.chk file.</p> <h2>SYNOPSIS</h2>
<pre><code>postw90.x [options] [seedname]</code></pre><h2>OPTIONS</h2>
<p>seedname <br/> If a seedname string is given the code will read its input from a file <br/> seedname.win. The default value is wannier. One can also equivalently <br/> provide the string seedname.win instead of seedname.</p>
<p>-d, --dryrun <br/> Perform a dryrun calculation on files &lt;seedname&gt;.win</p>
<p>-v, --version <br/> Print version information</p>
<p>-h, --help <br/> Print help message</p>
