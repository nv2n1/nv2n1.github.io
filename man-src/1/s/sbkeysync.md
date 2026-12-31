---

title: "sbkeysync(1)"
name: "sbkeysync"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbkeysync/"
description: "sbkeysync – UEFI secure boot key synchronization tool"
---

<p>sbkeysync – UEFI secure boot key synchronization tool</p> <h2>SYNOPSIS</h2>
<pre><code>sbkeysync [options]</code></pre><h2>DESCRIPTION</h2>
<p>Update EFI key databases from the filesystem</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--efivars-path</b> &lt;dir&gt;</dt> 
<dd>Path to efivars mountpoint (or regular directory for testing)</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print verbose progress information</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Don't update firmware key databases</dd> 
<dt><b>--pk</b></dt> 
<dd>Set PK</dd> 
<dt><b>--keystore</b> &lt;dir&gt;</dt> 
<dd>Read keys from &lt;dir&gt;/{db,dbx,KEK}/* (can be specified multiple times, first dir takes precedence)</dd> 
<dt><b>--no-default-keystores</b></dt> 
<dd>Don't read keys from the default</dd>
<dd>keystore dirs</dd></dl>
