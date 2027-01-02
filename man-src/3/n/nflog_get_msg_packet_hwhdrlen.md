---
title: "nflog_get_msg_packet_hwhdrlen(3)"
name: "nflog_get_msg_packet_hwhdrlen"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nflog_get_msg_packet_hwhdrlen/"
description: "nflog_get_msg_packet_hwhdrlen – Message parsing functions"
---

<p>nflog_get_msg_packet_hdr, nflog_get_hwtype, nflog_get_msg_packet_hwhdrlen, nflog_get_msg_packet_hwhdr, nflog_get_nfmark, nflog_get_timestamp, nflog_get_indev, nflog_get_physindev, nflog_get_outdev, nflog_get_physoutdev, nflog_get_packet_hw, nflog_get_payload, nflog_get_prefix, nflog_get_uid, nflog_get_gid, nflog_get_seq, nflog_get_seq_global, nflog_get_ctid - Message parsing functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
#include &lt;libnetfilter_log/libnetfilter_log.h&gt;
struct nfulnl_msg_packet_hdr * nflog_get_msg_packet_hdr (struct nflog_data *nfad)
uint16_t nflog_get_hwtype (struct nflog_data *nfad)
uint16_t nflog_get_msg_packet_hwhdrlen (struct nflog_data *nfad)
char * nflog_get_msg_packet_hwhdr (struct nflog_data *nfad)
uint32_t nflog_get_nfmark (struct nflog_data *nfad)
int nflog_get_timestamp (struct nflog_data *nfad, struct timeval *tv)
uint32_t nflog_get_indev (struct nflog_data *nfad)
uint32_t nflog_get_physindev (struct nflog_data *nfad)
uint32_t nflog_get_outdev (struct nflog_data *nfad)
uint32_t nflog_get_physoutdev (struct nflog_data *nfad)
struct nfulnl_msg_packet_hw * nflog_get_packet_hw (struct nflog_data *nfad)
int nflog_get_payload (struct nflog_data *nfad, char **data)
char * nflog_get_prefix (struct nflog_data *nfad)
int nflog_get_uid (struct nflog_data *nfad, uint32_t *uid)
int nflog_get_gid (struct nflog_data *nfad, uint32_t *gid)
int nflog_get_seq (struct nflog_data *nfad, uint32_t *seq)
int nflog_get_seq_global (struct nflog_data *nfad, uint32_t *seq)
int nflog_get_ctid (struct nflog_data *nfad, uint32_t *id)</code></pre><h2>Function Documentation</h2> <h3>int nflog_get_ctid (struct nflog_data * nfad, uint32_t * id)</h3>
<p>nflog_get_ct_id - get the conntrack id</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>id</i> conntrack id, if the function returns zero</p>
<p>You must enable this via <b>nflog_set_flags()</b>.</p>

<p><b>Returns</b></p>
<p>0 on success or -1 if conntrack itself or its id was unavailable</p>
<p>Definition at line <b>990</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_get_gid (struct nflog_data * nfad, uint32_t * gid)</h3>
<p>nflog_get_gid - get the GID of the user that has generated the packet</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>gid</i> GID of the user that generated the packet, if the function returns zero</p>
<p><b>Returns</b></p>
<p>0 on success or -1 if GID was unavailable (<b>gid</b> is then invalid)</p>
<p>Definition at line <b>932</b> of file <b>libnetfilter_log.c</b>.</p> <h3>uint16_t nflog_get_hwtype (struct nflog_data * nfad)</h3>
<p>nflog_get_hwtype - get the hardware link layer type from logging data</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> pointer to logging data</p>
<p><b>Returns</b></p>
<p>the hardware link layer type.</p>
<p>Definition at line <b>724</b> of file <b>libnetfilter_log.c</b>.</p> <h3>uint32_t nflog_get_indev (struct nflog_data * nfad)</h3>
<p>nflog_get_indev - get the interface that the packet was received through</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p><b>Returns</b></p>
<p>The index of the device the packet was received via. If the returned index is 0, the packet was locally generated or the input interface is not known (ie. POSTROUTING?).</p>
<p><b>Warning</b></p>
<p>all nflog_get_dev() functions return 0 if not set, since Linux only allows ifindex &gt;= 1, see net/core/dev.c:9819 (in 5.14.3)</p>
<p>Definition at line <b>799</b> of file <b>libnetfilter_log.c</b>.</p> <h3>struct nfulnl_msg_packet_hdr * nflog_get_msg_packet_hdr (struct nflog_data * nfad)</h3>
<p>nflog_get_msg_packet_hdr - return the metaheader that wraps the packet</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p><b>Returns</b></p>
<p>the netfilter log netlink packet header for the given nflog_data argument. Typically, the nflog_data value is passed as the 3rd parameter to the callback function set by a call to <b>nflog_callback_register()</b>.</p>
<p>The nfulnl_msg_packet_hdr structure is defined in libnetfilter_log.h as:</p>

<pre>        struct nfulnl_msg_packet_hdr {
                uint16_t       hw_protocol;    // hw protocol (network order)
                uint8_t        hook;           // netfilter hook
                uint8_t        _pad;
        } __attribute__ ((packed));
