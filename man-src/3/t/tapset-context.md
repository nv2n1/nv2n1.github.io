---
title: "tapset::context(3)"
name: "tapset-context"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-context/"
description: "tapset::context – systemtap context tapset"
---

<p>tapset::context – systemtap context tapset</p>
 <h2>DESCRIPTION</h2><p> Context functions provide additional information about where an event occurred. These functions can provide information such as a backtrace to where the event occurred and the current register values for the processor.</p>

<dl> 
<dt><b>print_regs</b></dt> 
<dd>Print a register dump</dd>
<dd>See <i>function::print_regs</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>pp</b></dt> 
<dd>Returns the active probe point</dd>
<dd>See <i>function::pp</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ppfunc</b></dt> 
<dd>Returns the function name parsed from pp()</dd>
<dd>See <i>function::ppfunc</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>probe_type</b></dt> 
<dd>The low level probe handler type of the current probe.</dd>
<dd>See <i>function::probe_type</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>execname</b></dt> 
<dd>Returns the execname of a target process (or group of processes)</dd>
<dd>See <i>function::execname</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>pexecname</b></dt> 
<dd>Returns the execname of a target process's parent process</dd>
<dd>See <i>function::pexecname</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>pid</b></dt> 
<dd>Returns the ID of a target process</dd>
<dd>See <i>function::pid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ns_pid</b></dt> 
<dd>Returns the ID of a target process as seen in a pid namespace</dd>
<dd>See <i>function::ns_pid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tid</b></dt> 
<dd>Returns the thread ID of a target process</dd>
<dd>See <i>function::tid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ns_tid</b></dt> 
<dd>Returns the thread ID of a target process as seen in a pid namespace</dd>
<dd>See <i>function::ns_tid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ppid</b></dt> 
<dd>Returns the process ID of a target process's parent process</dd>
<dd>See <i>function::ppid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ns_ppid</b></dt> 
<dd>Returns the process ID of a target process's parent process as seen in a pid namespace</dd>
<dd>See <i>function::ns_ppid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>pgrp</b></dt> 
<dd>Returns the process group ID of the current process</dd>
<dd>See <i>function::pgrp</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ns_pgrp</b></dt> 
<dd>Returns the process group ID of the current process as seen in a pid namespace</dd>
<dd>See <i>function::ns_pgrp</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sid</b></dt> 
<dd>Returns the session ID of the current process</dd>
<dd>See <i>function::sid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ns_sid</b></dt> 
<dd>Returns the session ID of the current process as seen in a pid namespace</dd>
<dd>See <i>function::ns_sid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>gid</b></dt> 
<dd>Returns the group ID of a target process</dd>
<dd>See <i>function::gid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ns_gid</b></dt> 
<dd>Returns the group ID of a target process as seen in a user namespace</dd>
<dd>See <i>function::ns_gid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>egid</b></dt> 
<dd>Returns the effective gid of a target process</dd>
<dd>See <i>function::egid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ns_egid</b></dt> 
<dd>Returns the effective gid of a target process as seen in a user namespace</dd>
<dd>See <i>function::ns_egid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>uid</b></dt> 
<dd>Returns the user ID of a target process</dd>
<dd>See <i>function::uid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ns_uid</b></dt> 
<dd>Returns the user ID of a target process as seen in a user namespace</dd>
<dd>See <i>function::ns_uid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>euid</b></dt> 
<dd>Return the effective uid of a target process</dd>
<dd>See <i>function::euid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ns_euid</b></dt> 
<dd>Returns the effective user ID of a target process as seen in a user namespace</dd>
<dd>See <i>function::ns_euid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>is_myproc</b></dt> 
<dd>Determines if the current probe point has occurred in the user's own process</dd>
<dd>See <i>function::is_myproc</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>cpuid</b></dt> 
<dd>Returns the current cpu number</dd>
<dd>See <i>function::cpuid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>cpu</b></dt> 
<dd>Returns the current cpu number</dd>
<dd>See <i>function::cpu</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>registers_valid</b></dt> 
<dd>Determines validity of register() and u_register() in current context</dd>
<dd>See <i>function::registers_valid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>user_mode</b></dt> 
<dd>Determines if probe point occurs in user-mode</dd>
<dd>See <i>function::user_mode</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>is_return</b></dt> 
<dd>Whether the current probe context is a return probe</dd>
<dd>See <i>function::is_return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>target</b></dt> 
<dd>Return the process ID of the target process</dd>
<dd>See <i>function::target</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>module_name</b></dt> 
<dd>The module name of the current script</dd>
<dd>See <i>function::module_name</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>module_size</b></dt> 
<dd>The module size of the current script</dd>
<dd>See <i>function::module_size</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stp_pid</b></dt> 
<dd>The process id of the stapio process</dd>
<dd>See <i>function::stp_pid</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>remote_id</b></dt> 
<dd>The index of this instance in a remote execution.</dd>
<dd>See <i>function::remote_id</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>remote_uri</b></dt> 
<dd>The name of this instance in a remote execution.</dd>
<dd>See <i>function::remote_uri</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stack_size</b></dt> 
<dd>Return the size of the kernel stack</dd>
<dd>See <i>function::stack_size</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stack_used</b></dt> 
<dd>Returns the amount of kernel stack used</dd>
<dd>See <i>function::stack_used</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stack_unused</b></dt> 
<dd>Returns the amount of kernel stack currently available</dd>
<dd>See <i>function::stack_unused</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>addr</b></dt> 
<dd>Address of the current probe point.</dd>
<dd>See <i>function::addr</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>uaddr</b></dt> 
<dd>User space address of current running task</dd>
<dd>See <i>function::uaddr</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>cmdline_args</b></dt> 
<dd>Fetch command line arguments from current process</dd>
<dd>See <i>function::cmdline_args</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>cmdline_arg</b></dt> 
<dd>Fetch a command line argument</dd>
<dd>See <i>function::cmdline_arg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>cmdline_str</b></dt> 
<dd>Fetch all command line arguments from current process</dd>
<dd>See <i>function::cmdline_str</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::print_regs</i>(3stap), <i>function::pp</i>(3stap), <i>function::ppfunc</i>(3stap), <i>function::probe_type</i>(3stap), <i>function::execname</i>(3stap), <i>function::pexecname</i>(3stap), <i>function::pid</i>(3stap), <i>function::ns_pid</i>(3stap), <i>function::tid</i>(3stap), <i>function::ns_tid</i>(3stap), <i>function::ppid</i>(3stap), <i>function::ns_ppid</i>(3stap), <i>function::pgrp</i>(3stap), <i>function::ns_pgrp</i>(3stap), <i>function::sid</i>(3stap), <i>function::ns_sid</i>(3stap), <i>function::gid</i>(3stap), <i>function::ns_gid</i>(3stap), <i>function::egid</i>(3stap), <i>function::ns_egid</i>(3stap), <i>function::uid</i>(3stap), <i>function::ns_uid</i>(3stap), <i>function::euid</i>(3stap), <i>function::ns_euid</i>(3stap), <i>function::is_myproc</i>(3stap), <i>function::cpuid</i>(3stap), <i>function::cpu</i>(3stap), <i>function::registers_valid</i>(3stap), <i>function::user_mode</i>(3stap), <i>function::is_return</i>(3stap), <i>function::target</i>(3stap), <i>function::module_name</i>(3stap), <i>function::module_size</i>(3stap), <i>function::stp_pid</i>(3stap), <i>function::remote_id</i>(3stap), <i>function::remote_uri</i>(3stap), <i>function::stack_size</i>(3stap), <i>function::stack_used</i>(3stap), <i>function::stack_unused</i>(3stap), <i>function::addr</i>(3stap), <i>function::uaddr</i>(3stap), <i>function::cmdline_args</i>(3stap), <i>function::cmdline_arg</i>(3stap), <i>function::cmdline_str</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
