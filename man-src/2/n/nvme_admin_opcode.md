---
title: "nvme_admin_opcode(2)"
name: "nvme_admin_opcode"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_admin_opcode/"
description: "enum nvme_admin_opcode – Known NVMe admin opcodes"
---

<p>enum nvme_admin_opcode – Known NVMe admin opcodes</p> <h2>SYNOPSIS</h2>
<p>enum nvme_admin_opcode { nvme_admin_delete_sq , nvme_admin_create_sq , nvme_admin_get_log_page , nvme_admin_delete_cq , nvme_admin_create_cq , nvme_admin_identify , nvme_admin_abort_cmd , nvme_admin_set_features , nvme_admin_get_features , nvme_admin_async_event , nvme_admin_ns_mgmt , nvme_admin_fw_commit , nvme_admin_fw_activate , nvme_admin_fw_download , nvme_admin_dev_self_test , nvme_admin_ns_attach , nvme_admin_keep_alive , nvme_admin_directive_send , nvme_admin_directive_recv , nvme_admin_virtual_mgmt , nvme_admin_nvme_mi_send , nvme_admin_nvme_mi_recv , nvme_admin_capacity_mgmt , nvme_admin_discovery_info_mgmt , nvme_admin_fabric_zoning_recv , nvme_admin_lockdown , nvme_admin_fabric_zoning_lookup , nvme_admin_clear_export_nvm_res , nvme_admin_fabric_zoning_send , nvme_admin_create_export_nvms , nvme_admin_manage_export_nvms , nvme_admin_manage_export_ns , nvme_admin_manage_export_port , nvme_admin_send_disc_log_page , nvme_admin_track_send , nvme_admin_track_receive , nvme_admin_migration_send , nvme_admin_migration_receive , nvme_admin_ctrl_data_queue , nvme_admin_dbbuf , nvme_admin_fabrics , nvme_admin_format_nvm , nvme_admin_security_send , nvme_admin_security_recv , nvme_admin_sanitize_nvm , nvme_admin_load_program , nvme_admin_get_lba_status , nvme_admin_program_act_mgmt , nvme_admin_mem_range_set_mgmt</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>nvme_admin_delete_sq</dt> 
<dd>Delete I/O Submission Queue</dd> 
<dt>nvme_admin_create_sq</dt> 
<dd>Create I/O Submission Queue</dd> 
<dt>nvme_admin_get_log_page</dt> 
<dd>Get Log Page</dd> 
<dt>nvme_admin_delete_cq</dt> 
<dd>Delete I/O Completion Queue</dd> 
<dt>nvme_admin_create_cq</dt> 
<dd>Create I/O Completion Queue</dd> 
<dt>nvme_admin_identify</dt> 
<dd>Identify</dd> 
<dt>nvme_admin_abort_cmd</dt> 
<dd>Abort</dd> 
<dt>nvme_admin_set_features</dt> 
<dd>Set Features</dd> 
<dt>nvme_admin_get_features</dt> 
<dd>Get Features</dd> 
<dt>nvme_admin_async_event</dt> 
<dd>Asynchronous Event Request</dd> 
<dt>nvme_admin_ns_mgmt</dt> 
<dd>Namespace Management</dd> 
<dt>nvme_admin_fw_commit</dt> 
<dd>Firmware Commit</dd> 
<dt>nvme_admin_fw_activate</dt> 
<dd>Firmware Commit</dd> 
<dt>nvme_admin_fw_download</dt> 
<dd>Firmware Image Download</dd> 
<dt>nvme_admin_dev_self_test</dt> 
<dd>Device Self-test</dd> 
<dt>nvme_admin_ns_attach</dt> 
<dd>Namespace Attachment</dd> 
<dt>nvme_admin_keep_alive</dt> 
<dd>Keep Alive</dd> 
<dt>nvme_admin_directive_send</dt> 
<dd>Directive Send</dd> 
<dt>nvme_admin_directive_recv</dt> 
<dd>Directive Receive</dd> 
<dt>nvme_admin_virtual_mgmt</dt> 
<dd>Virtualization Management</dd> 
<dt>nvme_admin_nvme_mi_send</dt> 
<dd>NVMe-MI Send</dd> 
<dt>nvme_admin_nvme_mi_recv</dt> 
<dd>NVMe-MI Receive</dd> 
<dt>nvme_admin_capacity_mgmt</dt> 
<dd>Capacity Management</dd> 
<dt>nvme_admin_discovery_info_mgmt</dt> 
<dd>Discovery Information Management (DIM)</dd> 
<dt>nvme_admin_fabric_zoning_recv</dt> 
<dd>Fabric Zoning Receive</dd> 
<dt>nvme_admin_lockdown</dt> 
<dd>Lockdown</dd> 
<dt>nvme_admin_fabric_zoning_lookup</dt> 
<dd>Fabric Zoning Lookup</dd> 
<dt>nvme_admin_clear_export_nvm_res</dt> 
<dd>Clear Exported NVM Resource Configuration</dd> 
<dt>nvme_admin_fabric_zoning_send</dt> 
<dd>Fabric Zoning Send</dd> 
<dt>nvme_admin_create_export_nvms</dt> 
<dd>Create Exported NVM Subsystem</dd> 
<dt>nvme_admin_manage_export_nvms</dt> 
<dd>Manage Exported NVM Subsystem</dd> 
<dt>nvme_admin_manage_export_ns</dt> 
<dd>Manage Exported Namespace</dd> 
<dt>nvme_admin_manage_export_port</dt> 
<dd>Manage Exported Port</dd> 
<dt>nvme_admin_send_disc_log_page</dt> 
<dd>Send Discovery Log Page</dd> 
<dt>nvme_admin_track_send</dt> 
<dd>Track Send</dd> 
<dt>nvme_admin_track_receive</dt> 
<dd>Track Receive</dd> 
<dt>nvme_admin_migration_send</dt> 
<dd>Migration Send</dd> 
<dt>nvme_admin_migration_receive</dt> 
<dd>Migration Receive</dd> 
<dt>nvme_admin_ctrl_data_queue</dt> 
<dd>Controller Data Queue</dd> 
<dt>nvme_admin_dbbuf</dt> 
<dd>Doorbell Buffer Config</dd> 
<dt>nvme_admin_fabrics</dt> 
<dd>Fabrics Commands</dd> 
<dt>nvme_admin_format_nvm</dt> 
<dd>Format NVM</dd> 
<dt>nvme_admin_security_send</dt> 
<dd>Security Send</dd> 
<dt>nvme_admin_security_recv</dt> 
<dd>Security Receive</dd> 
<dt>nvme_admin_sanitize_nvm</dt> 
<dd>Sanitize</dd> 
<dt>nvme_admin_load_program</dt> 
<dd>Load Program</dd> 
<dt>nvme_admin_get_lba_status</dt> 
<dd>Get LBA Status</dd> 
<dt>nvme_admin_program_act_mgmt</dt> 
<dd>Program Activation Management</dd> 
<dt>nvme_admin_mem_range_set_mgmt</dt> 
<dd>Memory Range Set Management</dd>
</dl>
