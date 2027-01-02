---
title: "rsopv-inline-verify(1)"
name: "rsopv-inline-verify"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsopv-inline-verify/"
description: "rsopv-inline-verify – Verifies Inline-Signed Messages"
---

<p>rsopv-inline-verify – Verifies Inline-Signed Messages</p> <h2>SYNOPSIS</h2>
<pre><code>rsopv inline-verify [--not-before] [--not-after] [--verifications-out] [--debug] [-h|--help] [CERTS]</code></pre><h2>DESCRIPTION</h2>
<p>Verifies Inline-Signed Messages</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--not-before</b>=<i>NOT_BEFORE</i></dt> 
<dd>Consider signatures before this date invalid</dd> 
<dt><b>--not-after</b>=<i>NOT_AFTER</i></dt> 
<dd>Consider signatures after this date invalid</dd> 
<dt><b>--verifications-out</b>=<i>VERIFICATIONS_OUT</i></dt> 
<dd>Write verification result here</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>[<i>CERTS</i>]</dt> 
<dd>Certs for verification</dd>
</dl>
