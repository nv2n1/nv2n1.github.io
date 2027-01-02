---
title: "rocm-qemu-setup(1)"
name: "rocm-qemu-setup"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rocm-qemu-setup/"
description: "rocm-qemu-setup – rocm-qemu-setup"
---

<p>rocm-qemu-setup – rocm-qemu-setup</p> <h2>DESCRIPTION</h2>
<p>This utility will look for AMD GPUs on the system, check whether the system is already configured for PCI pass-through, and suggest the appropriate measures if not.</p>
<p>If USER is given, then it will also check whether the given user has sufficient permissions to use PCI pass-through in non-privileged mode.</p> <h3>Synopsis:</h3>
<dl> 
 
<dd>bin/rocm-qemu-setup <b>-h</b></dd> 
 
<dd>bin/rocm-qemu-setup [-u USER]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help</dd>
</dl>
<p><b>-u</b> USER Verify that USER has the necessary permissions and ulimits to use</p>
<dl> 
 
<dd>PCI pass-through together with QEMU.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Check whether root can use pass-through</dd> 
 
<dd>$ bin/rocm-qemu-setup</dd> 
 
<dd># Check whether user 'someuser' can use pass-through</dd> 
 
<dd>$ bin/rocm-qemu-setup -u someuser</dd>
</dl>
