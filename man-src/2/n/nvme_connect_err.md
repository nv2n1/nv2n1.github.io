---
title: "nvme_connect_err(2)"
name: "nvme_connect_err"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_connect_err/"
description: "enum nvme_connect_err – nvme connect error codes"
---

<p>enum nvme_connect_err – nvme connect error codes</p> <h2>SYNOPSIS</h2>
<p>enum nvme_connect_err { ENVME_CONNECT_RESOLVE , ENVME_CONNECT_ADDRFAM , ENVME_CONNECT_TRADDR , ENVME_CONNECT_TARG , ENVME_CONNECT_AARG , ENVME_CONNECT_OPEN , ENVME_CONNECT_WRITE , ENVME_CONNECT_READ , ENVME_CONNECT_PARSE , ENVME_CONNECT_INVAL_TR , ENVME_CONNECT_LOOKUP_SUBSYS_NAME , ENVME_CONNECT_LOOKUP_SUBSYS , ENVME_CONNECT_ALREADY , ENVME_CONNECT_INVAL , ENVME_CONNECT_ADDRINUSE , ENVME_CONNECT_NODEV , ENVME_CONNECT_OPNOTSUPP , ENVME_CONNECT_CONNREFUSED , ENVME_CONNECT_ADDRNOTAVAIL , ENVME_CONNECT_IGNORED , ENVME_CONNECT_NOKEY</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>ENVME_CONNECT_RESOLVE</dt> 
<dd>failed to resolve host</dd> 
<dt>ENVME_CONNECT_ADDRFAM</dt> 
<dd>unrecognized address family</dd> 
<dt>ENVME_CONNECT_TRADDR</dt> 
<dd>failed to get traddr</dd> 
<dt>ENVME_CONNECT_TARG</dt> 
<dd>need a transport (-t) argument</dd> 
<dt>ENVME_CONNECT_AARG</dt> 
<dd>need a address (-a) argument</dd> 
<dt>ENVME_CONNECT_OPEN</dt> 
<dd>failed to open nvme-fabrics device</dd> 
<dt>ENVME_CONNECT_WRITE</dt> 
<dd>failed to write to nvme-fabrics device</dd> 
<dt>ENVME_CONNECT_READ</dt> 
<dd>failed to read from nvme-fabrics device</dd> 
<dt>ENVME_CONNECT_PARSE</dt> 
<dd>failed to parse ctrl info</dd> 
<dt>ENVME_CONNECT_INVAL_TR</dt> 
<dd>invalid transport type</dd> 
<dt>ENVME_CONNECT_LOOKUP_SUBSYS_NAME</dt> 
<dd>failed to lookup subsystem name</dd> 
<dt>ENVME_CONNECT_LOOKUP_SUBSYS</dt> 
<dd>failed to lookup subsystem</dd> 
<dt>ENVME_CONNECT_ALREADY</dt> 
<dd>the connect attempt failed, already connected</dd> 
<dt>ENVME_CONNECT_INVAL</dt> 
<dd>invalid arguments/configuration</dd> 
<dt>ENVME_CONNECT_ADDRINUSE</dt> 
<dd>hostnqn already in use</dd> 
<dt>ENVME_CONNECT_NODEV</dt> 
<dd>invalid interface</dd> 
<dt>ENVME_CONNECT_OPNOTSUPP</dt> 
<dd>not supported</dd> 
<dt>ENVME_CONNECT_CONNREFUSED</dt> 
<dd>connection refused</dd> 
<dt>ENVME_CONNECT_ADDRNOTAVAIL</dt> 
<dd>cannot assign requested address</dd> 
<dt>ENVME_CONNECT_IGNORED</dt> 
<dd>connect attempt is ignored due to configuration</dd> 
<dt>ENVME_CONNECT_NOKEY</dt> 
<dd>the TLS key is missing</dd>
</dl>
