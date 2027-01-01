---
title: "nbft_info_subsystem_ns(2)"
name: "nbft_info_subsystem_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_info_subsystem_ns/"
description: "struct nbft_info_subsystem_ns – Subsystem Namespace (SSNS) info"
---

<p>struct nbft_info_subsystem_ns – Subsystem Namespace (SSNS) info</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_info_subsystem_ns {
int index;
struct nbft_info_discovery *discovery;
struct nbft_info_security *security;
int num_hfis;
struct nbft_info_hfi **hfis;
char transport[8];
char traddr[40];
char *trsvcid;
__u16 subsys_port_id;
__u32 nsid;
enum nbft_info_nid_type nid_type;
__u8 *nid;
char *subsys_nqn;
bool pdu_header_digest_required;
bool data_digest_required;
int controller_id;
int asqsz;
char *dhcp_root_path_string;
bool discovered;
bool unavailable;
};</code></pre><h2>Members</h2>
<dl> 
<dt>index</dt> 
<dd>SSNS Descriptor Index in the descriptor list.</dd> 
<dt>discovery</dt> 
<dd>Primary Discovery Controller associated with this SSNS Descriptor.</dd> 
<dt>security</dt> 
<dd>Security Profile Descriptor associated with this namespace.</dd> 
<dt>num_hfis</dt> 
<dd>Number of HFIs.</dd> 
<dt>hfis</dt> 
<dd>List of HFIs associated with this namespace. Includes the primary HFI at the first position and all secondary HFIs. This array is null-terminated.</dd> 
<dt>transport</dt> 
<dd>Transport Type string (e.g. 'tcp').</dd> 
<dt>traddr</dt> 
<dd>Subsystem Transport Address.</dd> 
<dt>trsvcid</dt> 
<dd>Subsystem Transport Service Identifier.</dd> 
<dt>subsys_port_id</dt> 
<dd>The Subsystem Port ID.</dd> 
<dt>nsid</dt> 
<dd>The Namespace ID of this descriptor or when <i>nid</i> should be used instead.</dd> 
<dt>nid_type</dt> 
<dd>Namespace Identifier Type, see <i>enum nbft_info_nid_type</i>.</dd> 
<dt>nid</dt> 
<dd>The Namespace Identifier value.</dd> 
<dt>subsys_nqn</dt> 
<dd>Subsystem and Namespace NQN.</dd> 
<dt>pdu_header_digest_required</dt> 
<dd>PDU Header Digest (HDGST) Flag: the use of NVM Header Digest Enabled is required.</dd> 
<dt>data_digest_required</dt> 
<dd>Data Digest (DDGST) Flag: the use of NVM Data Digest Enabled is required.</dd> 
<dt>controller_id</dt> 
<dd>Controller ID (SSNS Extended Information Descriptor): The controller ID associated with the Admin Queue or 0 if not supported.</dd> 
<dt>asqsz</dt> 
<dd>Admin Submission Queue Size (SSNS Extended Information Descriptor) or 0 if not supported.</dd> 
<dt>dhcp_root_path_string</dt> 
<dd>DHCP Root Path Override string (SSNS Extended Information Descriptor).</dd> 
<dt>discovered</dt> 
<dd>Indicates that this namespace was acquired through discovery.</dd> 
<dt>unavailable</dt> 
<dd>Namespace is unavailable as indicated by the pre-OS driver.</dd>
</dl>
