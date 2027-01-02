---
title: "bp-analyze(1)"
name: "bp-analyze"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp-analyze/"
description: "bp-analyze – Generate an HTML report summarizing bali-phy runs."
---

<p><b>bp-analyze</b> - Generate an HTML report summarizing bali-phy runs.</p> <h2>SYNOPSIS</h2>
<pre><code>bp-analyze [OPTIONS] directory1 [directory2 ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Generate an HTML report summarizing bali-phy runs.</p>
<p>The report is created at <b>Reports/index.html</b>.</p>
<p>A log of all sub-commands is created at <b>Reports/bp-analyze.log</b>.</p> <h2>OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>Print usage information.</dd> 
<dt><b>–skip=NUM</b></dt> 
<dd>Skip NUM iterations as burnin</dd> 
<dt><b>–subsample=NUM</b></dt> 
<dd>Keep only ever NUM iterations</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>See <b>Reports/bp-analyze.log</b> to check if any sub-commands failed.</p>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
