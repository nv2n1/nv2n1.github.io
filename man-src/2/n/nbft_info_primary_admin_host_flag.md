---
title: "nbft_info_primary_admin_host_flag(2)"
name: "nbft_info_primary_admin_host_flag"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_info_primary_admin_host_flag/"
description: "enum nbft_info_primary_admin_host_flag – Primary Administrative Host Descriptor Flags"
---

<p>enum nbft_info_primary_admin_host_flag – Primary Administrative Host Descriptor Flags</p> <h2>SYNOPSIS</h2>
<p>enum nbft_info_primary_admin_host_flag { NBFT_INFO_PRIMARY_ADMIN_HOST_FLAG_NOT_INDICATED , NBFT_INFO_PRIMARY_ADMIN_HOST_FLAG_UNSELECTED , NBFT_INFO_PRIMARY_ADMIN_HOST_FLAG_SELECTED , NBFT_INFO_PRIMARY_ADMIN_HOST_FLAG_RESERVED</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NBFT_INFO_PRIMARY_ADMIN_HOST_FLAG_NOT_INDICATED</dt> 
<dd>Not Indicated by Driver: The driver that created this NBFT provided no administrative priority hint for this NBFT.</dd> 
<dt>NBFT_INFO_PRIMARY_ADMIN_HOST_FLAG_UNSELECTED</dt> 
<dd>Unselected: The driver that created this NBFT explicitly indicated that this NBFT should not be prioritized over any other NBFT.</dd> 
<dt>NBFT_INFO_PRIMARY_ADMIN_HOST_FLAG_SELECTED</dt> 
<dd>Selected: The driver that created this NBFT explicitly indicated that this NBFT should be prioritized over any other NBFT.</dd> 
<dt>NBFT_INFO_PRIMARY_ADMIN_HOST_FLAG_RESERVED</dt> 
<dd>Reserved.</dd>
</dl>
