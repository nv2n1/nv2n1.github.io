---
title: "rdma-system(8)"
name: "rdma-system"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rdma-system/"
description: "rdma-system – RDMA subsystem configuration"
---

<p>rdma-system – RDMA subsystem configuration</p> <h2>SYNOPSIS</h2>
<p>rdma [ OPTIONS ] sys { COMMAND | help }</p><p>OPTIONS := { -V[ersion] | -d[etails] }</p><p>rdma system show</p><p>rdma system set netns NEWMODE</p><p>rdma system set privileged-qkey NEWSTATE</p><p>rdma system help</p><h2>DESCRIPTION</h2> <h3>rdma system set - set RDMA subsystem network namespace mode or</h3>
<p>privileged qkey mode</p>
 <h3>rdma system show - display RDMA subsystem network namespace mode,</h3>
<p>privileged qkey state and whether RDMA monitoring is supported.</p>

<p><i>NEWMODE</i> - specifies the RDMA subsystem mode. Either exclusive or shared. When user wants to assign dedicated RDMA device to a particular network namespace, exclusive mode should be set before creating any network namespace. If there are active network namespaces and if one or more RDMA devices exist, changing mode from shared to exclusive returns error code EBUSY.</p>
<p>When RDMA subsystem is in shared mode, RDMA device is accessible in all network namespaces. When RDMA device isolation among multiple network namespaces is not needed, shared mode can be used.</p>
<p>It is preferred to not change the subsystem mode when there is active RDMA traffic running, even though it is supported.</p>
<p><i>NEWSTATE</i> - Specifies the new state of the privileged-qkey parameter, either on or off. This parameter determines whether a non-privileged user is allowed to specify a controlled QKEY or not.</p>
 <h2>EXAMPLES</h2>
<p>rdma system show</p>
<p>Shows the state of RDMA subsystem network namespace mode on the system, the state of privileged qkey parameter and whether RDMA monitor is supported.</p>
<p>rdma system set netns exclusive</p>
<p>Sets the RDMA subsystem in network namespace exclusive mode. In this mode RDMA devices are visible only in single network namespace.</p>
<p>rdma system set netns shared</p>
<p>Sets the RDMA subsystem in network namespace shared mode. In this mode RDMA devices are shared among network namespaces.</p>
<p>rdma system set privileged-qkey on</p>
<p>Sets the privileged-qkey parameter to on. In this state non-privileged user is allowed to specify a controlled QKEY.</p>
<p>rdma system set privileged-qkey off</p>
<p>Sets the privileged-qkey parameter to off. In this state non-privileged user is *not* allowed to specify a controlled QKEY.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rdma/">rdma</a></b>(8), <b><a href="/docs/linux/man/8-rdma-link/">rdma-link</a></b>(8), <b><a href="/docs/linux/man/8-rdma-resource/">rdma-resource</a></b>(8), <b>rdma-monitor</b>(8), <b><a href="/docs/linux/man/7-network_namespaces/">network_namespaces</a></b>(7), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7),</p>
 <h2>AUTHOR</h2>
<p>Parav Pandit &lt;parav@mellanox.com&gt;</p>
