---
title: "ifctrstat(8)"
name: "ifctrstat"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifctrstat/"
description: "ifctrstat – display interface statistics"
---

<p>ifctrstat – display interface statistics</p> <h2>SYNOPSIS</h2>
<p>ifctrstat [&lt;options&gt;...] &lt;interface&gt; &lt;counter&gt;</p><p>ifctrstat [&lt;options&gt;...] -L|--list</p><h2>DESCRIPTION</h2>
<p><b>ifctrstat</b> is used to query interface statistic counters in a kernel-agnostic way. This is useful for heterogenous environments where multiple kernels may be in use.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Display supported options to ifctrstat.</p>
<p><b>-n, --no-label</b></p>
<p>Display the requested counter without its label.</p>
<p><b>-L, --list</b></p>
<p>List available counters on this system.</p>
<p><b>-V, --version</b></p>
<p>Print the ifupdown-ng version and exit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ifquery/">ifquery</a></b>(8)</p> <h2>AUTHORS</h2>
<p>A. Wilcox &lt;awilfox@adelielinux.org&gt;</p>
