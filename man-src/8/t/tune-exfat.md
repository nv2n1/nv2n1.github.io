---
title: "tune.exfat(8)"
name: "tune-exfat"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tune-exfat/"
description: "tune.exfat – adjust tunable filesystem parameters on an exFAT filesystem"
---

<p>tune.exfat – adjust tunable filesystem parameters on an exFAT filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>tune.exfat [ -l print-label ] [ -L set-label ] [ -u print-guid ] [ -U set-guid ] [ -i print-serial ] [ -I set-serial ] [ -v ] device
tune.exfat -V</code></pre><h2>DESCRIPTION</h2>
<p><b>tune.exfat</b> adjust tunable ondisk parameters of an existing exFAT filesystem.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b><i> print-label</i></dt> 
<dd>Print the volume label of the exFAT filesystem.</dd> 
<dt><b>-L</b><i> set-label</i></dt> 
<dd>Set the volume label of the filesystem to the provided argument.</dd> 
<dt><b>-u</b><i> print-guid</i></dt> 
<dd>Print the volume GUID of the exFAT filesystem.</dd> 
<dt><b>-U</b><i> set-guid</i></dt> 
<dd>Set the volume GUID of the filesystem to the provided argument.</dd> 
<dt><b>-i</b><i> print-serial</i></dt> 
<dd>Print the volume serial of the exFAT filesystem.</dd> 
<dt><b>-I</b><i> set-serial</i></dt> 
<dd>Set the volume serial of the filesystem to the provided argument.</dd> 
<dt><b>-v</b></dt> 
<dd>Prints verbose debugging information while extracting or tuning parameters of the exFAT filesystem.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.</dd>
</dl>
