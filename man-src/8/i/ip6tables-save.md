---
title: "ip6tables-save(8)"
name: "ip6tables-save"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip6tables-save/"
description: "iptables-save – dump iptables rules"
---

<p>iptables-save – dump iptables rules</p>
<p>ip6tables-save — dump iptables rules</p> <h2>SYNOPSIS</h2>
<p>iptables-save [-M modprobe] [-c] [-t table] [-f filename]</p><p>ip6tables-save [-M modprobe] [-c] [-t table] [-f filename]</p><h2>DESCRIPTION</h2>
<p><b>iptables-save</b> and <b>ip6tables-save</b> are used to dump the contents of IP or IPv6 Table in easily parseable format either to STDOUT or to a specified file.</p>
<dl> 
<dt><b>-M</b>, <b>--modprobe</b> <i>modprobe</i></dt> 
<dd>Specify the path to the <a href="/docs/linux/man/8-modprobe/">modprobe</a>(8) program. By default, iptables-save will inspect <i>/proc/sys/kernel/modprobe</i> to determine the executable's path.</dd> 
<dt><b>-f</b>, <b>--file</b> <i>filename</i></dt> 
<dd>Specify a filename to log the output to. If not specified, iptables-save will log to STDOUT.</dd> 
<dt><b>-c</b>, <b>--counters</b></dt> 
<dd>Include the current values of all packet and byte counters in the output.</dd> 
<dt><b>-t</b>, <b>--table</b> <i>tablename</i></dt> 
<dd>Restrict output to only one table. If the kernel is configured with automatic module loading, an attempt will be made to load the appropriate module for that table if it is not already there. <br/> If not specified, output includes all available tables. No module loading takes place, so in order to include a specific table in the output, the respective module (something like <b>iptable_mangle</b> or <b>ip6table_raw</b>) must be loaded first.</dd>
</dl> <h2>BUGS</h2>
<p>None known as of iptables-1.2.1 release</p> <h2>AUTHORS</h2>
<p>Harald Welte &lt;laforge@gnumonks.org&gt; <br/> Rusty Russell &lt;rusty@rustcorp.com.au&gt; <br/> Andras Kis-Szabo &lt;kisza@sch.bme.hu&gt; contributed ip6tables-save.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iptables-apply/">iptables-apply</a></b>(8), <b><a href="/docs/linux/man/8-iptables-restore/">iptables-restore</a></b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)</p>
<p>The iptables-HOWTO, which details more iptables usage, the NAT-HOWTO, which details NAT, and the netfilter-hacking-HOWTO which details the internals.</p>
