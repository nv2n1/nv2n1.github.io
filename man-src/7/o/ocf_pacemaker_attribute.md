---
title: "ocf_pacemaker_attribute(7)"
name: "ocf_pacemaker_attribute"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_pacemaker_attribute/"
description: "ocf_pacemaker_attribute – Manages a node attribute"
---

<p>ocf_pacemaker_attribute – Manages a node attribute</p> <h2>SYNOPSIS</h2>
<p>[OCF_RESKEY_state=string] [OCF_RESKEY_name=string] [OCF_RESKEY_active_value=string] [OCF_RESKEY_inactive_value=string]</p><p>attribute [start | stop | monitor | reload | migrate_to | migrate_from | validate-all | meta-data]</p><h2>DESCRIPTION</h2>
<p>This resource agent controls a node attribute for the node it's running on. It sets the attribute one way when started, and another way when stopped, according to the configuration parameters.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>OCF_RESKEY_state</b> = string [/run/opa-RESOURCENAME.state]</p>
<p>State file</p><p>Full path of a temporary file to store the resource state in</p> <p><b>OCF_RESKEY_name</b> = string [opa-RESOURCENAME]</p>
<p>Attribute name</p><p>Name of node attribute to manage</p> <p><b>OCF_RESKEY_active_value</b> = string [1]</p>
<p>Attribute value when active</p><p>Value to use for node attribute when resource becomes active (empty string is discouraged, because monitor cannot distinguish it from a query error)</p> <p><b>OCF_RESKEY_inactive_value</b> = string [0]</p>
<p>Attribute value when inactive</p><p>Value to use for node attribute when resource becomes inactive</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
