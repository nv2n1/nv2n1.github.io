---
title: "rtapi_div_u64_rem(3)"
name: "rtapi_div_u64_rem"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_div_u64_rem/"
description: "rtapi_div_u64 – unsigned division of a 64-bit number by a 32-bit number"
---

<p>rtapi_div_u64 – unsigned division of a 64-bit number by a 32-bit number</p>
 <h2>SYNTAX</h2>
<p>__u64 rtapi_div_u64_rem(__u64 <i>dividend</i>, __u32 <i>divisor</i>, __u32 *<i>remainder</i>)</p>
<p>__u64 rtapi_div_u64(__u64 <i>dividend</i>, __u32 <i>divisor</i>)</p>
<p>__s64 rtapi_div_s64(__s64 <i>dividend</i>, __s32 <i>divisor</i>)</p>
<p>__s64 rtapi_div_s64_rem(__s64 <i>dividend</i>, __s32 <i>divisor</i>, __s32 *<i>remainder</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>dividend</i></dt> 
<dd>The value to be divided</dd> 
<dt><i>divisor</i></dt> 
<dd>The value to divide by</dd> 
<dt><i>remainder</i></dt> 
<dd>Pointer to the location to store the remainder. This may not be a NULL pointer. If the remainder is not desired, call <b>rtapi_div_u64</b> or <b>rtapi_div_s64</b>.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform integer division (and optionally compute the remainder) with a 64-bit dividend and 32-bit divisor.</p>
 <h2>RETURN VALUE</h2>
<p>The result of integer division of <i>dividend / divisor</i>. In versions with the <i>remainder</i> argument, the remainder is stored in the pointed-to location.</p>
 <h2>NOTES</h2>
<p>If the result of the division does not fit in the return type, the result is undefined.</p>
<p>This function exists because in kernel space the use of the division operator on a 64-bit type can lead to an undefined symbol such as __umoddi3 when the module is loaded.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>May be called from init/cleanup code and from within realtime tasks. Available in non-realtime components.</p>
