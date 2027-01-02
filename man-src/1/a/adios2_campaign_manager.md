---
title: "adios2_campaign_manager(1)"
name: "adios2_campaign_manager"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adios2_campaign_manager/"
description: "adios2_campaign_manager – ADIOS2 utility"
---

<p>adios2_campaign_manager – ADIOS2 utility</p> <h2>DESCRIPTION</h2>
<p>usage: adios2_campaign_manager [-h] [--verbose]</p>
<dl> 
<dt>[--campaign_store CAMPAIGN_STORE]</dt> 
<dd>[--hostname HOSTNAME] [-f FILES [FILES ...]] {create,update,delete,info,list} [campaign]</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>{create,update,delete,info,list}</dt> 
<dd>Command: create/update/delete/info/list</dd> 
<dt>campaign</dt> 
<dd>Campaign name or path, with .aca or without</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>More verbosity</dd> 
<dt><b>--campaign_store</b> CAMPAIGN_STORE, <b>-s</b> CAMPAIGN_STORE</dt> 
<dd>Path to local campaign store</dd> 
<dt><b>--hostname</b> HOSTNAME, <b>-n</b> HOSTNAME</dt> 
<dd>Host name unique for hosts in a campaign</dd> 
<dt><b>-f</b> FILES [FILES ...], <b>--files</b> FILES [FILES ...]</dt> 
<dd>Add ADIOS files manually</dd>
</dl>
