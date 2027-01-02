---
title: "opal-gard(8)"
name: "opal-gard"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opal-gard/"
description: "opal-gard – GUARD Partition manipulation tool for OpenPower hardware"
---

<p>opal-gard – GUARD Partition manipulation tool for OpenPower hardware</p> <h2>SYNOPSIS</h2>
<pre><code>opal-gard [ -e | -f file | -p ] command</code></pre><h2>DESCRIPTION</h2>
<p><b>opal-gard</b> allows reading of the GUARD partition on OpenPower hardware though the exposed mtd flash interface. The actual device (usually <b>/dev/mtd0</b>) is automatically detected.</p> <h3>Options</h3>
<p><b>-e, --ecc</b> Force reading/writing with ECC bytes.</p>
<dl> 
<dt><b>-f, --file</b> <i>file</i></dt> 
<dd>Don't search for the <b>/dev/mtd</b> device, use <i>file</i> instead.</dd> 
<dt><b>-p, --part</b></dt> 
<dd>Used in conjunction with -f to specify that just the GUARD partition is in the <i>file</i> and that libffs shouldn't be used.</dd>
</dl> <h3>Commands</h3>
<p><i>command</i> may be one of the following</p>
<dl> 
<dt><b>list</b></dt> 
<dd>List current GARD records</dd> 
<dt><b>show</b></dt> 
<dd>Show details of a GARD record</dd> 
<dt><b>clear</b></dt> 
<dd>Clear GARD records</dd>
</dl>
