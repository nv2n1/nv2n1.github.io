---
title: "starpu_tcpipexec(1)"
name: "starpu_tcpipexec"
section: "1"
letter: "s"
url: "/docs/linux/man/1-starpu_tcpipexec/"
description: "starpu_tcpipexec – Execute TCPIP application"
---

<p>starpu_tcpipexec – Execute TCPIP application</p> <h2>DESCRIPTION</h2>
<p>Execute a StarPU TCP IP application</p>
<p>./starpu_tcpipexec [option ....] application</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-np</b></dt> 
<dd>To set the number of workers</dd>
</dl>
<p><b>-nobind</b></p>
<dl> 
<dt><b>-ncpus</b></dt> 
<dd>To set the number of threads to use on the TCP/IP Slave devices (environment variable STARPU_NTCPIPMSTHREADS)</dd>
</dl>
<p><b>-nolocal</b></p>
<dl> 
<dt><b>-ex</b></dt> 
<dd>To specify an external launcher for the application</dd> 
<dt><b>-v</b></dt> 
<dd>Output version information and exit</dd> 
<dt><b>-h</b></dt> 
<dd>Display the help and exit</dd>
</dl> <h2>EXAMPLES</h2>
<p>./starpu_tcpipexec -np 2 -nobind -ncpus 1 myapp ./starpu_tcpipexec -np 2 -nobind -ncpus 1 -ex 'xterm -e gdb' myapp</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;starpu-devel@inria.fr&gt;</p>
