---
title: "prr-remove(1)"
name: "prr-remove"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prr-remove/"
description: "prr-remove – Remove a review"
---

<p>prr-remove – Remove a review</p> <h2>SYNOPSIS</h2>
<pre><code>prr remove [-f|--force] [-s|--submitted] [-h|--help] [PRS]</code></pre><h2>DESCRIPTION</h2>
<p>Remove a review</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Ignore unsubmitted review checks</dd> 
<dt><b>-s</b>, <b>--submitted</b></dt> 
<dd>Remove submitted reviews in addition to provided reviews</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>[<i>PRS</i>]</dt> 
<dd>Pull requests to remove (eg. `danobi/prr/24`)</dd>
</dl>
