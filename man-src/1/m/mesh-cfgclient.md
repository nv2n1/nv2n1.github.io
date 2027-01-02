---
title: "mesh-cfgclient(1)"
name: "mesh-cfgclient"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mesh-cfgclient/"
description: "mesh-cfgclient: – generate tool a mesh configuration file in JSON format"
---

<p>mesh-cfgclient: – generate tool a mesh configuration file in JSON format</p> <h2>DESCRIPTION</h2>
<p>mesh-cfgclient: - generate tool a mesh configuration file in JSON format Usage:</p>
<dl> 
 
<dd>mesh-cfgclient [--options] [commands]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--config</b></dt> 
<dd>Configuration file</dd> 
<dt><b>--address-start</b></dt> 
<dd>Starting unicast address for remote nodes</dd> 
<dt><b>--address-range</b></dt> 
<dd>Net index for provisioning subnet</dd> 
<dt><b>--net-index</b></dt> 
<dd>(null)</dd> 
<dt><b>--monitor</b></dt> 
<dd>Enable monitor output</dd> 
<dt><b>--timeout</b></dt> 
<dd>Timeout in seconds for non-interactive mode</dd> 
<dt><b>--version</b></dt> 
<dd>Display version</dd> 
<dt><b>--help</b></dt> 
<dd>Display help</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt>create</dt> 
<dd>Create new mesh network with one initial node</dd> 
<dt>discover-unprovisioned</dt> 
<dd>Look for devices to provision</dd> 
<dt>appkey-create</dt> 
<dd>Create a new local AppKey</dd> 
<dt>appkey-import</dt> 
<dd>Import a new local AppKey</dd> 
<dt>appkey-update</dt> 
<dd>Update local AppKey</dd> 
<dt>appkey-delete</dt> 
<dd>Delete local AppKey</dd> 
<dt>subnet-create</dt> 
<dd>Create a new local subnet (NetKey)</dd> 
<dt>subnet-import</dt> 
<dd>Import a new local subnet (NetKey)</dd> 
<dt>subnet-update</dt> 
<dd>Update local subnet (NetKey)</dd> 
<dt>subnet-delete</dt> 
<dd>Delete local subnet (NetKey)</dd> 
<dt>subnet-set-phase</dt> 
<dd>Set subnet (NetKey) phase</dd> 
<dt>list-unprovisioned</dt> 
<dd>List unprovisioned devices</dd> 
<dt>provision</dt> 
<dd>Initiate provisioning</dd> 
<dt>node-import</dt> 
<dd>Import an externally provisioned remote node</dd> 
<dt>list-nodes</dt> 
<dd>List remote mesh nodes</dd> 
<dt>keys</dt> 
<dd>List available keys</dd>
</dl>
