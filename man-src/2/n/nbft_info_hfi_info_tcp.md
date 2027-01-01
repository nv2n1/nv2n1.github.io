---
title: "nbft_info_hfi_info_tcp(2)"
name: "nbft_info_hfi_info_tcp"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_info_hfi_info_tcp/"
description: "struct nbft_info_hfi_info_tcp – HFI Transport Info Descriptor – NVMe/TCP"
---

<p>struct nbft_info_hfi_info_tcp – HFI Transport Info Descriptor - NVMe/TCP</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_info_hfi_info_tcp {
__u32 pci_sbdf;
__u8 mac_addr[6];
__u16 vlan;
__u8 ip_origin;
char ipaddr[40];
__u8 subnet_mask_prefix;
char gateway_ipaddr[40];
__u16 route_metric;
char primary_dns_ipaddr[40];
char secondary_dns_ipaddr[40];
char dhcp_server_ipaddr[40];
char *host_name;
bool this_hfi_is_default_route;
bool dhcp_override;
};</code></pre><h2>Members</h2>
<dl> 
<dt>pci_sbdf</dt> 
<dd>PCI Express Routing ID for the HFI Transport Function.</dd> 
<dt>mac_addr</dt> 
<dd>MAC Address: The MAC address of this HFI, in EUI-48TM format.</dd> 
<dt>vlan</dt> 
<dd>The VLAN identifier if the VLAN is associated with this HFI, as defined in IEEE 802.1q-2018 or zeroes if no VLAN is associated with this HFI.</dd> 
<dt>ip_origin</dt> 
<dd>The source of Ethernet L3 configuration information used by the driver or 0 if not used.</dd> 
<dt>ipaddr</dt> 
<dd>The IPv4 or IPv6 address of this HFI.</dd> 
<dt>subnet_mask_prefix</dt> 
<dd>The IPv4 or IPv6 subnet mask in CIDR routing prefix notation.</dd> 
<dt>gateway_ipaddr</dt> 
<dd>The IPv4 or IPv6 address of the IP gateway for this HFI or zeroes if no IP gateway is specified.</dd> 
<dt>route_metric</dt> 
<dd>The cost value for the route indicated by this HFI.</dd> 
<dt>primary_dns_ipaddr</dt> 
<dd>The IPv4 or IPv6 address of the Primary DNS server for this HFI.</dd> 
<dt>secondary_dns_ipaddr</dt> 
<dd>The IPv4 or IPv6 address of the Secondary DNS server for this HFI.</dd> 
<dt>dhcp_server_ipaddr</dt> 
<dd>The IPv4 or IPv6 address of the DHCP server used to assign this HFI address.</dd> 
<dt>host_name</dt> 
<dd>The Host Name string.</dd> 
<dt>this_hfi_is_default_route</dt> 
<dd>If True, then the BIOS utilized this interface described by HFI to be the default route with highest priority. If False, then routes are local to their own scope.</dd> 
<dt>dhcp_override</dt> 
<dd>If True, then HFI information was populated by consuming the DHCP on this interface. If False, then the HFI information was set administratively by a configuration interface to the driver and pre-OS envrionment.</dd>
</dl>
