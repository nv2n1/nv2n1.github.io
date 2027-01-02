---
title: "rsop-validate-userid(1)"
name: "rsop-validate-userid"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsop-validate-userid/"
description: "rsop-validate-userid – Validate a User ID in an OpenPGP Certificate"
---

<p>rsop-validate-userid – Validate a User ID in an OpenPGP Certificate</p> <h2>SYNOPSIS</h2>
<pre><code>rsop validate-userid [--addr-spec-only] [--validate-at] [--debug] [-h|--help] &lt;USERID&gt; &lt;CERTS&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Validate a User ID in an OpenPGP Certificate</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--addr-spec-only</b></dt> 
<dd>Treat USERID as an e-mail address, and matched only against the e-mail address part of each correctly bound User ID</dd> 
<dt><b>--validate-at</b>=<i>VALIDATE_AT</i></dt> 
<dd>Evaluate the validity of the User ID at the specified time, not at the current time</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>&lt;<i>USERID</i>&gt;</dt> 
<dd>The User ID to validate</dd> 
<dt>&lt;<i>CERTS</i>&gt;</dt> 
<dd>Authority OpenPGP certificates, i.e. trust roots</dd>
</dl>
