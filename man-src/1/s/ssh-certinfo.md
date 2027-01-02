---
title: "ssh-certinfo(1)"
name: "ssh-certinfo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-certinfo/"
description: "ssh-certinfo – shows validity and information of SSH certificates"
---

<p>ssh-certinfo – shows validity and information of SSH certificates</p> <h2>SYNOPSIS</h2>
<pre><code>ssh-certinfo [OPTIONS] CERT-FILE [...]</code></pre><h2>DESCRIPTION</h2>
<p>shows validity and information of SSH certificates</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>show colors</dd> 
<dt><b>-h</b></dt> 
<dd>show this message</dd> 
<dt><b>-w</b> days</dt> 
<dd>warning threshold (default: 30)</dd> 
<dt><b>-v</b></dt> 
<dd>verbose output</dd> 
<dt><b>--version</b></dt> 
<dd>show version information</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt># Default</dt> 
 
<dt>ssh-certinfo ~/.ssh/id_rsa-cert.pub</dt> 
 
<dt>ssh-certinfo ~/.ssh/*.pub</dt> 
 
<dt># Certificates which expire within the next 2 months (colored output):</dt> 
 
<dt>ssh-certinfo <b>-c</b> <b>-w</b> 60 ~/.ssh/id_rsa-cert.pub</dt> 
 
<dt>ssh-certinfo <b>-c</b> <b>-w</b> 60 ~/.ssh/*.pub</dt> 

</dl>
