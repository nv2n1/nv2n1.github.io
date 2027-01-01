---
title: "nbft_security(2)"
name: "nbft_security"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_security/"
description: "struct nbft_security – Security Profile Descriptor (Figure 21)"
---

<p>struct nbft_security – Security Profile Descriptor (Figure 21)</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_security {
__u8 structure_id;
__u8 index;
__le16 flags;
__u8 secret_type;
__u8 reserved1;
struct nbft_heap_obj sec_chan_alg_obj;
struct nbft_heap_obj auth_proto_obj;
struct nbft_heap_obj cipher_suite_obj;
struct nbft_heap_obj dh_grp_obj;
struct nbft_heap_obj sec_hash_func_obj;
struct nbft_heap_obj sec_keypath_obj;
__u8 reserved2[22];
};</code></pre><h2>Members</h2>
<dl> 
<dt>structure_id</dt> 
<dd>Structure ID: This field shall be set to 5h (i.e., Security; #NBFT_DESC_SECURITY).</dd> 
<dt>index</dt> 
<dd>Security Profile Descriptor Index: This field indicates the number of this Security Profile Descriptor in the Security Profile Descriptor List.</dd> 
<dt>flags</dt> 
<dd>Security Profile Descriptor Flags, see <i>enum nbft_security_flags</i>.</dd> 
<dt>secret_type</dt> 
<dd>Secret Type, see <i>enum nbft_security_secret_type</i>.</dd> 
<dt>reserved1</dt> 
<dd>Reserved.</dd> 
<dt>sec_chan_alg_obj</dt> 
<dd>Secure Channel Algorithm Heap Object Reference: If the Security Policy List field is set to 1h, then this field indicates the location and size of a heap object containing a list of secure channel algorithms. The list is an array of bytes and the values are defined in the Security Type (SECTYPE) field in the Transport Specific Address Subtype Definition in the NVMe TCP Transport Specification. If the Security Policy List field is cleared to 0h, then this field is reserved.</dd> 
<dt>auth_proto_obj</dt> 
<dd>Authentication Protocols Heap Object Reference: If the Authentication Policy List field is set to 1h, then this field indicates the location and size of a heap object containing a list of authentication protocol identifiers. If the Authentication Policy List field is cleared to 0h, then this field is reserved.</dd> 
<dt>cipher_suite_obj</dt> 
<dd>Cipher Suite Offset Heap Object Reference: If the Cipher Suites Restricted by Policy bit is set to 1h, then this field indicates the location and size of a heap object containing a list of cipher suite identifiers. The list, if any, is an array of bytes and the values are defined in the IANA TLS Parameters Registry. If the Cipher Suites Restricted by Policy bit is cleared to 0h, then this field is reserved.</dd> 
<dt>dh_grp_obj</dt> 
<dd>DH Groups Heap Object Reference: If the Authentication DH Groups Restricted by Policy List bit is set to 1h, then this field indicates the location and size of a heap object containing a list of DH-HMAC-CHAP Diffie-Hellman (DH) group identifiers. If the Authentication DH Groups Restricted by Policy List bit is cleared to 0h, then this field is reserved.</dd> 
<dt>sec_hash_func_obj</dt> 
<dd>Secure Hash Functions Offset Heap Object Reference: If the Secure Hash Functions Policy List bit is set to 1h, then this field indicates the offset in bytes of a heap object containing a list of DH-HMAC-CHAP hash function identifiers. The list is an array of bytes and the values are defined in the NVM Express Base Specification. If the Secure Hash Functions Policy List bit is cleared to 0h, then this field is reserved.</dd> 
<dt>sec_keypath_obj</dt> 
<dd>Secret Keypath Offset Heap Object Reference: if this field is set to a non-zero value, then this field indicates the location and size of a heap object containing a URI. The type of the URI is specified in the Secret Type field. If this field is cleared to 0h, then this field is reserved.</dd> 
<dt>reserved2</dt> 
<dd>Reserved.</dd>
</dl>
