---
title: "rtapi_parport(3)"
name: "rtapi_parport"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_parport/"
description: "rtapi_parport – portable access to PC-style parallel ports"
---

<p>rtapi_parport – portable access to PC-style parallel ports</p>
 <h2>SYNTAX</h2>
<p>#include &quot;rtapi_parport.h&quot;</p>
<p>int <b>rtapi_parport_get</b>(const char *<i>module_name</i>, rtapi_parport_t *<i>port</i>, unsigned short <i>base</i>, unsigned short <i>base_hi</i>, unsigned int <i>modes</i>)</p>
<p>void <b>rtapi_parport_release</b>(rtapi_parport_t *<i>port</i>)</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>module_name</i></dt> 
<dd>By convention, the name of the RTAPI module or HAL component using the parport.</dd> 
<dt><i>port</i></dt> 
<dd>A pointer to a rtapi_parport_t structure</dd> 
<dt><i>base</i></dt> 
<dd>The base address of the port (if port &gt;= 16) or the linux port number of the port (if port &lt; 16)</dd> 
<dt><i>base_hi</i></dt> 
<dd>The &quot;high&quot; address of the port (location of the ECP registers), 0 to use a probed high address, or -1 to disable the high address</dd> 
<dt><i>modes</i></dt> 
<dd>Advise the driver of the desired port modes, from &lt;linux/parport.h&gt;. If a linux-detected port does not provide the requested modes, a warning is printed with rtapi_print_msg. This does not make the port request fail, because unfortunately, many systems that have working EPP parports are not detected as such by Linux.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_parport_get</b> allocates a parallel port for exclusive use of the named hal component. If successful, access the port with I/O calls such as rtapi_inb at address based at the <b>base</b> or <b>base_hi</b> addresses. The port must be released with <b>rtapi_parport_release</b> before the component exits with <b>rtapi_exit</b>.</p> <h2>HIGH ADDRESS PROBING</h2>
<p>If the port is a parallel port known to Linux, and Linux detected a high I/O address, this value is used. Otherwise, if base+0x400 is not registered to any device, it is used. Otherwise, no address is used. If no high address is detected, port-&gt;base_hi is 0.</p> <h2>PARPORT STRUCTURE</h2><pre>typedef struct
{
    unsigned short base;
    unsigned short base_hi;
    .... // and further unspecified fields
} rtapi_parport_t;</pre><h2>RETURN VALUE</h2>
<p><b>rtapi_parport_get</b> returns a HAL status code. On success, <i>port</i> is filled out with information about the allocated port. On failure, the contents of <i>port</i> are undefined except that it is safe (but not required) to pass this port to <b>rtapi_parport_release</b>.</p>
<p><b>rtapi_parport_release</b> does not return a value. It always succeeds.</p> <h2>NOTES</h2>
<p>In new code, prefer use of rtapi_parport to rtapi_parport.</p>
