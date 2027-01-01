---
title: "tapset::signal(3)"
name: "tapset-signal"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-signal/"
description: "tapset::signal – systemtap signal tapset"
---

<p>tapset::signal – systemtap signal tapset</p>
 <h2>DESCRIPTION</h2><p> This family of probe points is used to probe signal activities. <br/> Since there are so many signals sent to processes at any given <br/> point, it is advisable to filter the information according to the <br/> requirements. For example, filter only for a particular signal <br/> (if sig==2) or for a particular process (if pid_name==stap).</p>

<dl> 
<dt><b>signal.send</b></dt> 
<dd>Signal being sent to a process</dd>
<dd>See <i>probe::signal.send</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.send.return</b></dt> 
<dd>Signal being sent to a process completed (deprecated in SystemTap 2.1)</dd>
<dd>See <i>probe::signal.send.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.checkperm</b></dt> 
<dd>Check being performed on a sent signal</dd>
<dd>See <i>probe::signal.checkperm</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.checkperm.return</b></dt> 
<dd>Check performed on a sent signal completed</dd>
<dd>See <i>probe::signal.checkperm.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.wakeup</b></dt> 
<dd>Sleeping process being wakened for signal</dd>
<dd>See <i>probe::signal.wakeup</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.check_ignored</b></dt> 
<dd>Checking to see signal is ignored</dd>
<dd>See <i>probe::signal.check_ignored</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.check_ignored.return</b></dt> 
<dd>Check to see signal is ignored completed</dd>
<dd>See <i>probe::signal.check_ignored.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.force_segv</b></dt> 
<dd>Forcing send of SIGSEGV</dd>
<dd>See <i>probe::signal.force_segv</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.force_segv.return</b></dt> 
<dd>Forcing send of SIGSEGV complete</dd>
<dd>See <i>probe::signal.force_segv.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.syskill</b></dt> 
<dd>Sending kill signal to a process</dd>
<dd>See <i>probe::signal.syskill</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.syskill.return</b></dt> 
<dd>Sending kill signal completed</dd>
<dd>See <i>probe::signal.syskill.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.sys_tkill</b></dt> 
<dd>Sending a kill signal to a thread</dd>
<dd>See <i>probe::signal.sys_tkill</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.systkill.return</b></dt> 
<dd>Sending kill signal to a thread completed</dd>
<dd>See <i>probe::signal.systkill.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.sys_tgkill</b></dt> 
<dd>Sending kill signal to a thread group</dd>
<dd>See <i>probe::signal.sys_tgkill</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.sys_tgkill.return</b></dt> 
<dd>Sending kill signal to a thread group completed</dd>
<dd>See <i>probe::signal.sys_tgkill.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.send_sig_queue</b></dt> 
<dd>Queuing a signal to a process</dd>
<dd>See <i>probe::signal.send_sig_queue</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.send_sig_queue.return</b></dt> 
<dd>Queuing a signal to a process completed</dd>
<dd>See <i>probe::signal.send_sig_queue.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.pending</b></dt> 
<dd>Examining pending signal</dd>
<dd>See <i>probe::signal.pending</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.pending.return</b></dt> 
<dd>Examination of pending signal completed</dd>
<dd>See <i>probe::signal.pending.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.handle</b></dt> 
<dd>Signal handler being invoked</dd>
<dd>See <i>probe::signal.handle</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.handle.return</b></dt> 
<dd>Signal handler invocation completed</dd>
<dd>See <i>probe::signal.handle.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.do_action</b></dt> 
<dd>Examining or changing a signal action</dd>
<dd>See <i>probe::signal.do_action</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.do_action.return</b></dt> 
<dd>Examining or changing a signal action completed</dd>
<dd>See <i>probe::signal.do_action.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.procmask</b></dt> 
<dd>Examining or changing blocked signals</dd>
<dd>See <i>probe::signal.procmask</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.procmask.return</b></dt> 
<dd>Examining or changing blocked signals completed</dd>
<dd>See <i>probe::signal.procmask.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal.flush</b></dt> 
<dd>Flushing all pending signals for a task</dd>
<dd>See <i>probe::signal.flush</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>get_sa_flags</b></dt> 
<dd>Returns the numeric value of sa_flags</dd>
<dd>See <i>function::get_sa_flags</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>get_sa_handler</b></dt> 
<dd>Returns the numeric value of sa_handler</dd>
<dd>See <i>function::get_sa_handler</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sigset_mask_str</b></dt> 
<dd>Returns the string representation of a sigset</dd>
<dd>See <i>function::sigset_mask_str</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>is_sig_blocked</b></dt> 
<dd>Returns 1 if the signal is currently blocked, or 0 if it is not</dd>
<dd>See <i>function::is_sig_blocked</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sa_flags_str</b></dt> 
<dd>Returns the string representation of sa_flags</dd>
<dd>See <i>function::sa_flags_str</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sa_handler</b></dt> 
<dd>Returns the string representation of an sa_handler</dd>
<dd>See <i>function::sa_handler</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>signal_str</b></dt> 
<dd>Returns the string representation of a signal number</dd>
<dd>See <i>function::signal_str</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::get_sa_flags</i>(3stap), <i>function::get_sa_handler</i>(3stap), <i>function::sigset_mask_str</i>(3stap), <i>function::is_sig_blocked</i>(3stap), <i>function::sa_flags_str</i>(3stap), <i>function::sa_handler</i>(3stap), <i>function::signal_str</i>(3stap), <i>probe::signal.send</i>(3stap), <i>probe::signal.send.return</i>(3stap), <i>probe::signal.checkperm</i>(3stap), <i>probe::signal.checkperm.return</i>(3stap), <i>probe::signal.wakeup</i>(3stap), <i>probe::signal.check_ignored</i>(3stap), <i>probe::signal.check_ignored.return</i>(3stap), <i>probe::signal.force_segv</i>(3stap), <i>probe::signal.force_segv.return</i>(3stap), <i>probe::signal.syskill</i>(3stap), <i>probe::signal.syskill.return</i>(3stap), <i>probe::signal.sys_tkill</i>(3stap), <i>probe::signal.systkill.return</i>(3stap), <i>probe::signal.sys_tgkill</i>(3stap), <i>probe::signal.sys_tgkill.return</i>(3stap), <i>probe::signal.send_sig_queue</i>(3stap), <i>probe::signal.send_sig_queue.return</i>(3stap), <i>probe::signal.pending</i>(3stap), <i>probe::signal.pending.return</i>(3stap), <i>probe::signal.handle</i>(3stap), <i>probe::signal.handle.return</i>(3stap), <i>probe::signal.do_action</i>(3stap), <i>probe::signal.do_action.return</i>(3stap), <i>probe::signal.procmask</i>(3stap), <i>probe::signal.procmask.return</i>(3stap), <i>probe::signal.flush</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
