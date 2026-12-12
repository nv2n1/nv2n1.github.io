---

title: "sfcbtrace(1)"
name: "sfcbtrace"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfcbtrace/"
description: "sfcbtrace – toggle the tracemask for SFCB trace output"
---

<p> sfcbtrace &#8211; toggle the tracemask for SFCB trace output</p>
<h2>SYNOPSIS</h2>
<p> <code>sfcbtrace</code> &lt;trace_mask&gt; &lt;shm_key&gt;</p>
<h2>OPTIONS</h2>
<dl>
<dt>trace_mask &#8211; an unsigned long or hex value for component(s) to trace (default=0)</dt>
<dt>shm_key &#8211; the shared memory ID being used by SFCB (default=deb001)</dt>
</dl>
<p> Traceable Components: Int Hex<br/>
&nbsp;&nbsp;&nbsp;providerMgr:&nbsp;&nbsp;&nbsp;1&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0x00001<br/>
&nbsp;&nbsp;&nbsp;providerDrv:&nbsp;&nbsp;&nbsp;2&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0x00002<br/>
&nbsp;&nbsp;&nbsp;&nbsp;cimxmlProc:&nbsp;&nbsp;&nbsp;4&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0x00004<br/>
&nbsp;&nbsp;&nbsp;&nbsp;httpDaemon:&nbsp;&nbsp;&nbsp;8&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0x00008<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;upCalls:&nbsp;&nbsp;&nbsp;16&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0x00010<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;encCalls:&nbsp;&nbsp;&nbsp;32&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0x00020<br/>
&nbsp;&nbsp;ProviderInstMgr:&nbsp;&nbsp;&nbsp;64&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0x00040<br/>
&nbsp;providerAssocMgr:&nbsp;&nbsp;&nbsp;128&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0x00080<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;providers:&nbsp;&nbsp;&nbsp;256&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0x00100<br/>
&nbsp;&nbsp;&nbsp;indProvider:&nbsp;&nbsp;&nbsp;512&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0x00200<br/>
&nbsp;internalProvider:&nbsp;&nbsp;&nbsp;1024&nbsp;&nbsp;&nbsp;&nbsp;0x00400<br/>
&nbsp;&nbsp;&nbsp;&nbsp;objectImpl:&nbsp;&nbsp;&nbsp;2048&nbsp;&nbsp;&nbsp;&nbsp;0x00800<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;xmlIn:&nbsp;&nbsp;&nbsp;4096&nbsp;&nbsp;&nbsp;&nbsp;0x01000<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;xmlOut:&nbsp;&nbsp;&nbsp;8192&nbsp;&nbsp;&nbsp;&nbsp;0x02000<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;sockets:&nbsp;&nbsp;&nbsp;16384&nbsp;&nbsp;&nbsp;0x04000<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;memoryMgr:&nbsp;&nbsp;&nbsp;32768&nbsp;&nbsp;&nbsp;0x08000<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;msgQueue:&nbsp;&nbsp;&nbsp;65536&nbsp;&nbsp;&nbsp;0x10000<br/>
&nbsp;&nbsp;&nbsp;&nbsp;xmlParsing:&nbsp;&nbsp;&nbsp;131072&nbsp;&nbsp;0x20000<br/>
responseTiming:&nbsp;&nbsp;&nbsp;262144&nbsp;&nbsp;0x40000<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;dbpdaemon:&nbsp;&nbsp;&nbsp;524288&nbsp;&nbsp;0x80000<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;slp:&nbsp;&nbsp;&nbsp;1048576 0x100000 </p>
