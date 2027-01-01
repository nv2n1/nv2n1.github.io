---
title: "ifmib(4)"
name: "ifmib"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ifmib/"
description: "ifmib – Management Information Base for network interfaces"
---

<p><code>ifmib</code> – Management Information Base for network interfaces</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;sys/sysctl.h&gt;
#include &lt;sys/time.h&gt;
#include &lt;net/if.h&gt;
#include &lt;net/if_mib.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ifmib</code> facility is an application of the sysctl(3) interface to provide management information about network interfaces to client applications such as netstat(1), slstat(8), and SNMP management agents. This information is structured as a table, where each row in the table represents a logical network interface (either a hardware device or a software pseudo-device like lo(4)). There are two columns in the table, each containing a single structure: one column contains generic information relevant to all interfaces, and the other contains information specific to the particular class of interface. (Generally the latter will implement the SNMP MIB defined for that particular interface class, if one exists and can be implemented in the kernel.)</p>
<p>The <code>ifmib</code> facility is accessed via the “<code>net.link.generic</code>” branch of the sysctl(3) MIB. The manifest constants for each level in the sysctl(3) <var>name</var> are defined in <code>&lt;net/if_mib.h&gt;</code>. The index of the last row in the table is given by “<code>net.link.generic.system.ifcount</code>” (or, using the manifest constants, <code>CTL_NET</code>, <code>PF_LINK</code>, <code>NETLINK_GENERIC</code>, <code>IFMIB_SYSTEM</code>, <code>IFMIB_IFCOUNT</code>). A management application searching for a particular interface should start with row 1 and continue through the table row-by-row until the desired interface is found, or the interface count is reached. Note that the table may be sparse, i.e., a given row may not exist, indicated by an <var>errno</var> of <code>ENOENT</code>. Such an error should be ignored, and the next row should be checked.</p>
<p>The generic interface information, common to all interfaces, can be accessed via the following procedure:</p> <pre>int
get_ifmib_general(int row, struct ifmibdata *ifmd)
{
	int name[6];
	size_t len;

	name[0] = CTL_NET;
	name[1] = PF_LINK;
	name[2] = NETLINK_GENERIC;
	name[3] = IFMIB_IFDATA;
	name[4] = row;
	name[5] = IFDATA_GENERAL;

	len = sizeof(*ifmd);

	return sysctl(name, 6, ifmd, &amp;len, (void *)0, 0);
}</pre> <p>The fields in <code>struct ifmibdata</code> are as follows:</p>
<dl> 
<dt><code>ifmd_name</code></dt> 
<dd>(<code>char []</code>) the name of the interface, including the unit number</dd> 
<dt><code>ifmd_pcount</code></dt> 
<dd>(<code>int</code>) the number of promiscuous listeners</dd> 
<dt><code>ifmd_flags</code></dt> 
<dd>(<code>int</code>) the interface's flags (defined in <code>&lt;net/if.h&gt;</code>)</dd> 
<dt><code>ifmd_snd_len</code></dt> 
<dd>(<code>int</code>) the current instantaneous length of the send queue</dd> 
<dt><code>ifmd_snd_drops</code></dt> 
<dd>(<code>int</code>) the number of packets dropped at this interface because the send queue was full</dd> 
<dt><code>ifmd_data</code></dt> 
<dd>(<code>struct if_data</code>) more information from a structure defined in <code>&lt;net/if.h&gt;</code> (see if_data(9))</dd>
</dl>
<p>Class-specific information can be retrieved by examining the <code>IFDATA_LINKSPECIFIC</code> column instead. Note that the form and length of the structure will depend on the class of interface. For <code>IFT_ETHER</code>, <code>IFT_ISO88023</code>, and <code>IFT_STARLAN</code> interfaces, the structure is called “<code>struct ifmib_iso_8802_3</code>” (defined in <code>&lt;net/if_mib.h&gt;</code>), and implements a superset of the RFC 1650 MIB for Ethernet-like networks.</p> <h2>SEE ALSO</h2>
<p>sysctl(3), <a href="/docs/linux/man/4-intro/">intro</a>(4), ifnet(9)</p>
<p><cite>F. Kastenholz, Definitions of Managed Objects for the Ethernet-like Interface Types Using SMIv2, August 1994, RFC 1650.</cite></p> <h2>HISTORY</h2>
<p>The <code>ifmib</code> interface first appeared in FreeBSD 2.2.</p> <h2>BUGS</h2>
<p>Many Ethernet-like interfaces do not yet support the Ethernet MIB; the interfaces known to support it include ed(4) and de(4). Regardless, all interfaces automatically support the generic MIB.</p>
