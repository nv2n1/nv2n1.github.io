---
title: "hal_start_threads(3)"
name: "hal_start_threads"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_start_threads/"
description: "hal_start_threads – Allow HAL threads to begin executing"
---

<p>hal_start_threads – Allow HAL threads to begin executing</p>
 <h2>SYNTAX</h2>
<p>int hal_start_threads()</p>

<p>int hal_stop_threads()</p>
  <h2>DESCRIPTION</h2>
<p><b>hal_start_threads</b> starts all threads that have been created. This is the point at which realtime functions start being called.</p>
<p><b>hal_stop_threads</b> stops all threads that were previously started by <b>hal_start_threads</b>. It should be called before any component that is part of a system exits.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a HAL status code.</p>
 <h2>SEE ALSO</h2>
<p><b>hal_export_funct(3hal)</b>, <b>hal_create_thread(3hal)</b>, <b>hal_add_funct_to_thread(3hal)</b></p>
