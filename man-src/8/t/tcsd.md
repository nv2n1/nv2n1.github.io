---
title: "tcsd(8)"
name: "tcsd"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcsd/"
description: "tcsd – daemon that manages Trusted Computing resources"
---

<p><br/>
TCG Software Stack
</p><h2>NAME</h2>
<p>tcsd - daemon that manages Trusted Computing resources</p> <h2>SYNOPSIS</h2>
<pre><code>tcsd [-f] [-e] [-c &lt;configfile&gt; ] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>Trousers is an open-source TCG Software Stack (TSS), released under the BSD License. Trousers aims to be compliant with the current (1.1b) and upcoming (1.2) TSS specifications available from the Trusted Computing Group website: http://www.trustedcomputinggroup.org.</p>
<p><b>tcsd</b> is a user space daemon that should be (according to the TSS spec) the only portal to the TPM device driver. At boot time, <b>tcsd</b> should be started, it should open the TPM device driver and from that point on, all requests to the TPM should go through the TSS stack. The <b>tcsd</b> manages TPM resources and handles requests from TSP's both local and remote.</p>

<dl> 
<dt><b>-f, --foreground</b></dt> 
<dd>run the daemon in the foreground  </dd> 
<dt><b>-e</b></dt> 
<dd>attempt to connect to software TPMs over TCP  </dd> 
<dt><b>-c, --config &lt;configfile&gt;</b></dt> 
<dd>use the provided configuration file rather than the default configuration file  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>display help message  </dd>
</dl> <h2>ACCESS CONTROL</h2>
<p>There are two types of access control for the <b>tcsd</b>, access to the daemon's socket itself and access to specific commands internal to the <b>tcsd</b>. Access to the <b>tcsd</b>'s port should be controlled by the system administrator using firewall rules. If using iptables, the following rule will allow a specific host access to the tcsd:</p>
<p># iptables -A INPUT -s $IP_ADDRESS -p tcp --destination-port 30003 -j ACCEPT</p>
<p>Access to individual commands internal to the tcsd is configured by the <b>tcsd</b> configuration file's &quot;remote_ops&quot; directive. Each function call in the TCS API is reachable by a unique ordinal. Each labeled &quot;remote op&quot; actually defines a set of ordinals (usually more than one) necessary to accomplish the operation. So, for example, the &quot;random&quot; operation enables the ordinals for opening and closing a context, calling TCS_StirRandom and TCS_GetRandom, as well as TCS_FreeMemory. By default, connections from localhost will allow any ordinals.</p>
 <h2>DATA FILES</h2>
<p>TSS applications have access to 2 different kinds of 'persistent' storage. 'User' persistent storage has the lifetime of that of the application using it and therefore is destroyed when an application exits. User PS is controlled by the TSP of the application. 'System' persistent storage is controlled by the TCS and stays valid across application lifetimes, <b>tcsd</b> restarts and system resets. Data registered in system PS stays valid until an application requests that it be removed. User PS files are by default stored as /var/tpm/user.{pid} and the system PS file by default is /var/tpm/system.data. The system PS file is initially created when ownership of the TPM is first taken.</p>
 <h2>CONFIGURATION</h2>
<p><b>tcsd</b> configuration is stored by default in /etc/tcsd.conf</p>
 <h2>DEBUG OUTPUT</h2>
<p>If TrouSerS has been compiled with debugging enabled, the debugging output can be supressed by setting the TSS_DEBUG_OFF environment variable.</p>
 <h2>DEVICE DRIVERS</h2>
<p><b>tcsd</b> is compatible with the IBM Research TPM device driver available from http://ibmswtpm.sourceforge.net/ and the TPM device driver available from http://sf.net/projects/tpmdd, which is also available in the upstream Linux kernel and many Linux distros.</p>
 <h2>CONFORMING TO</h2>
<p><b>tcsd</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-tcsd-conf/">tcsd.conf</a></b>(5)</p>
 <h2>AUTHOR</h2>
<p>Kent Yoder</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-tech@lists.sf.net&gt;</p>
