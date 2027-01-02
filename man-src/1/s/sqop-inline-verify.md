---
title: "sqop-inline-verify(1)"
name: "sqop-inline-verify"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqop-inline-verify/"
description: "sqop-inline-verify – Verifies Inline-Signed Messages"
---

<p>sqop-inline-verify – Verifies Inline-Signed Messages</p> <h2>SYNOPSIS</h2>
<pre><code>sqop inline-verify [--not-before] [--not-after] [--verifications-out] [--debug] [-h|--help] [CERTS]</code></pre><h2>DESCRIPTION</h2>
<p>Verifies Inline-Signed Messages</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--not-before</b> <i>&lt;NOT_BEFORE&gt;</i></dt> 
<dd>Consider signatures before this date invalid</dd> 
<dt><b>--not-after</b> <i>&lt;NOT_AFTER&gt;</i></dt> 
<dd>Consider signatures after this date invalid</dd> 
<dt><b>--verifications-out</b> <i>&lt;VERIFICATIONS_OUT&gt;</i></dt> 
<dd>Write verification result here</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>[<i>CERTS</i>]</dt> 
<dd>Certs for verification</dd>
</dl>
