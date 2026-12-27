---
title: "zpool-prefetch(8)"
name: "zpool-prefetch"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-prefetch/"
description: "zpool-prefetch – Prefetches pool metadata into ARC"
---

<p><code>zpool-prefetch</code> – Prefetches pool metadata into ARC</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>prefetch</code> [<code>-t</code> <var>type</var>] <var>pool</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Massively prefetch metadata of a specific type for the given pool into the ARC to reduce latency of some operations later. If no type is specified, all types are prefetched.</p>
<p>The following types are supported:</p>
<dl> 
<dt><b>brt</b></dt> 
<dd>Prefetch the BRT (block reference table). This may improve performance for block cloning operations, and frees for earlier cloned blocks.</dd> 
<dt><b>ddt</b></dt> 
<dd>Prefetch the DDT (deduplication table). This may improve performance of writes when deduplication is enabled, and frees for earlier deduplicated blocks.</dd>
</dl>
