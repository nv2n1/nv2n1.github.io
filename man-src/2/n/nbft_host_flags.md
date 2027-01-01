---
title: "nbft_host_flags(2)"
name: "nbft_host_flags"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_host_flags/"
description: "enum nbft_host_flags – Host Flags"
---

<p>enum nbft_host_flags – Host Flags</p> <h2>SYNOPSIS</h2>
<p>enum nbft_host_flags { NBFT_HOST_VALID , NBFT_HOST_HOSTID_CONFIGURED , NBFT_HOST_HOSTNQN_CONFIGURED , NBFT_HOST_PRIMARY_ADMIN_MASK , NBFT_HOST_PRIMARY_ADMIN_NOT_INDICATED , NBFT_HOST_PRIMARY_ADMIN_UNSELECTED , NBFT_HOST_PRIMARY_ADMIN_SELECTED</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NBFT_HOST_VALID</dt> 
<dd>Descriptor Valid: If set to 1h, then this descriptor is valid. If cleared to 0h, then this descriptor is reserved.</dd> 
<dt>NBFT_HOST_HOSTID_CONFIGURED</dt> 
<dd>HostID Configured: If set to 1h, then the Host ID field contains an administratively-configured value. If cleared to 0h, then the Host ID field contains a driver default value.</dd> 
<dt>NBFT_HOST_HOSTNQN_CONFIGURED</dt> 
<dd>Host NQN Configured: If set to 1h, then the Host NQN indicated by the Host NQN Heap Object Reference field (<i>struct nbft_host</i>.host_nqn) contains an administratively-configured value. If cleared to 0h, then the Host NQN indicated by the Host NQN Offset field contains a driver default value.</dd> 
<dt>NBFT_HOST_PRIMARY_ADMIN_MASK</dt> 
<dd>Mask to get Primary Administrative Host Descriptor: indicates whether the Host Descriptor in this NBFT was selected as the primary NBFT for administrative purposes of platform identity as a hint to the OS. If multiple NBFT tables are present, only one NBFT should be administratively selected. There is no enforcement mechanism for this to be coordinated between multiple NBFT tables, but this field should be set to Selected (#NBFT_HOST_PRIMARY_ADMIN_SELECTED) if more than one NBFT is present.</dd> 
<dt>NBFT_HOST_PRIMARY_ADMIN_NOT_INDICATED</dt> 
<dd>Not Indicated by Driver: The driver that created this NBFT provided no administrative priority hint for this NBFT.</dd> 
<dt>NBFT_HOST_PRIMARY_ADMIN_UNSELECTED</dt> 
<dd>Unselected: The driver that created this NBFT explicitly indicated that this NBFT should not be prioritized over any other NBFT.</dd> 
<dt>NBFT_HOST_PRIMARY_ADMIN_SELECTED</dt> 
<dd>Selected: The driver that created this NBFT explicitly indicated that this NBFT should be prioritized over any other NBFT.</dd>
</dl>
