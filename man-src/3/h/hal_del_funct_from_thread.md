---
title: "hal_del_funct_from_thread(3)"
name: "hal_del_funct_from_thread"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_del_funct_from_thread/"
description: "hal_add_funct_to_thread – cause a function to be executed at regular intervals"
---

<p>hal_add_funct_to_thread – cause a function to be executed at regular intervals</p>
 <h2>SYNTAX</h2>
<p>int hal_add_funct_to_thread(const char *<i>funct_name</i>, const char *<i>thread_name</i>, int position)</p>
<p>int hal_del_funct_from_thread(const char *<i>funct_name</i>, const char *<i>thread_name</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>funct_name</i></dt> 
<dd>The name of the function.  </dd> 
<dt><i>thread_name</i></dt> 
<dd>The name of the thread.  </dd> 
<dt><i>position</i></dt> 
<dd>The desired location within the thread. This determines when the function will run, in relation to other functions in the thread. A positive number indicates the desired location as measured from the beginning of the thread, and a negative is measured from the end. So +1 means this function will become the first one to run, +5 means it will be the fifth one to run, -2 means it will be next to last, and -1 means it will be last. Zero is illegal.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>hal_add_funct_to_thread</b> adds a function exported by a realtime HAL component to a realtime thread. This determines how often and in what order functions are executed.</p>
<p><b>hal_del_funct_from_thread</b> removes a function from a thread.</p> <h2>RETURN VALUE</h2>
<p>Returns a HAL status code.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from realtime init code, not from other realtime or non-realtime code.</p>
 <h2>SEE ALSO</h2>
<p><b>hal_thread_new(3hal)</b>, <b>hal_export_funct(3hal)</b></p>
