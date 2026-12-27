---
title: "frr(1)"
name: "frr"
section: "1"
letter: "f"
url: "/docs/linux/man/1-frr/"
description: "frr – a systemd interaction script"
---

<p>frr – a systemd interaction script</p> <h2>SYNOPSIS</h2>
<p>frr [ start ]</p><p>frr [ stop ]</p><p>frr [ reload ]</p><p>frr [ restart ]</p><p>frr [ status ]</p><h2>DESCRIPTION</h2>
<p>frr is a systemd interaction script for the FRRouting routing engine.</p> <h2>OPTIONS</h2>
<p>Options available for the frr command:</p> <dl> 
<dt><b>start</b></dt> 
<dd>Start enabled FRR daemons</dd> 
<dt><b>stop</b></dt> 
<dd>Stop enabled FRR daemons</dd> 
<dt><b>reload</b></dt> 
<dd>Reload modified configuration files</dd> 
<dt><b>restart</b></dt> 
<dd>Stop all running daemons and then restart them</dd> 
<dt><b>status</b></dt> 
<dd>Status of all the daemon</dd>
</dl><h2>WARNING</h2>
<p>This man page is intended to be a quick reference for command line options. The definitive document is the info file frr latest or the documentation available on the project website at &lt;https://frrouting.org/&gt;.</p> <h2>DIAGNOSTICS</h2>
<p>The daemon may log to standard output, to a VTY, to a log file, or through syslog to the system logs. FRR supports many debugging options, see the Info file, web docs or source for details.</p> <h2>SEE ALSO</h2>
<p>frr-zebra(8), <a href="/docs/linux/man/1-vtysh/">vtysh</a>(1), frr-ripd(8), frr-ripngd(8), frr-ospfd(8), frr-ospf6d(8), frr-bgpd(8), frr-isisd(8), frr-babeld(8), frr-nhrpd(8), frr-pimd(8), frr-pbrd(8), frr-ldpd(8), frr-eigrpd(8), frr-staticd(8), frr-fabricd(8), frr-vrrpd(8), mtracebis(8) &lt;https://frrouting.org/&gt;</p> <h2>BUGS</h2>
<p>FRR eats bugs for breakfast. If you have food for the maintainers, please email &lt;&lt;dev@lists.frrouting.org&gt;&gt;.</p> <h2>Copyright</h2>
<p>2017, FRR</p>
