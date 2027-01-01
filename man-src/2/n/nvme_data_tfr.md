---
title: "nvme_data_tfr(2)"
name: "nvme_data_tfr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_data_tfr/"
description: "enum nvme_data_tfr – Data transfer direction of the command"
---

<p>enum nvme_data_tfr – Data transfer direction of the command</p> <h2>SYNOPSIS</h2>
<p>enum nvme_data_tfr { NVME_DATA_TFR_NO_DATA_TFR , NVME_DATA_TFR_HOST_TO_CTRL , NVME_DATA_TFR_CTRL_TO_HOST , NVME_DATA_TFR_BIDIRECTIONAL</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_DATA_TFR_NO_DATA_TFR</dt> 
<dd>No data transfer</dd> 
<dt>NVME_DATA_TFR_HOST_TO_CTRL</dt> 
<dd>Host to controller</dd> 
<dt>NVME_DATA_TFR_CTRL_TO_HOST</dt> 
<dd>Controller to host</dd> 
<dt>NVME_DATA_TFR_BIDIRECTIONAL</dt> 
<dd>Bidirectional</dd>
</dl>
