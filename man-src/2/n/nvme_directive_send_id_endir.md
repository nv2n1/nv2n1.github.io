---
title: "nvme_directive_send_id_endir(2)"
name: "nvme_directive_send_id_endir"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_directive_send_id_endir/"
description: "nvme_directive_send_id_endir – Directive Send Enable Directive"
---

<p>nvme_directive_send_id_endir – Directive Send Enable Directive</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_directive_send_id_endir (int fd , __u32 nsid , bool endir , enum nvme_directive_dtype dtype , struct nvme_id_directives *id );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace Identifier</dd> 
<dt>endir</dt> 
<dd>Enable Directive</dd> 
<dt>dtype</dt> 
<dd>Directive Type</dd> 
<dt>id</dt> 
<dd>Pointer to structure nvme_id_directives</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
