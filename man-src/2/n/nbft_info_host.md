---
title: "nbft_info_host(2)"
name: "nbft_info_host"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_info_host/"
description: "struct nbft_info_host – Host Descriptor"
---

<p>struct nbft_info_host – Host Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_info_host {
unsigned char *id;
char *nqn;
bool host_id_configured;
bool host_nqn_configured;
enum nbft_info_primary_admin_host_flag primary;
};</code></pre><h2>Members</h2>
<dl> 
<dt>id</dt> 
<dd>Host ID (raw UUID, length = 16 bytes).</dd> 
<dt>nqn</dt> 
<dd>Host NQN.</dd> 
<dt>host_id_configured</dt> 
<dd>HostID Configured Flag: value of True indicates that <i>id</i> contains administratively-configured value, or driver default value if False.</dd> 
<dt>host_nqn_configured</dt> 
<dd>Host NQN Configured Flag: value of True indicates that <i>nqn</i> contains administratively-configured value, or driver default value if False.</dd> 
<dt>primary</dt> 
<dd>Primary Administrative Host Descriptor, see <i>enum nbft_info_primary_admin_host_flag</i>.</dd>
</dl>
