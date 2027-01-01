---
title: "tapset::task(3)"
name: "tapset-task"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-task/"
description: "tapset::task – systemtap task tapset"
---

<p>tapset::task – systemtap task tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>task_current</b></dt> 
<dd>The current task_struct of the current task</dd>
<dd>See <i>function::task_current</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_parent</b></dt> 
<dd>The task_struct of the parent task</dd>
<dd>See <i>function::task_parent</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_state</b></dt> 
<dd>The state of the task</dd>
<dd>See <i>function::task_state</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_execname</b></dt> 
<dd>The name of the task</dd>
<dd>See <i>function::task_execname</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_pid</b></dt> 
<dd>The process identifier of the task</dd>
<dd>See <i>function::task_pid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_ns_pid</b></dt> 
<dd>The process identifier of the task</dd>
<dd>See <i>function::task_ns_pid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>pid2task</b></dt> 
<dd>The task_struct of the given process identifier</dd>
<dd>See <i>function::pid2task</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>pid2execname</b></dt> 
<dd>The name of the given process identifier</dd>
<dd>See <i>function::pid2execname</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_tid</b></dt> 
<dd>The thread identifier of the task</dd>
<dd>See <i>function::task_tid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_ns_tid</b></dt> 
<dd>The thread identifier of the task as seen in a namespace</dd>
<dd>See <i>function::task_ns_tid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_gid</b></dt> 
<dd>The group identifier of the task</dd>
<dd>See <i>function::task_gid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_ns_gid</b></dt> 
<dd>The group identifier of the task as seen in a namespace</dd>
<dd>See <i>function::task_ns_gid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_egid</b></dt> 
<dd>The effective group identifier of the task</dd>
<dd>See <i>function::task_egid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_ns_egid</b></dt> 
<dd>The effective group identifier of the task</dd>
<dd>See <i>function::task_ns_egid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_uid</b></dt> 
<dd>The user identifier of the task</dd>
<dd>See <i>function::task_uid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_ns_uid</b></dt> 
<dd>The user identifier of the task</dd>
<dd>See <i>function::task_ns_uid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_euid</b></dt> 
<dd>The effective user identifier of the task</dd>
<dd>See <i>function::task_euid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_ns_euid</b></dt> 
<dd>The effective user identifier of the task</dd>
<dd>See <i>function::task_ns_euid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_prio</b></dt> 
<dd>The priority value of the task</dd>
<dd>See <i>function::task_prio</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_nice</b></dt> 
<dd>The nice value of the task</dd>
<dd>See <i>function::task_nice</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_cpu</b></dt> 
<dd>The scheduled cpu of the task</dd>
<dd>See <i>function::task_cpu</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_open_file_handles</b></dt> 
<dd>The number of open files of the task</dd>
<dd>See <i>function::task_open_file_handles</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_max_file_handles</b></dt> 
<dd>The max number of open files for the task</dd>
<dd>See <i>function::task_max_file_handles</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::task_current</i>(3stap), <i>function::task_parent</i>(3stap), <i>function::task_state</i>(3stap), <i>function::task_execname</i>(3stap), <i>function::task_pid</i>(3stap), <i>function::task_ns_pid</i>(3stap), <i>function::pid2task</i>(3stap), <i>function::pid2execname</i>(3stap), <i>function::task_tid</i>(3stap), <i>function::task_ns_tid</i>(3stap), <i>function::task_gid</i>(3stap), <i>function::task_ns_gid</i>(3stap), <i>function::task_egid</i>(3stap), <i>function::task_ns_egid</i>(3stap), <i>function::task_uid</i>(3stap), <i>function::task_ns_uid</i>(3stap), <i>function::task_euid</i>(3stap), <i>function::task_ns_euid</i>(3stap), <i>function::task_prio</i>(3stap), <i>function::task_nice</i>(3stap), <i>function::task_cpu</i>(3stap), <i>function::task_open_file_handles</i>(3stap), <i>function::task_max_file_handles</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
