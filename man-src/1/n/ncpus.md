---
title: "ncpus(1)"
name: "ncpus"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncpus/"
description: "ncpus – print the number of virtual CPUs"
---

<p>ncpus – print the number of virtual CPUs</p>
 <h2>SYNOPSIS</h2>
<pre><code>ncpus [ +n | n | -n ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ncpus</b> prints the number of virtual CPUs to standard output. With the <i>+n</i> argument, it prints the number of processors +n; with the <i>-n</i> argument, it prints the number of processors -n (if the result is less than 1, <b>ncpus</b> prints 1). With the <i>n</i> argument, <b>ncpus</b> prints <i>n</i>. <b>ncpus</b> ignores malformed argument.</p>
<p>This program is a part of the Middleman System (mdm).</p>
 <h2>EXIT STATUS</h2>
<p>The exit status of <b>ncpus</b> is 0.</p>
 <h2>SEE ALSO</h2>
<p><b>mdm.screen</b>(1)</p>
