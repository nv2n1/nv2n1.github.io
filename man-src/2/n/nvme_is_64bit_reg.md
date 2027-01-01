---
title: "nvme_is_64bit_reg(2)"
name: "nvme_is_64bit_reg"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_is_64bit_reg/"
description: "nvme_is_64bit_reg – Checks if offset of the controller register is a know 64bit value."
---

<p>nvme_is_64bit_reg – Checks if offset of the controller register is a know 64bit value.</p> <h2>SYNOPSIS</h2>
<pre><code>bool nvme_is_64bit_reg (__u32 offset );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>offset</dt> 
<dd>Offset of controller register field in bytes</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function does not care about transport so that the offset is not going to be checked inside of this function for the unsupported fields in a specific transport. For example, BPMBL(Boot Partition Memory Buffer Location) register is not supported by fabrics, but it can be checked here.</p> <h2>RETURN</h2>
<p>true if given offset is 64bit register, otherwise it returns false.</p>
