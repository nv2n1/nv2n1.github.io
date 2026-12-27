---
title: "sfex_init(8)"
name: "sfex_init"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sfex_init/"
description: "sfex_init – Part of the Linux-HA project"
---

<p>sfex_init – Part of the Linux-HA project</p> <h2>SYNOPSIS</h2>
<pre><code>sfex_init [-Lh] [-n numlocks] device</code></pre><h2>DESCRIPTION</h2>
<p>Initialize Shared Disk File EXclusiveness Control Program (SF-EX) meta-data.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b> numlocks</dt> 
<dd>The number of storing lock data is specified by integer of one or more. When you want to control two or more resources by one meta-data, you set the value of two or more to numlocks. Default is 1.</dd> 
<dt><b>device</b></dt> 
<dd>This is file path which stored meta-data. It is usually expressed in &quot;/dev/...&quot;, because it is partition on the shared disk.</dd>
</dl>
