---
title: "rtapi_byteorder(3)"
name: "rtapi_byteorder"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_byteorder/"
description: "rtapi_byteorder.h – RTAPI wrappers for linux kernel functionality"
---

<p>rtapi_byteorder.h – RTAPI wrappers for linux kernel functionality</p>
 <h2>SYNTAX</h2>
<p>#include &lt;rtapi_byteorder.h&gt;</p>
<dl> 
<dt>RTAPI_BIG_ENDIAN</dt> 
<dd>Defined to 1 if the platform is big-endian, 0 otherwise</dd> 
<dt>RTAPI_LITTLE_ENDIAN</dt> 
<dd>Defined to 1 if the platform is little-endian, 0 otherwise</dd> 
<dt>RTAPI_FLOAT_BIG_ENDIAN</dt> 
<dd>Defined to 1 if the platform double-precision value is big-endian, 0 otherwise.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>In kernel space, each rtapi_xxx or RTAPI_XXX identifier is mapped to the underlying kernel functionality, if available.</p>
<p>In userspace, or in kernels where the underlying functionality is not provided by a kernel, generally another implementation--possibly with reduced functionality--is provided. (For example, the userspace implementation for rtapi_byteorder_register always succeeds)</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>May be used at any time.</p>
 <h2>RETURN VALUE</h2>
<p>As in Linux.</p>
