---
title: "tapset::rpc(3)"
name: "tapset-rpc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-rpc/"
description: "tapset::rpc – systemtap rpc tapset"
---

<p>tapset::rpc – systemtap rpc tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>sunrpc.clnt.create_client</b></dt> 
<dd>Create an RPC client</dd>
<dd>See <i>probe::sunrpc.clnt.create_client</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.clnt.clone_client</b></dt> 
<dd>Clone an RPC client structure</dd>
<dd>See <i>probe::sunrpc.clnt.clone_client</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.clnt.shutdown_client</b></dt> 
<dd>Shutdown an RPC client</dd>
<dd>See <i>probe::sunrpc.clnt.shutdown_client</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.clnt.bind_new_program</b></dt> 
<dd>Bind a new RPC program to an existing client</dd>
<dd>See <i>probe::sunrpc.clnt.bind_new_program</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.clnt.call_sync</b></dt> 
<dd>Make a synchronous RPC call</dd>
<dd>See <i>probe::sunrpc.clnt.call_sync</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.clnt.call_async</b></dt> 
<dd>Make an asynchronous RPC call</dd>
<dd>See <i>probe::sunrpc.clnt.call_async</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.clnt.restart_call</b></dt> 
<dd>Restart an asynchronous RPC call</dd>
<dd>See <i>probe::sunrpc.clnt.restart_call</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.svc.register</b></dt> 
<dd>Register an RPC service with the local portmapper</dd>
<dd>See <i>probe::sunrpc.svc.register</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.svc.create</b></dt> 
<dd>Create an RPC service</dd>
<dd>See <i>probe::sunrpc.svc.create</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.svc.destroy</b></dt> 
<dd>Destroy an RPC service</dd>
<dd>See <i>probe::sunrpc.svc.destroy</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.svc.process</b></dt> 
<dd>Process an RPC request</dd>
<dd>See <i>probe::sunrpc.svc.process</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.svc.authorise</b></dt> 
<dd>An RPC request is to be authorised</dd>
<dd>See <i>probe::sunrpc.svc.authorise</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.svc.recv</b></dt> 
<dd>Listen for the next RPC request on any socket</dd>
<dd>See <i>probe::sunrpc.svc.recv</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.svc.send</b></dt> 
<dd>Return reply to RPC client</dd>
<dd>See <i>probe::sunrpc.svc.send</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.svc.drop</b></dt> 
<dd>Drop RPC request</dd>
<dd>See <i>probe::sunrpc.svc.drop</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.sched.new_task</b></dt> 
<dd>Create new task for the specified client</dd>
<dd>See <i>probe::sunrpc.sched.new_task</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.sched.release_task</b></dt> 
<dd>Release all resources associated with a task</dd>
<dd>See <i>probe::sunrpc.sched.release_task</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.sched.execute</b></dt> 
<dd>Execute the RPC `scheduler'</dd>
<dd>See <i>probe::sunrpc.sched.execute</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sunrpc.sched.delay</b></dt> 
<dd>Delay an RPC task</dd>
<dd>See <i>probe::sunrpc.sched.delay</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::sunrpc.clnt.create_client</i>(3stap), <i>probe::sunrpc.clnt.clone_client</i>(3stap), <i>probe::sunrpc.clnt.shutdown_client</i>(3stap), <i>probe::sunrpc.clnt.bind_new_program</i>(3stap), <i>probe::sunrpc.clnt.call_sync</i>(3stap), <i>probe::sunrpc.clnt.call_async</i>(3stap), <i>probe::sunrpc.clnt.restart_call</i>(3stap), <i>probe::sunrpc.svc.register</i>(3stap), <i>probe::sunrpc.svc.create</i>(3stap), <i>probe::sunrpc.svc.destroy</i>(3stap), <i>probe::sunrpc.svc.process</i>(3stap), <i>probe::sunrpc.svc.authorise</i>(3stap), <i>probe::sunrpc.svc.recv</i>(3stap), <i>probe::sunrpc.svc.send</i>(3stap), <i>probe::sunrpc.svc.drop</i>(3stap), <i>probe::sunrpc.sched.new_task</i>(3stap), <i>probe::sunrpc.sched.release_task</i>(3stap), <i>probe::sunrpc.sched.execute</i>(3stap), <i>probe::sunrpc.sched.delay</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
