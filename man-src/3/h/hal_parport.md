---
title: "hal_parport(3)"
name: "hal_parport"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_parport/"
description: "hal_parport – portable access to PC-style parallel ports"
---

<p>hal_parport – portable access to PC-style parallel ports</p>
 <h2>SYNTAX</h2>
<p>#include &quot;hal_parport.h&quot;</p>
<p>int <b>hal_parport_get</b>(int <i>comp_id</i>, hal_parport_t *<i>port</i>, unsigned short <i>base</i>, unsigned short <i>base_hi</i>, unsigned int <i>modes</i>)</p>
<p>void <b>hal_parport_release</b>(hal_parport_t *<i>port</i>)</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>comp_id</i></dt> 
<dd>A HAL component identifier returned by an earlier call to <b>hal_init</b>.</dd> 
<dt><i>port</i></dt> 
<dd>A pointer to a hal_parport_t structure</dd> 
<dt><i>base</i></dt> 
<dd>The base address of the port (if port &gt;= 16) or the linux port number of the port (if port &lt; 16)</dd> 
<dt><i>base_hi</i></dt> 
<dd>The &quot;high&quot; address of the port (location of the ECP registers), 0 to use a probed high address, or -1 to disable the high address</dd> 
<dt><i>modes</i></dt> 
<dd>Advise the driver of the desired port modes, from &lt;linux/parport.h&gt;. If a linux-detected port does not provide the requested modes, a warning is printed with rtapi_print_msg. This does not make the port request fail, because unfortunately, many systems that have working EPP parports are not detected as such by Linux.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>hal_parport_get</b> allocates a parallel port for exclusive use of the named HAL component. The port must be released with <b>hal_parport_release</b> before the component exits with <b>hal_exit</b>.</p> <h2>HIGH ADDRESS PROBING</h2>
<p>If the port is a parallel port known to Linux, and Linux detected a high I/O address, this value is used. Otherwise, if base+0x400 is not registered to any device, it is used. Otherwise, no address is used. If no high address is detected, port-&gt;base_hi is 0.</p> <h2>PARPORT STRUCTURE</h2><pre>typedef struct
{
    unsigned short base;
    unsigned short base_hi;
    .... // and further unspecified fields
} hal_parport_t;</pre><h2>RETURN VALUE</h2>
<p><b>hal_parport_get</b> returns a HAL status code. On success, <i>port</i> is filled out with information about the allocated port. On failure, the contents of <i>port</i> are undefined except that it is safe (but not required) to pass this port to <b>hal_parport_release</b>.</p>
<p><b>hal_parport_release</b> does not return a value. It always succeeds.</p> <h2>NOTES</h2>
<p>In new code, prefer use of rtapi_parport to hal_parport.</p>
