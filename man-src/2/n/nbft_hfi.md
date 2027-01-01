---
title: "nbft_hfi(2)"
name: "nbft_hfi"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_hfi/"
description: "struct nbft_hfi – Host Fabric Interface (HFI) Descriptor (Figure 11)"
---

<p>struct nbft_hfi – Host Fabric Interface (HFI) Descriptor (Figure 11)</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_hfi {
__u8 structure_id;
__u8 index;
__u8 flags;
__u8 trtype;
__u8 reserved1[12];
struct nbft_heap_obj trinfo_obj;
__u8 reserved2[10];
};</code></pre><h2>Members</h2>
<dl> 
<dt>structure_id</dt> 
<dd>Structure ID: This field shall be set to 3h (i.e., Host Fabric Interface Descriptor; #NBFT_DESC_HFI).</dd> 
<dt>index</dt> 
<dd>HFI Descriptor Index: This field indicates the number of this HFI Descriptor in the Host Fabric Interface Descriptor List.</dd> 
<dt>flags</dt> 
<dd>HFI Descriptor Flags, see <i>enum nbft_hfi_flags</i>.</dd> 
<dt>trtype</dt> 
<dd>HFI Transport Type, see <i>enum nbft_trtype</i>.</dd> 
<dt>reserved1</dt> 
<dd>Reserved.</dd> 
<dt>trinfo_obj</dt> 
<dd>HFI Transport Info Descriptor Heap Object Reference: If this field is set to a non-zero value, then this field indicates the location and size of a heap object containing a HFI Transport Info.</dd> 
<dt>reserved2</dt> 
<dd>Reserved.</dd>
</dl>
