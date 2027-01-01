---
title: "nvme_io_control_flags(2)"
name: "nvme_io_control_flags"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_io_control_flags/"
description: "enum nvme_io_control_flags – I/O control flags"
---

<p>enum nvme_io_control_flags – I/O control flags</p> <h2>SYNOPSIS</h2>
<p>enum nvme_io_control_flags { NVME_IO_DTYPE_STREAMS , NVME_IO_NSZ , NVME_IO_STC , NVME_IO_DEAC , NVME_IO_ZNS_APPEND_PIREMAP , NVME_IO_PRINFO_PRCHK_REF , NVME_IO_PRINFO_PRCHK_APP , NVME_IO_PRINFO_PRCHK_GUARD , NVME_IO_PRINFO_PRACT , NVME_IO_FUA , NVME_IO_LR</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_IO_DTYPE_STREAMS</dt> 
<dd>Directive Type Streams</dd> 
<dt>NVME_IO_NSZ</dt> 
<dd>Namespace Zeroes</dd> 
<dt>NVME_IO_STC</dt> 
<dd>Storage Tag Check</dd> 
<dt>NVME_IO_DEAC</dt> 
<dd>Deallocate</dd> 
<dt>NVME_IO_ZNS_APPEND_PIREMAP</dt> 
<dd>Protection Information Remap</dd> 
<dt>NVME_IO_PRINFO_PRCHK_REF</dt> 
<dd>Protection Information Check Reference Tag</dd> 
<dt>NVME_IO_PRINFO_PRCHK_APP</dt> 
<dd>Protection Information Check Application Tag</dd> 
<dt>NVME_IO_PRINFO_PRCHK_GUARD</dt> 
<dd>Protection Information Check Guard field</dd> 
<dt>NVME_IO_PRINFO_PRACT</dt> 
<dd>Protection Information Action</dd> 
<dt>NVME_IO_FUA</dt> 
<dd>Force Unit Access</dd> 
<dt>NVME_IO_LR</dt> 
<dd>Limited Retry</dd>
</dl>
