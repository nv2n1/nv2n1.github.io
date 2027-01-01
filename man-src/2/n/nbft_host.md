---
title: "nbft_host(2)"
name: "nbft_host"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_host/"
description: "struct nbft_host – Host Descriptor (Figure 9)"
---

<p>struct nbft_host – Host Descriptor (Figure 9)</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_host {
__u8 structure_id;
__u8 flags;
__u8 host_id[16];
struct nbft_heap_obj host_nqn_obj;
__u8 reserved[8];
};</code></pre><h2>Members</h2>
<dl> 
<dt>structure_id</dt> 
<dd>Structure ID: This field shall be set to 2h (i.e., Host Descriptor; #NBFT_DESC_HOST).</dd> 
<dt>flags</dt> 
<dd>Host Flags, see <i>enum nbft_host_flags</i>.</dd> 
<dt>host_id</dt> 
<dd>Host ID: This field shall be set to the Host Identifier. This field shall not be empty if the NBFT and NVMe Boot are supported by the Platform.</dd> 
<dt>host_nqn_obj</dt> 
<dd>Host NQN Heap Object Reference: this field indicates a heap object containing a Host NQN. This object shall not be empty if the NBFT and NVMe Boot are supported by the Platform.</dd> 
<dt>reserved</dt> 
<dd>Reserved.</dd>
</dl>
