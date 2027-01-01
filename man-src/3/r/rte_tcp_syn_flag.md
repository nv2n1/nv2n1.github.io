---
title: "RTE_TCP_SYN_FLAG(3)"
name: "rte_tcp_syn_flag"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tcp_syn_flag/"
description: "rte_tcp.h"
---

<p>rte_tcp.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_byteorder.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_tcp_hdr</p><h3>Macros</h3><pre><code>#define RTE_TCP_CWR_FLAG 0x80
#define RTE_TCP_ECE_FLAG 0x40
#define RTE_TCP_URG_FLAG 0x20
#define RTE_TCP_ACK_FLAG 0x10
#define RTE_TCP_PSH_FLAG 0x08
#define RTE_TCP_RST_FLAG 0x04
#define RTE_TCP_SYN_FLAG 0x02
#define RTE_TCP_FIN_FLAG 0x01</code></pre><h2>Detailed Description</h2>
<p>TCP-related defines</p>
<p>Definition in file <b>rte_tcp.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_TCP_CWR_FLAG 0x80</h3>
<p>TCP Flags Congestion Window Reduced</p>
<p>Definition at line <b>39</b> of file <b>rte_tcp.h</b>.</p> <h3>#define RTE_TCP_ECE_FLAG 0x40</h3>
<p>ECN-Echo</p>
<p>Definition at line <b>40</b> of file <b>rte_tcp.h</b>.</p> <h3>#define RTE_TCP_URG_FLAG 0x20</h3>
<p>Urgent Pointer field significant</p>
<p>Definition at line <b>41</b> of file <b>rte_tcp.h</b>.</p> <h3>#define RTE_TCP_ACK_FLAG 0x10</h3>
<p>Acknowledgment field significant</p>
<p>Definition at line <b>42</b> of file <b>rte_tcp.h</b>.</p> <h3>#define RTE_TCP_PSH_FLAG 0x08</h3>
<p>Push Function</p>
<p>Definition at line <b>43</b> of file <b>rte_tcp.h</b>.</p> <h3>#define RTE_TCP_RST_FLAG 0x04</h3>
<p>Reset the connection</p>
<p>Definition at line <b>44</b> of file <b>rte_tcp.h</b>.</p> <h3>#define RTE_TCP_SYN_FLAG 0x02</h3>
<p>Synchronize sequence numbers</p>
<p>Definition at line <b>45</b> of file <b>rte_tcp.h</b>.</p> <h3>#define RTE_TCP_FIN_FLAG 0x01</h3>
<p>No more data from sender</p>
<p>Definition at line <b>46</b> of file <b>rte_tcp.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
