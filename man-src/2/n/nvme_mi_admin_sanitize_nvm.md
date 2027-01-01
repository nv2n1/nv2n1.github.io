---
title: "nvme_mi_admin_sanitize_nvm(2)"
name: "nvme_mi_admin_sanitize_nvm"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_sanitize_nvm/"
description: "nvme_mi_admin_sanitize_nvm – Start a subsystem Sanitize operation"
---

<p>nvme_mi_admin_sanitize_nvm – Start a subsystem Sanitize operation</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_sanitize_nvm (nvme_mi_ctrl_t ctrl , struct nvme_sanitize_nvm_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to send command to</dd> 
<dt>args</dt> 
<dd>Sanitize command arguments</dd>
</dl> <h2>DESCRIPTION</h2>
<p>A sanitize operation alters all user data in the NVM subsystem such that recovery of any previous user data from any cache, the non-volatile media, or any Controller Memory Buffer is not possible.</p>
<p>The Sanitize command starts a sanitize operation or to recover from a previously failed sanitize operation. The sanitize operation types that may be supported are Block Erase, Crypto Erase, and Overwrite. All sanitize operations are processed in the background, i.e., completion of the sanitize command does not indicate completion of the sanitize operation.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