</pre>
<p>Definition at line <b>712</b> of file <b>libnetfilter_log.c</b>.</p> <h3>char * nflog_get_msg_packet_hwhdr (struct nflog_data * nfad)</h3>
<p>nflog_get_msg_packet_hwhdr - get the hardware link layer header</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> pointer to logging data</p>
<p><b>Returns</b></p>
<p>the hardware link layer header</p>
<p>Definition at line <b>746</b> of file <b>libnetfilter_log.c</b>.</p> <h3>uint16_t nflog_get_msg_packet_hwhdrlen (struct nflog_data * nfad)</h3>
<p>nflog_get_hwhdrlen - get the length of the hardware link layer header</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> pointer to logging data</p>
<p><b>Returns</b></p>
<p>the size of the hardware link layer header</p>
<p>Definition at line <b>735</b> of file <b>libnetfilter_log.c</b>.</p> <h3>uint32_t nflog_get_nfmark (struct nflog_data * nfad)</h3>
<p>nflog_get_nfmark - get the packet mark</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p><b>Returns</b></p>
<p>the netfilter mark currently assigned to the logged packet.</p>
<p>Definition at line <b>757</b> of file <b>libnetfilter_log.c</b>.</p> <h3>uint32_t nflog_get_outdev (struct nflog_data * nfad)</h3>
<p>nflog_get_outdev - gets the interface that the packet will be routed to</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p><b>Returns</b></p>
<p>The index of the device the packet will be sent to. If the returned index is 0, the packet is destined for localhost or the output interface is not yet known (ie. PREROUTING?).</p>
<p>Definition at line <b>826</b> of file <b>libnetfilter_log.c</b>.</p> <h3>struct nfulnl_msg_packet_hw * nflog_get_packet_hw (struct nflog_data * nfad)</h3>
<p>nflog_get_packet_hw - get hardware address</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p>Retrieves the hardware address associated with the given packet. For ethernet packets, the hardware address returned (if any) will be the MAC address of the packet source host. The destination MAC address is not known until after POSTROUTING and a successful ARP request, so cannot currently be retrieved.</p>

<p>The nfulnl_msg_packet_hw structure is defined in libnetfilter_log.h as:</p>

<pre>        struct nfulnl_msg_packet_hw {
                uint16_t       hw_addrlen; // Network Byte Order
                uint16_t       _pad;
                uint8_t        hw_addr[8];
        } __attribute__ ((packed));
</pre>
<p><b>Returns</b></p>
<p>Pointer to struct nfulnl_msg_packet_hw from originating host or NULL if none available (e.g. locally-originated packet not for <b>lo</b> interface).</p>
<p>Definition at line <b>867</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_get_payload (struct nflog_data * nfad, char ** data)</h3>
<p>nflog_get_payload - get payload of the logged packet</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>data</i> Pointer of pointer that will be pointed to the payload</p>
<p>Retrieve the payload for a logged packet. The actual amount and type of data retrieved by this function will depend on the mode set with the <b>nflog_set_mode()</b> function.</p>

<p><b>Returns</b></p>
<p>payload length, or -1 if this is not available</p>
<p>Definition at line <b>884</b> of file <b>libnetfilter_log.c</b>.</p> <h3>uint32_t nflog_get_physindev (struct nflog_data * nfad)</h3>
<p>nflog_get_physindev - get the physical interface that the packet was received through</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p><b>Returns</b></p>
<p>The index of the physical device the packet was received via. If the returned index is 0, the packet was locally generated or the physical input interface is no longer known (ie. POSTROUTING?).</p>
<p>Definition at line <b>813</b> of file <b>libnetfilter_log.c</b>.</p> <h3>uint32_t nflog_get_physoutdev (struct nflog_data * nfad)</h3>
<p>nflog_get_physoutdev - get the physical interface for packet output</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p><b>Returns</b></p>
<p>Index of physical device the packet will be routed to. If the returned index is 0, the packet is destined for localhost or the physical output interface is not yet known (ie. PREROUTING?).</p>
<p>Definition at line <b>839</b> of file <b>libnetfilter_log.c</b>.</p> <h3>char * nflog_get_prefix (struct nflog_data * nfad)</h3>
<p>nflog_get_prefix - get the logging string prefix</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p><b>Returns</b></p>
<p>the string prefix that is specified as argument to the iptables' NFLOG target or NULL if this is not available.</p>
<p>Definition at line <b>900</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_get_seq (struct nflog_data * nfad, uint32_t * seq)</h3>
<p>nflog_get_seq - get the local nflog sequence number</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>seq</i> local nflog sequence number, if the function returns zero</p>
<p>You must enable this via <b>nflog_set_flags()</b>.</p>

<p><b>Returns</b></p>
<p>0 on success or -1 if sequence number was unavailable (<b>seq</b> is then invalid)</p>
<p>Definition at line <b>952</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_get_seq_global (struct nflog_data * nfad, uint32_t * seq)</h3>
<p>nflog_get_seq_global - get the global nflog sequence number</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>seq</i> global nflog sequence number, if the function returns zero</p>
<p>You must enable this via <b>nflog_set_flags()</b>.</p>

<p><b>Returns</b></p>
<p>0 on success or -1 if sequence number was unavailable (<b>seq</b> is then invalid)</p>
<p>Definition at line <b>972</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_get_timestamp (struct nflog_data * nfad, struct timeval * tv)</h3>
<p>nflog_get_timestamp - get the packet timestamp</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>tv</i> structure to fill with timestamp info</p>
<p>Retrieves the received timestamp from the given logged packet.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on failure with <b>errno</b> set.</p>
<p><b>Errors</b></p>
<p>from underlying calls, in exceptional circumstances</p>
<p>Definition at line <b>773</b> of file <b>libnetfilter_log.c</b>.</p> <h3>int nflog_get_uid (struct nflog_data * nfad, uint32_t * uid)</h3>
<p>nflog_get_uid - get the UID of the user that generated the packet</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>uid</i> UID of the user that generated the packet, if the function returns zero</p>
<p><b>Returns</b></p>
<p>0 on success or -1 if UID was unavailable (<b>uid</b> is then invalid)</p>
<p>Definition at line <b>914</b> of file <b>libnetfilter_log.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_log from the source code.</p>
