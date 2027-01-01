---
title: "nvme_get_log_mi_cmd_supported_effects(2)"
name: "nvme_get_log_mi_cmd_supported_effects"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_mi_cmd_supported_effects/"
description: "nvme_get_log_mi_cmd_supported_effects – displays the MI Commands Supported by the controller"
---

<p>nvme_get_log_mi_cmd_supported_effects – displays the MI Commands Supported by the controller</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_mi_cmd_supported_effects (int fd , bool rae , struct nvme_mi_cmd_supported_effects_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>log</dt> 
<dd>MI Command Supported and Effects data structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise</p>
