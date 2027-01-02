---
title: "wannier90.x(1)"
name: "wannier90-x"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wannier90-x/"
description: "wannier90.x – compute maximally-localised Wannier functions"
---

<p>wannier90.x – compute maximally-localised Wannier functions</p> <h2>SYNOPSIS</h2>
<pre><code>wannier90.x [options] [seedname]</code></pre><h2>OPTIONS</h2>
<p>seedname <br/> If a seedname string is given the code will read its input from a file <br/> seedname.win. The default value is wannier. One can also equivalently <br/> provide the string seedname.win instead of seedname. <br/> The format of input file is described in <br/> <i>/usr/share/doc/wannier90/user_guide.pdf.gz</i>.</p>
<p>-pp <br/> Write postprocessing files for &lt;seedname&gt;.win</p>
<p>-d, --dryrun <br/> Perform a dryrun calculation on files &lt;seedname&gt;.win</p>
<p>-v, --version <br/> Print version information</p>
<p>-h, --help <br/> Print help message</p>
