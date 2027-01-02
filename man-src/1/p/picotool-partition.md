---
title: "picotool-partition(1)"
name: "picotool-partition"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-partition/"
description: "picotool-partition – Commands related to RP2350 Partition Tables"
---

<p>picotool-partition – Commands related to RP2350 Partition Tables</p> <h2>SYNOPSIS</h2>
<p>picotool partition info [-m &lt;family_id&gt;] [device-selection]</p><p>picotool partition create [--quiet] [--verbose] &lt;infile&gt; &lt;outfile&gt; [-t &lt;type&gt;] [[-o &lt;offset&gt;] [--family &lt;family_id&gt;]] [&lt;bootloader&gt;] [-t &lt;type&gt;] [--singleton] [[--abs-block] [&lt;abs_block_loc&gt;]]</p><h2>SUB COMMANDS</h2>
<dl> 
<dt><b>info</b></dt> 
<dd>Print the device’s partition table.</dd> 
<dt><b>create</b></dt> 
<dd>Create a partition table from json</dd>
</dl>
