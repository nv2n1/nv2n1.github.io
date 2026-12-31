---
title: "pppoe-discovery(8)"
name: "pppoe-discovery"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pppoe-discovery/"
description: "pppoe-discovery – perform PPPoE discovery"
---

<p>pppoe-discovery – perform PPPoE discovery</p> <h2>SYNOPSIS</h2>
<pre><code>pppoe-discovery [ options ]
pppoe-discovery { -V | -h }</code></pre><h2>DESCRIPTION</h2>
<p><b>pppoe-discovery</b> performs the same discovery process as <b>pppoe</b>, but does not initiate a session. It sends a PADI packet and then prints the names of access concentrators in each PADO packet it receives.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-I</b><i> interface</i></dt> 

</dl>
<p>The <b>-I</b> option specifies the Ethernet interface to use. Under Linux, it is typically eth0 or eth1. The interface should be “up” before you start <b>pppoe-discovery</b>, but should <i>not</i> be configured to have an IP address. The default interface is eth0.</p>
<dl> 
<dt><b>-D</b><i> file_name</i></dt> 

</dl>
<p>The <b>-D</b> option causes every packet to be dumped to the specified <i>file_name</i>. This is intended for debugging only.</p>
<dl> 
<dt><b>-U</b></dt> 

</dl>
<p>Causes <b>pppoe-discovery</b> to use the Host-Uniq tag in its discovery packets. The value of the tag is derived from the process's PID number. This lets you run multiple instances of <b>pppoe-discovery</b> and/or <b>pppd</b> without having their discovery packets interfere with one another. You must supply this option to <i>all</i> instances that you intend to run simultaneously. This option is mutually exclusive with <b>-W</b>.</p>
<dl> 
<dt><b>-W</b><i> value</i></dt> 

</dl>
<p>Causes <b>pppoe-discovery</b> to use the Host-Uniq tag in its discovery packets. The value of the tag is taken from the option argument, encoded as a string of hexadecimal digits. This lets you run multiple instances of <b>pppoe-discovery</b> and/or <b>pppd</b> without having their discovery packets interfere with one another. You must supply this option to <i>all</i> instances that you intend to run simultaneously. This option is mutually exclusive with <b>-U</b>.</p>
<dl> 
<dt><b>-S</b><i> service_name</i></dt> 

</dl>
<p>Specifies the desired service name. <b>pppoe-discovery</b> will only accept access concentrators which can provide the specified service. In most cases, you should <i>not</i> specify this option. Use it only if you know that there are multiple access concentrators or know that you need a specific service name.</p>
<dl> 
<dt><b>-C</b><i> ac_name</i></dt> 

</dl>
<p>Specifies the desired access concentrator name. <b>pppoe-discovery</b> will only accept the specified access concentrator. In most cases, you should <i>not</i> specify this option. Use it only if you know that there are multiple access concentrators. If both the <b>-S</b> and <b>-C</b> options are specified, they must <i>both</i> match.</p>
<dl> 
<dt><b>-Q</b></dt> 

</dl>
<p>Causes <b>pppoe-discovery</b> to avoid printing discovered access concentrator names. This can be useful in scripts, which can use the exit code of the program to determine whether any matching access concentrators were discovered.</p>
<dl> 
<dt><b>-t</b><i> timeout</i></dt> 

</dl>
<p>Changes the discovery timeout for PADI requests, in seconds. The default value is 5 seconds.</p>
<dl> 
<dt><b>-a</b><i> attempts</i></dt> 

</dl>
<p>Changes the number of PADI discovery attempts made. By default, 3 attempts are made to discover access concentrators before giving up.</p>
<dl> 
<dt><b>-V</b> | <b>-h</b></dt> 

</dl>
<p>Either of these options causes <b>pppoe-discovery</b> to print its version number and usage information, then exit.</p> <h2>AUTHORS</h2>
<p><b>pppoe-discovery</b> was written by Marco d'Itri &lt;md@linux.it&gt;, based on <b>pppoe</b> by David F. Skoll &lt;dfs@roaringpenguin.com&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-pppoe/">pppoe</a>(8), <a href="/docs/linux/man/8-pppoe-sniff/">pppoe-sniff</a>(8)</p>
