---
title: "ip6tables-restore(8)"
name: "ip6tables-restore"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip6tables-restore/"
description: "iptables-restore – Restore IP Tables"
---

<p>iptables-restore – Restore IP Tables</p>
<p>ip6tables-restore — Restore IPv6 Tables</p> <h2>SYNOPSIS</h2>
<p>iptables-restore [-chntvV] [-w seconds] [-M modprobe] [-T name] [file]</p><p>ip6tables-restore [-chntvV] [-w seconds] [-M modprobe] [-T name] [file]</p><h2>DESCRIPTION</h2>
<p><b>iptables-restore</b> and <b>ip6tables-restore</b> are used to restore IP and IPv6 Tables from data specified on STDIN or in <i>file</i>. Use I/O redirection provided by your shell to read from a file or specify <i>file</i> as an argument.</p>
<dl> 
<dt><b>-c</b>, <b>--counters</b></dt> 
<dd>Restore the values of all packet and byte counters.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short option summary.</dd> 
<dt><b>-n</b>, <b>--noflush</b></dt> 
<dd>Don't flush the previous contents of the table. If not specified, both commands flush (delete) all previous contents of the respective table.</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>Only parse and construct the ruleset, but do not commit it.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print additional debug info during ruleset processing. Specify multiple times to increase debug level.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version number.</dd> 
<dt><b>-w</b>, <b>--wait</b> [<i>seconds</i>]</dt> 
<dd>Wait for the xtables lock. To prevent multiple instances of the program from running concurrently, an attempt will be made to obtain an exclusive lock at launch. By default, the program will exit if the lock cannot be obtained. This option will make the program wait (indefinitely or for optional <i>seconds</i>) until the exclusive lock can be obtained.</dd> 
<dt><b>-M</b>, <b>--modprobe</b> <i>modprobe</i></dt> 
<dd>Specify the path to the <a href="/docs/linux/man/8-modprobe/">modprobe</a>(8) program. By default, iptables-restore will inspect <i>/proc/sys/kernel/modprobe</i> to determine the executable's path.</dd> 
<dt><b>-T</b>, <b>--table</b> <i>name</i></dt> 
<dd>Restore only the named table even if the input stream contains other ones.</dd>
</dl> <h2>BUGS</h2>
<p>None known as of iptables-1.2.1 release</p> <h2>AUTHORS</h2>
<p>Harald Welte &lt;laforge@gnumonks.org&gt; wrote iptables-restore based on code from Rusty Russell. <br/> Andras Kis-Szabo &lt;kisza@sch.bme.hu&gt; contributed ip6tables-restore.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iptables-apply/">iptables-apply</a></b>(8), <b><a href="/docs/linux/man/8-iptables-save/">iptables-save</a></b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)</p>
<p>The iptables-HOWTO, which details more iptables usage, the NAT-HOWTO, which details NAT, and the netfilter-hacking-HOWTO which details the internals.</p>
