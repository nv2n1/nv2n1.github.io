---
title: "nvme_cmd_format_pi(2)"
name: "nvme_cmd_format_pi"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmd_format_pi/"
description: "enum nvme_cmd_format_pi – Format NVM – Protection Information"
---

<p>enum nvme_cmd_format_pi – Format NVM - Protection Information</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cmd_format_pi { NVME_FORMAT_PI_DISABLE , NVME_FORMAT_PI_TYPE1 , NVME_FORMAT_PI_TYPE2 , NVME_FORMAT_PI_TYPE3</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FORMAT_PI_DISABLE</dt> 
<dd>Protection information is not enabled.</dd> 
<dt>NVME_FORMAT_PI_TYPE1</dt> 
<dd>Protection information is enabled, Type 1.</dd> 
<dt>NVME_FORMAT_PI_TYPE2</dt> 
<dd>Protection information is enabled, Type 2.</dd> 
<dt>NVME_FORMAT_PI_TYPE3</dt> 
<dd>Protection information is enabled, Type 3.</dd>
</dl>
