---
title: "hal_export_funct(3)"
name: "hal_export_funct"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_export_funct/"
description: "hal_export_funct – create a realtime function callable from a thread"
---

<p>hal_export_funct – create a realtime function callable from a thread</p>
 <h2>SYNTAX</h2>
<p>typedef void(*hal_funct_t)(void * <i>arg</i>, long <i>period</i>)</p>
<p>int hal_export_funct(const char *<i>name</i>, hal_funct_t <i>funct</i>, void *<i>arg</i>, int <i>uses_fp</i>, int <i>reentrant</i>, int <i>comp_id</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>The name of the function.  </dd> 
<dt><i>funct</i></dt> 
<dd>The pointer to the function  </dd> 
<dt><i>arg</i></dt> 
<dd>The argument to be passed as the first parameter of <i>funct</i>  </dd> 
<dt><i>uses_fp</i></dt> 
<dd>Nonzero if the function uses floating-point operations, including assignment of floating point values with &quot;=&quot;.  </dd> 
<dt><i>reentrant</i></dt> 
<dd>If reentrant is non-zero, the function may be preempted and called again before the first call completes. Otherwise, it may only be added to one thread.  </dd> 
<dt><i>comp_id</i></dt> 
<dd>A HAL component identifier returned by an earlier call to <b>hal_init</b>.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>hal_export_funct</b> makes a realtime function provided by a component available to the system. A subsequent call to <b>hal_add_funct_to_thread</b> can be used to schedule the execution of the function as needed by the system.</p>
<p>When this function is placed on a HAL thread, and HAL threads are started, <i>funct</i> is called repeatedly with two arguments: <i>void *arg</i> is the same value that was given to <b>hal_export_funct</b>, and <i>long period</i> is the interval between calls in nanoseconds.</p>
<p>Each call to the function should do a small amount of work and return.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a HAL status code.</p>
 <h2>SEE ALSO</h2>
<p><b>hal_create_thread(3hal)</b>, <b>hal_add_funct_to_thread(3hal)</b></p>
