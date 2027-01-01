---
title: "tapset::ioscheduler(3)"
name: "tapset-ioscheduler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-ioscheduler/"
description: "tapset::ioscheduler – systemtap ioscheduler tapset"
---

<p>tapset::ioscheduler – systemtap ioscheduler tapset</p>
 <h2>DESCRIPTION</h2><p> This family of probe points is used to probe IO scheduler activities.</p>

<dl> 
<dt><b>ioscheduler.elv_next_request</b></dt> 
<dd>Fires when a request is retrieved from the request queue</dd>
<dd>See <i>probe::ioscheduler.elv_next_request</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioscheduler.elv_next_request.return</b></dt> 
<dd>Fires when a request retrieval issues a return signal</dd>
<dd>See <i>probe::ioscheduler.elv_next_request.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioscheduler.elv_completed_request</b></dt> 
<dd>Fires when a request is completed</dd>
<dd>See <i>probe::ioscheduler.elv_completed_request</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioscheduler.elv_add_request.kp</b></dt> 
<dd>kprobe based probe to indicate that a request was added to the request queue</dd>
<dd>See <i>probe::ioscheduler.elv_add_request.kp</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioscheduler.elv_add_request.tp</b></dt> 
<dd>tracepoint based probe to indicate a request is added to the request queue.</dd>
<dd>See <i>probe::ioscheduler.elv_add_request.tp</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioscheduler.elv_add_request</b></dt> 
<dd>probe to indicate request is added to the request queue.</dd>
<dd>See <i>probe::ioscheduler.elv_add_request</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioscheduler_trace.elv_completed_request</b></dt> 
<dd>Fires when a request is</dd>
<dd>See <i>probe::ioscheduler_trace.elv_completed_request</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioscheduler_trace.elv_issue_request</b></dt> 
<dd>Fires when a request is</dd>
<dd>See <i>probe::ioscheduler_trace.elv_issue_request</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioscheduler_trace.elv_requeue_request</b></dt> 
<dd>Fires when a request is</dd>
<dd>See <i>probe::ioscheduler_trace.elv_requeue_request</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioscheduler_trace.elv_abort_request</b></dt> 
<dd>Fires when a request is aborted.</dd>
<dd>See <i>probe::ioscheduler_trace.elv_abort_request</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioscheduler_trace.plug</b></dt> 
<dd>Fires when a request queue is plugged;</dd>
<dd>See <i>probe::ioscheduler_trace.plug</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioscheduler_trace.unplug_io</b></dt> 
<dd>Fires when a request queue is unplugged;</dd>
<dd>See <i>probe::ioscheduler_trace.unplug_io</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioscheduler_trace.unplug_timer</b></dt> 
<dd>Fires when unplug timer associated</dd>
<dd>See <i>probe::ioscheduler_trace.unplug_timer</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::ioscheduler.elv_next_request</i>(3stap), <i>probe::ioscheduler.elv_next_request.return</i>(3stap), <i>probe::ioscheduler.elv_completed_request</i>(3stap), <i>probe::ioscheduler.elv_add_request.kp</i>(3stap), <i>probe::ioscheduler.elv_add_request.tp</i>(3stap), <i>probe::ioscheduler.elv_add_request</i>(3stap), <i>probe::ioscheduler_trace.elv_completed_request</i>(3stap), <i>probe::ioscheduler_trace.elv_issue_request</i>(3stap), <i>probe::ioscheduler_trace.elv_requeue_request</i>(3stap), <i>probe::ioscheduler_trace.elv_abort_request</i>(3stap), <i>probe::ioscheduler_trace.plug</i>(3stap), <i>probe::ioscheduler_trace.unplug_io</i>(3stap), <i>probe::ioscheduler_trace.unplug_timer</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
