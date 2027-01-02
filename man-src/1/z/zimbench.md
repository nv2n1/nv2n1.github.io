---
title: "zimbench(1)"
name: "zimbench"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zimbench/"
description: "zimbench – benchmark a ZIM file"
---

<p>zimbench – benchmark a ZIM file</p> <h2>SYNOPSIS</h2>
<pre><code>zimbench [options] zimfile</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>zimfile</dt> 
<dd>ZIM file to benchmark</dd> 
<dt><b>-n</b> NUMBER</dt> 
<dd>number of linear accessed articles (default: 1000)</dd> 
<dt><b>-r</b> RANDOM</dt> 
<dd>number of random accessed articles (default: same as <b>-n</b>)</dd> 
<dt><b>-d</b> DISTINCT</dt> 
<dd>number of distinct articles used for random access (default: same as <b>-r</b>)  </dd>
</dl>
