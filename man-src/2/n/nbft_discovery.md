---
title: "nbft_discovery(2)"
name: "nbft_discovery"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_discovery/"
description: "struct nbft_discovery – Discovery Descriptor (Figure 24)"
---

<p>struct nbft_discovery – Discovery Descriptor (Figure 24)</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_discovery {
__u8 structure_id;
__u8 flags;
__u8 index;
__u8 hfi_index;
__u8 sec_index;
__u8 reserved1;
struct nbft_heap_obj discovery_ctrl_addr_obj;
struct nbft_heap_obj discovery_ctrl_nqn_obj;
__u8 reserved2[14];
};</code></pre><h2>Members</h2>
<dl> 
<dt>structure_id</dt> 
<dd>Structure ID: This field shall be set to 6h (i.e., Discovery Descriptor; #NBFT_DESC_DISCOVERY).</dd> 
<dt>flags</dt> 
<dd>Discovery Descriptor Flags, see <i>enum nbft_discovery_flags</i>.</dd> 
<dt>index</dt> 
<dd>Discovery Descriptor Index: This field indicates the number of this Discovery Descriptor in the Discovery Descriptor List.</dd> 
<dt>hfi_index</dt> 
<dd>HFI Descriptor Index: This field indicates the value of the HFI Descriptor Index field of the HFI Descriptor associated with this Discovery Descriptor. If multiple HFIs share a common Discovery controller, there shall be multiple Discovery Descriptor entries with one per HFI.</dd> 
<dt>sec_index</dt> 
<dd>Security Profile Descriptor Index: This field indicates the value of the Security Profile Descriptor Index field of the Security Descriptor associated with this Discovery Descriptor.</dd> 
<dt>reserved1</dt> 
<dd>Reserved.</dd> 
<dt>discovery_ctrl_addr_obj</dt> 
<dd>Discovery Controller Address Heap Object Reference: This field indicates the location and size of a heap object containing a URI which indicates an NVMe Discovery controller associated with this Discovery Descriptor. If this field is cleared to 0h, then no URI is specified.</dd> 
<dt>discovery_ctrl_nqn_obj</dt> 
<dd>Discovery Controller NQN Heap Object Reference: If set to a non-zero value, this field indicates the location and size of a heap object containing an NVMe Discovery controller NQN. If the NVMe Discovery controller referenced by this record requires secure authentication with a well known Subsystem NQN, this field indicates the unique NQN for that NVMe Discovery controller. This record is involved formatted as an NQN string. If this field is cleared to 0h, then this field is reserved and the OS shall use the well known discovery NQN for this record.</dd> 
<dt>reserved2</dt> 
<dd>Reserved.</dd>
</dl>
