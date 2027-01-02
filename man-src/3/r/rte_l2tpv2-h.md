---
title: "rte_l2tpv2.h(3)"
name: "rte_l2tpv2-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_l2tpv2-h/"
description: "rte_l2tpv2.h"
---

<p>rte_l2tpv2.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_byteorder.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_l2tpv2_common_hdr struct rte_l2tpv2_msg_with_all_options struct rte_l2tpv2_msg_without_length struct rte_l2tpv2_msg_without_ns_nr struct rte_l2tpv2_msg_without_offset struct rte_l2tpv2_msg_with_offset struct rte_l2tpv2_msg_with_ns_nr struct rte_l2tpv2_msg_with_length struct rte_l2tpv2_msg_without_all_options struct rte_l2tpv2_combined_msg_hdr</p><h2>Detailed Description</h2>
<p>L2TP header:</p>

<p>-0--------------------1----------------2-------------------3</p>

<p>-0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1</p>

<p>+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+</p>

<p>|T|L|x|x|S|x|O|P|x|x|x|x|--Ver--|-----------Length (opt)--------|</p>

<p>+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+</p>

<p>|-----------Tunnel ID-----------|-----------Session ID----------|</p>

<p>+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+</p>

<p>|-----------Ns (opt)------------|-----------Nr (opt)------------|</p>

<p>+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+</p>

<p>|---------Offset Size (opt)-----|---------Offset pad... (opt)</p>

<p>+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+</p>

<p>The Type (T) bit indicates the type of message. It is set to 0 for a data message and 1 for a control message.</p>

<p>If the Length (L) bit is 1, the Length field is present. This bit MUST be set to 1 for control messages.</p>

<p>The x bits are reserved for future extensions. All reserved bits MUST be set to 0 on outgoing messages and ignored on incoming messages.</p>

<p>If the Sequence (S) bit is set to 1 the Ns and Nr fields are present. The S bit MUST be set to 1 for control messages.</p>

<p>If the Offset (O) bit is 1, the Offset Size field is present. The O bit MUST be set to 0 for control messages.</p>

<p>If the Priority (P) bit is 1, this data message should receive preferential treatment in its local queuing and transmission. The P bit MUST be set to 0 for control messages.</p>

<p>Ver MUST be 2, indicating the version of the L2TP data message header.</p>

<p>The Length field indicates the total length of the message in octets.</p>

<p>Tunnel ID indicates the identifier for the control connection.</p>

<p>Session ID indicates the identifier for a session within a tunnel.</p>

<p>Ns indicates the sequence number for this data or control message.</p>

<p>Nr indicates the sequence number expected in the next control message to be received.</p>

<p>The Offset Size field, if present, specifies the number of octets past the L2TP header at which the payload data is expected to start. Actual data within the offset padding is undefined. If the offset field is present, the L2TP header ends after the last octet of the offset padding.</p>
<p>Definition in file <b>rte_l2tpv2.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
