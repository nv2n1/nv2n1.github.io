---
title: "pflog(4)"
name: "pflog"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pflog/"
description: "pflog – packet filter logging interface"
---

<p><code>pflog</code> – packet filter logging interface</p> <h2>SYNOPSIS</h2>
<pre><code>device pflog</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pflog</code> interface is a device which makes visible all packets logged by the packet filter, pf(4). Logged packets can easily be monitored in real time by invoking tcpdump(1) on the <code>pflog</code> interface, or stored to disk using pflogd(8).</p>
<p>The pflog0 interface is created automatically at boot if both pf(4) and pflogd(8) are enabled; further instances can be created using <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>Each packet retrieved on this interface has a header associated with it of length <code>PFLOG_HDRLEN</code>. This header documents the address family, interface name, rule number, reason, action, and direction of the packet that was logged. This structure, defined in ⟨net/if_pflog.h⟩ looks like</p> <pre>struct pfloghdr {
	u_int8_t	length;
	sa_family_t	af;
	u_int8_t	action;
	u_int8_t	reason;
	char		ifname[IFNAMSIZ];
	char		ruleset[PF_RULESET_NAME_SIZE];
	u_int32_t	rulenr;
	u_int32_t	subrulenr;
	uid_t		uid;
	pid_t		pid;
	uid_t		rule_uid;
	pid_t		rule_pid;
	u_int8_t	dir;
	u_int8_t	pad[3];
};</pre> <h2>EXAMPLES</h2>
<p>Create a <code>pflog</code> interface and monitor all packets logged on it:</p> <pre># ifconfig pflog1 up
# tcpdump -n -e -ttt -i pflog1</pre> <h2>SEE ALSO</h2>
<p>tcpdump(1), inet(4), inet6(4), netintro(4), pf(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), pflogd(8)</p> <h2>HISTORY</h2>
<p>The <code>pflog</code> device first appeared in OpenBSD 3.0.</p>
