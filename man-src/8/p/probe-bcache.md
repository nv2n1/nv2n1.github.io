---
title: "probe-bcache(8)"
name: "probe-bcache"
section: "8"
letter: "p"
url: "/docs/linux/man/8-probe-bcache/"
description: "probe-bcache – probe a bcache device"
---

<p>probe-bcache – probe a bcache device</p> <h2>SYNOPSIS</h2>
<pre><code>probe-bcache [ -o udev ] device</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b></dt> 
<dd>return UUID in udev style for invocation by udev rule as IMPORT{program}</dd>
</dl> <h2>USAGE</h2>
<p>Return UUID if device identified as bcache-formatted.</p>
<p>Only necessary until support for the bcache superblock is included in blkid; in the meantime, provides just enough functionality for a udev script to create the /dev/disk/by-uuid symlink.</p>
