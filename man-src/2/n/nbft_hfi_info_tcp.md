---
title: "nbft_hfi_info_tcp(2)"
name: "nbft_hfi_info_tcp"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_hfi_info_tcp/"
description: "struct nbft_hfi_info_tcp – HFI Transport Info Descriptor – NVMe/TCP (Figure 13)"
---

<p>struct nbft_hfi_info_tcp – HFI Transport Info Descriptor - NVMe/TCP (Figure 13)</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_hfi_info_tcp {
__u8 structure_id;
__u8 version;
__u8 trtype;
__u8 trinfo_version;
__le16 hfi_index;
__u8 flags;
__le32 pci_sbdf;
__u8 mac_addr[6];
__le16 vlan;
__u8 ip_origin;
__u8 ip_address[16];
__u8 subnet_mask_prefix;
__u8 ip_gateway[16];
__u8 reserved1;
__le16 route_metric;
__u8 primary_dns[16];
__u8 secondary_dns[16];
__u8 dhcp_server[16];
struct nbft_heap_obj host_name_obj;
__u8 reserved2[18];
};</code></pre><h2>Members</h2>
<dl> 
<dt>structure_id</dt> 
<dd>Structure ID: This field shall be set to 7h (i.e., HFI Transport Info; #NBFT_DESC_HFI_TRINFO).</dd> 
<dt>version</dt> 
<dd>Version: This field shall be set to 1h.</dd> 
<dt>trtype</dt> 
<dd>HFI Transport Type, see <i>enum nbft_trtype</i>: This field shall be set to 03h (i.e., NVMe/TCP; #NBFT_TRTYPE_TCP).</dd> 
<dt>trinfo_version</dt> 
<dd>Transport Info Version: Implementations compliant to this specification shall set this field to 1h.</dd> 
<dt>hfi_index</dt> 
<dd>HFI Descriptor Index: The value of the HFI Descriptor Index field of the HFI Descriptor (see <i>struct nbft_hfi</i>.index) whose HFI Transport Info Descriptor Heap Object Reference field indicates this HFI Transport Info Descriptor.</dd> 
<dt>flags</dt> 
<dd>HFI Transport Flags, see <i>enum nbft_hfi_info_tcp_flags</i>.</dd> 
<dt>pci_sbdf</dt> 
<dd>PCI Express Routing ID for the HFI Transport Function: This field indicates the PCI Express Routing ID as specified in the PCI Express Base Specification.</dd> 
<dt>mac_addr</dt> 
<dd>MAC Address: The MAC address of this HFI, in EUI-48TM format, as defined in the IEEE Guidelines for Use of Extended Unique Identifiers. This field shall be set to a non-zero value.</dd> 
<dt>vlan</dt> 
<dd>VLAN: If this field is set to a non-zero value, then this field contains the VLAN identifier if the VLAN associated with this HFI, as defined in IEEE 802.1q-2018. If no VLAN is associated with this HFI, then this field shall be cleared to 0h.</dd> 
<dt>ip_origin</dt> 
<dd>IP Origin: If this field is set to a non-zero value, then this field indicates the source of Ethernet L3 configuration information used by the driver for this interface. Valid values are defined in the Win 32 API: NL_PREFIX_ORIGIN enumeration specification. This field should be cleared to 0h if the IP Origin field is unused by driver.</dd> 
<dt>ip_address</dt> 
<dd>IP Address: This field indicates the IPv4 or IPv6 address of this HFI. This field shall be set to a non-zero value.</dd> 
<dt>subnet_mask_prefix</dt> 
<dd>Subnet Mask Prefix: This field indicates the IPv4 or IPv6 subnet mask in CIDR routing prefix notation.</dd> 
<dt>ip_gateway</dt> 
<dd>IP Gateway: If this field is set to a non-zero value, this field indicates the IPv4 or IPv6 address of the IP gateway for this HFI. If this field is cleared to 0h, then no IP gateway is specified.</dd> 
<dt>reserved1</dt> 
<dd>Reserved.</dd> 
<dt>route_metric</dt> 
<dd>Route Metric: If this field is set to a non-zero value, this field indicates the cost value for the route indicated by this HF. This field contains the value utilized by the pre-OS driver when chosing among all available routes. Lower values relate to higher priority. Refer to IETF RFC 4249. If the pre-OS driver supports routing and did not configure a specific route metric for this interface, then the pre-OS driver should set this value to 500. If the pre-OS driver does not support routing, then this field should be cleared to 0h.</dd> 
<dt>primary_dns</dt> 
<dd>Primary DNS: If this field is set to a non-zero value, this field indicates the IPv4 or IPv6 address of the Primary DNS server for this HFI, if any, from byte offset 0h of the NBFT Table Header. If this field is cleared to 0h, then no Primary DNS is specified.</dd> 
<dt>secondary_dns</dt> 
<dd>Secondary DNS: If this field is set to a non-zero value, this field indicates the IPv4 or IPv6 address of the Secondary DNS server for this HFI, if any, from byte offset 0h of the NBFT Table Header. If this field is cleared to 0h, then no Secondary DNS is specified.</dd> 
<dt>dhcp_server</dt> 
<dd>DHCP Server: If the DHCP Override bit is set to 1h, then this field indicates the IPv4 or IPv6 address of the DHCP server used to assign this HFI address. If that bit is cleared to 0h, then this field is reserved.</dd> 
<dt>host_name_obj</dt> 
<dd>Host Name Heap Object Reference: If this field is set to a non-zero value, then this field indicates the location and size of a heap object containing a Host Name string.</dd> 
<dt>reserved2</dt> 
<dd>Reserved.</dd>
</dl>
