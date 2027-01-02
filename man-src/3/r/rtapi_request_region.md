---
title: "rtapi_request_region(3)"
name: "rtapi_request_region"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_request_region/"
description: "rtapi_region – functions to manage I/O memory regions"
---

<p>rtapi_region – functions to manage I/O memory regions</p>
 <h2>SYNTAX</h2>
<p> <br/> void *rtapi_request_region(unsigned long <i>base</i>, unsigned long int <i>size</i>, const char *<i>name</i>)</p>

<p> <br/> void rtapi_release_region(unsigned long <i>base</i>, unsigned long int <i>size</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>base</i></dt> 
<dd>The base address of the I/O region  </dd> 
<dt><i>size</i></dt> 
<dd>The size of the I/O region  </dd> 
<dt><i>name</i></dt> 
<dd>The name to be shown in /proc/ioports  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_request_region</b> reserves I/O memory starting at <i>base</i> and going for <i>size</i> bytes.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>May be called from realtime init/cleanup code only.</p>
 <h2>RETURN VALUE</h2>
<p><b>rtapi_request_region</b> returns NULL if the allocation fails, and a non-NULL value otherwise.</p>
<p><b>rtapi_release_region</b> has no return value.</p>
