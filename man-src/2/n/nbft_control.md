---
title: "nbft_control(2)"
name: "nbft_control"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_control/"
description: "struct nbft_control – NBFT Table – Control Descriptor (Figure 8)"
---

<p>struct nbft_control – NBFT Table - Control Descriptor (Figure 8)</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_control {
__u8 structure_id;
__u8 major_revision;
__u8 minor_revision;
__u8 reserved1;
__le16 csl;
__u8 flags;
__u8 reserved2;
struct nbft_heap_obj hdesc;
__u8 hsv;
__u8 reserved3;
__le32 hfio;
__le16 hfil;
__u8 hfiv;
__u8 num_hfi;
__le32 ssnso;
__le16 ssnsl;
__u8 ssnsv;
__u8 num_ssns;
__le32 seco;
__le16 secl;
__u8 secv;
__u8 num_sec;
__le32 disco;
__le16 discl;
__u8 discv;
__u8 num_disc;
__u8 reserved4[16];
};</code></pre><h2>Members</h2>
<dl> 
<dt>structure_id</dt> 
<dd>Structure ID: This field specifies the element (refer to <i>enum nbft_desc_type</i>). This field shall be set to 1h (i.e., Control, #NBFT_DESC_CONTROL).</dd> 
<dt>major_revision</dt> 
<dd>Major Revision: The major revision of the structure corresponding to the Signature field. Larger major revision numbers should not be assumed backward compatible to lower major revision numbers with the same signature.</dd> 
<dt>minor_revision</dt> 
<dd>Minor Revision: The minor revision of the structure corresponding to the signature field. If the major revision numbers are the same, any minor revision number differences shall be backwards compatible with the same signature.</dd> 
<dt>reserved1</dt> 
<dd>Reserved.</dd> 
<dt>csl</dt> 
<dd>Control Structure Length (CSL): This field indicates the length in bytes of the Control Descriptor.</dd> 
<dt>flags</dt> 
<dd>Flags, see <i>enum nbft_control_flags</i>.</dd> 
<dt>reserved2</dt> 
<dd>Reserved.</dd> 
<dt>hdesc</dt> 
<dd>Host Descriptor (HDESC): This field indicates the location and length of the Host Descriptor (see <i>struct nbft_host</i>).</dd> 
<dt>hsv</dt> 
<dd>Host Descriptor Version (HSV): This field indicates the version of the Host Descriptor.</dd> 
<dt>reserved3</dt> 
<dd>Reserved.</dd> 
<dt>hfio</dt> 
<dd>HFI Descriptor List Offset (HFIO): If this field is set to a non-zero value, then this field indicates the offset in bytes of the HFI Descriptor List, if any, from byte offset 0h of the NBFT Table Header. If the <i>num_hfi</i> field is cleared to 0h, then this field is reserved.</dd> 
<dt>hfil</dt> 
<dd>HFI Descriptor Length (HFIL): This field indicates the length in bytes of each HFI Descriptor, if any. If the <i>num_hfi</i> field is cleared to 0h, then this field is reserved.</dd> 
<dt>hfiv</dt> 
<dd>HFI Descriptor Version (HFIV): This field indicates the version of each HFI Descriptor.</dd> 
<dt>num_hfi</dt> 
<dd>Number of Host Fabric Interface Descriptors (NumHFI): This field indicates the number of HFI Descriptors (see <i>struct nbft_hfi</i>) in the HFI Descriptor List, if any. If no interfaces have been configured, then this field shall be cleared to 0h.</dd> 
<dt>ssnso</dt> 
<dd>SSNS Descriptor List Offset (SSNSO):: This field indicates the offset in bytes of the SSNS Descriptor List, if any, from byte offset 0h of the NBFT Table Header. If the <i>num_ssns</i> field is cleared to 0h, then this field is reserved.</dd> 
<dt>ssnsl</dt> 
<dd>SSNS Descriptor Length (SSNSL): This field indicates the length in bytes of each SSNS Descriptor, if any. If the <i>num_ssns</i> field is cleared to 0h, then this field is reserved.</dd> 
<dt>ssnsv</dt> 
<dd>SSNS Descriptor Version (SSNSV): This field indicates the version of the SSNS Descriptor.</dd> 
<dt>num_ssns</dt> 
<dd>Number of Subsystem and Namespace Descriptors (NumSSNS): This field indicates the number of Subsystem Namespace (SSNS) Descriptors (see <i>struct nbft_ssns</i>) in the SSNS Descriptor List, if any.</dd> 
<dt>seco</dt> 
<dd>Security Profile Descriptor List Offset (SECO): This field indicates the offset in bytes of the Security Profile Descriptor List, if any, from byte offset 0h of the NBFT Table Header. If the <i>num_sec</i> field is cleared to 0h, then this field is reserved.</dd> 
<dt>secl</dt> 
<dd>Security Profile Descriptor Length (SECL): This field indicates the length in bytes of each Security Profile Descriptor, if any. If the <i>num_sec</i> field is cleared to 0h, then this field is reserved.</dd> 
<dt>secv</dt> 
<dd>Security Profile Descriptor Version (SECV): This field indicates the version of the Security Profile Descriptor.</dd> 
<dt>num_sec</dt> 
<dd>Number of Security Profile Descriptors (NumSec): This field indicates the number of Security Profile Descriptors (see <i>struct nbft_security</i>), if any, in the Security Profile Descriptor List.</dd> 
<dt>disco</dt> 
<dd>Discovery Descriptor Offset (DISCO): This field indicates the offset in bytes of the Discovery Descriptor List, if any, from byte offset 0h of the NBFT Table Header. If the <i>num_disc</i> field is cleared to 0h, then this field is reserved.</dd> 
<dt>discl</dt> 
<dd>Discovery Descriptor Length (DISCL): This field indicates the length in bytes of each Discovery Descriptor, if any. If the <i>num_disc</i> field is cleared to 0h, then this field is reserved.</dd> 
<dt>discv</dt> 
<dd>Discovery Descriptor Version (DISCV): This field indicates the version of the Discovery Descriptor.</dd> 
<dt>num_disc</dt> 
<dd>Number of Discovery Descriptors (NumDisc): This field indicates the number of Discovery Descriptors (see <i>struct nbft_discovery</i>), if any, in the Discovery Descriptor List, if any.</dd> 
<dt>reserved4</dt> 
<dd>Reserved.</dd>
</dl>
