---
title: "rsopv-verify(1)"
name: "rsopv-verify"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsopv-verify/"
description: "rsopv-verify – Verifies Detached Signatures"
---

<p>rsopv-verify – Verifies Detached Signatures</p> <h2>SYNOPSIS</h2>
<pre><code>rsopv verify [--not-before] [--not-after] [--debug] [-h|--help] &lt;SIGNATURES&gt; [CERTS]</code></pre><h2>DESCRIPTION</h2>
<p>Verifies Detached Signatures</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--not-before</b>=<i>NOT_BEFORE</i></dt> 
<dd>Consider signatures before this date invalid</dd> 
<dt><b>--not-after</b>=<i>NOT_AFTER</i></dt> 
<dd>Consider signatures after this date invalid</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>&lt;<i>SIGNATURES</i>&gt;</dt> 
<dd>Signatures to verify</dd> 
<dt>[<i>CERTS</i>]</dt> 
<dd>Certs for verification</dd>
</dl>
