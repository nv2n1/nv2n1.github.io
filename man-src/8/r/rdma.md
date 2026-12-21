---
title: "rdma(8)"
name: "rdma"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rdma/"
description: "rdma – RDMA tool"
---

<p>rdma – RDMA tool</p> <h2>SYNOPSIS</h2>
<p>rdma [ OPTIONS ] OBJECT { COMMAND | help }</p><p>rdma [ -force ] -batch filename</p><p>OBJECT := { dev | link | resource | system | statistic | monitor }</p><p>OPTIONS := { -V[ersion] | -d[etails] | -j[son] | -o[neline] | -p[retty] }</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>,<b> -Version</b></dt> 
<dd>Print the version of the <b>rdma</b> tool and exit.  </dd> 
<dt><b>-b</b>,<b> -batch </b>&lt;FILENAME&gt;</dt> 
<dd>Read commands from provided file or standard input and invoke them. First failure will cause termination of rdma.  </dd> 
<dt><b>-force</b></dt> 
<dd>Don't terminate rdma on errors in batch mode. If there were any errors during execution of the commands, the application return code will be non-zero.  </dd> 
<dt><b>-d</b>,<b> --details</b></dt> 
<dd>Output detailed information. Adding a second -d includes driver-specific details.  </dd> 
<dt><b>-r</b>,<b> --raw</b></dt> 
<dd>Output includes driver-specific details in raw format.  </dd> 
<dt><b>-p</b>,<b> --pretty</b></dt> 
<dd>When combined with -j generate pretty JSON output.  </dd> 
<dt><b>-j</b>,<b> --json</b></dt> 
<dd>Generate JSON output.  </dd> 
<dt><b>-o</b>,<b> -oneline</b></dt> 
<dd>Output each record on a single line, replacing line feeds with the <b>'\'</b> character.  </dd>
</dl> <h3><i>OBJECT</i></h3>
<dl> 
<dt><b>dev</b></dt> 
<dd>- RDMA device.  </dd> 
<dt><b>link</b></dt> 
<dd>- RDMA port related.  </dd> 
<dt><b>resource</b></dt> 
<dd>- RDMA resource configuration.  </dd> 
<dt><b>sys</b></dt> 
<dd>- RDMA subsystem related.  </dd> 
<dt><b>statistic</b></dt> 
<dd>- RDMA counter statistic related.  </dd> 
<dt><b>monitor</b></dt> 
<dd>- RDMA events monitor.  </dd>
</dl>
<p>The names of all objects may be written in full or abbreviated form, for example <b>stats</b> can be abbreviated as <b>stat</b> or just <b>s.</b></p>
 <h3><i>COMMAND</i></h3>
<p>Specifies the action to perform on the object. The set of possible actions depends on the object type. As a rule, it is possible to <b>show</b> (or <b>list</b> ) objects, but some objects do not allow all of these operations or have some additional commands. The <b>help</b> command is available for all objects. It prints out a list of available commands and argument syntax conventions.</p>
<p>If no command is given, some default command is assumed. Usually it is <b>list</b> or, if the objects of this class cannot be listed, <b>help</b>.</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rdma-dev/">rdma-dev</a></b>(8), <b><a href="/docs/linux/man/8-rdma-link/">rdma-link</a></b>(8), <b><a href="/docs/linux/man/8-rdma-resource/">rdma-resource</a></b>(8), <b><a href="/docs/linux/man/8-rdma-system/">rdma-system</a></b>(8), <b><a href="/docs/linux/man/8-rdma-statistic/">rdma-statistic</a></b>(8), <b>rdma-monitor</b>(8),</p>
 <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Linux RDMA mailing list <b>&lt;linux-rdma@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Leon Romanovsky &lt;leonro@mellanox.com&gt;</p>
