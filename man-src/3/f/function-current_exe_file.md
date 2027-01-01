---
title: "function::current_exe_file(3)"
name: "function-current_exe_file"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-current_exe_file/"
description: "function::current_exe_file – get the file struct pointer for the current task's executable file"
---

<p>function::current_exe_file – get the file struct pointer for the current task's executable file</p> <h2>SYNOPSIS</h2>
<pre><code>    current_exe_file:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns the file struct pointer for the current task's executable file. Note that the file struct pointer isn't locked on return. The return value of this function can be passed to <b>fullpath_struct_file</b> to get the path from the file struct.</p>
