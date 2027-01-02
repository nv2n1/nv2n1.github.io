---
title: "nfq_get_physoutdev_name(3)"
name: "nfq_get_physoutdev_name"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_get_physoutdev_name/"
description: "Parsing – Message parsing functions [DEPRECATED]"
---

<p>Parsing – Message parsing functions [DEPRECATED]</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>struct nfqnl_msg_packet_hdr * nfq_get_msg_packet_hdr (struct nfq_data *nfad)
uint32_t nfq_get_nfmark (struct nfq_data *nfad)
int nfq_get_timestamp (struct nfq_data *nfad, struct timeval *tv)
uint32_t nfq_get_indev (struct nfq_data *nfad)
uint32_t nfq_get_physindev (struct nfq_data *nfad)
uint32_t nfq_get_outdev (struct nfq_data *nfad)
uint32_t nfq_get_physoutdev (struct nfq_data *nfad)
int nfq_get_indev_name (struct nlif_handle *nlif_handle, struct nfq_data *nfad, char *name)
int nfq_get_physindev_name (struct nlif_handle *nlif_handle, struct nfq_data *nfad, char *name)
int nfq_get_outdev_name (struct nlif_handle *nlif_handle, struct nfq_data *nfad, char *name)
int nfq_get_physoutdev_name (struct nlif_handle *nlif_handle, struct nfq_data *nfad, char *name)
struct nfqnl_msg_packet_hw * nfq_get_packet_hw (struct nfq_data *nfad)
uint32_t nfq_get_skbinfo (struct nfq_data *nfad)
int nfq_get_uid (struct nfq_data *nfad, uint32_t *uid)
int nfq_get_gid (struct nfq_data *nfad, uint32_t *gid)
int nfq_get_secctx (struct nfq_data *nfad, unsigned char **secdata)
int nfq_get_payload (struct nfq_data *nfad, unsigned char **data)</code></pre> <h2>Function Documentation</h2> <h3>int nfq_get_gid (struct nfq_data * nfad, uint32_t * gid)</h3>
<p>nfq_get_gid - get the GID of the user the packet belongs to</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>gid</i> Set to GID on return</p>
<p><b>Warning</b></p>
<p>If the NFQA_CFG_F_GSO flag is not set, then fragmented packets may be pushed into the queue. In this case, only one fragment will have the GID field set. To deal with this issue always set NFQA_CFG_F_GSO.</p>
<p><b>Returns</b></p>
<p>1 if there is a GID available, 0 otherwise.</p>
<p>Definition at line <b>1277</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>uint32_t nfq_get_indev (struct nfq_data * nfad)</h3>
<p>nfq_get_indev - get the interface that the packet was received through</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p><b>Returns</b></p>
<p>The index of the device the queued packet was received via. If the returned index is 0, the packet was locally generated or the input interface is not known (ie. POSTROUTING?).</p>
<p><b>Warning</b></p>
<p>all nfq_get_dev() functions return 0 if not set, since linux only allows ifindex &gt;= 1, see net/core/dev.c:2600 (in 2.6.13.1)</p>
<p>Definition at line <b>1028</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_get_indev_name (struct nlif_handle * nlif_handle, struct nfq_data * nfad, char * name)</h3>
<p>nfq_get_indev_name - get the name of the interface the packet was received through</p>
<p><b>Parameters</b></p>
<p><i>nlif_handle</i> pointer to a nlif interface resolving handle
<br/>
<i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>name</i> pointer to the buffer to receive the interface name; not more than IFNAMSIZ bytes will be copied to it.</p>
<p><b>Returns</b></p>
<p>-1 in case of error, &gt;0 if it succeed.</p>
<p>To use a nlif_handle, You need first to call nlif_open() and to open an handler. Don't forget to store the result as it will be used during all your program life:</p>

<pre>        h = nlif_open();
        if (h == NULL) {
                perror(&quot;nlif_open&quot;);
                exit(EXIT_FAILURE);
        }
</pre>
<p> <br/> Once the handler is open, you need to fetch the interface table at a whole via a call to nlif_query.</p>

<pre>        nlif_query(h);
</pre>
<p> <br/> libnfnetlink is able to update the interface mapping when a new interface appears. To do so, you need to call nlif_catch() on the handler after each interface related event. The simplest way to get and treat event is to run a select() or poll() against the nlif file descriptor. To get this file descriptor, you need to use nlif_fd:</p>

<pre>        if_fd = nlif_fd(h);
</pre>
<p> <br/> Don't forget to close the handler when you don't need the feature anymore:</p>

<pre>        nlif_close(h);
</pre>
<p>Definition at line <b>1116</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>struct nfqnl_msg_packet_hdr * nfq_get_msg_packet_hdr (struct nfq_data * nfad)</h3>
<p>nfqnl_msg_packet_hdr - return the metaheader that wraps the packet</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p><b>Returns</b></p>
<p>the netfilter queue netlink packet header for the given nfq_data argument. Typically, the nfq_data value is passed as the 3rd parameter to the callback function set by a call to <b>nfq_create_queue()</b>.</p>
<p>The nfqnl_msg_packet_hdr structure is defined in libnetfilter_queue.h as:</p>

<pre>        struct nfqnl_msg_packet_hdr {
                uint32_t        packet_id;      // unique ID of packet in queue
                uint16_t        hw_protocol;    // hw protocol (network order)
                uint8_t         hook;           // netfilter hook
        } __attribute__ ((packed));</pre>
<p>Definition at line <b>974</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>uint32_t nfq_get_nfmark (struct nfq_data * nfad)</h3>
<p>nfq_get_nfmark - get the packet mark</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p><b>Returns</b></p>
<p>the netfilter mark currently assigned to the given queued packet.</p>
<p>Definition at line <b>987</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>uint32_t nfq_get_outdev (struct nfq_data * nfad)</h3>
<p>nfq_get_outdev - gets the interface that the packet will be routed out</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p><b>Returns</b></p>
<p>The index of the device the queued packet will be sent out. If the returned index is 0, the packet is destined for localhost or the output interface is not yet known (ie. PREROUTING?).</p>
<p>Definition at line <b>1056</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_get_outdev_name (struct nlif_handle * nlif_handle, struct nfq_data * nfad, char * name)</h3>
<p>nfq_get_outdev_name - get the name of the physical interface the packet will be sent to</p>
<p><b>Parameters</b></p>
<p><i>nlif_handle</i> pointer to a nlif interface resolving handle
<br/>
<i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>name</i> pointer to the buffer to receive the interface name; not more than IFNAMSIZ bytes will be copied to it.</p>
<p>See <b>nfq_get_indev_name()</b> documentation for nlif_handle usage.</p>

<p><b>Returns</b></p>
<p>-1 in case of error, &gt; 0 if it succeed.</p>
<p>Definition at line <b>1156</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>struct nfqnl_msg_packet_hw * nfq_get_packet_hw (struct nfq_data * nfad)</h3>
<p>nfq_get_packet_hw</p>

<p>get hardware address</p>

<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p>Retrieves the hardware address associated with the given queued packet. For ethernet packets, the hardware address returned (if any) will be the MAC address of the packet source host. The destination MAC address is not known until after POSTROUTING and a successful ARP request, so cannot currently be retrieved.</p>

<p>The nfqnl_msg_packet_hw structure is defined in libnetfilter_queue.h as:</p>

<pre>        struct nfqnl_msg_packet_hw {
                uint16_t        hw_addrlen;
                uint16_t        _pad;
                uint8_t hw_addr[8];
        } __attribute__ ((packed));
</pre>
<p>Definition at line <b>1207</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_get_payload (struct nfq_data * nfad, unsigned char ** data)</h3>
<p>nfq_get_payload - get payload</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>data</i> Pointer of pointer that will be pointed to the payload</p>
<p>Retrieve the payload for a queued packet. The actual amount and type of data retrieved by this function will depend on the mode set with the <b>nfq_set_mode()</b> function.</p>

<p><b>Returns</b></p>
<p>-1 on error, otherwise &gt; 0.</p>
<p>Definition at line <b>1324</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>uint32_t nfq_get_physindev (struct nfq_data * nfad)</h3>
<p>nfq_get_physindev - get the physical interface that the packet was received</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p><b>Returns</b></p>
<p>The index of the physical device the queued packet was received via. If the returned index is 0, the packet was locally generated or the physical input interface is no longer known (ie. POSTROUTING?).</p>
<p>Definition at line <b>1042</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_get_physindev_name (struct nlif_handle * nlif_handle, struct nfq_data * nfad, char * name)</h3>
<p>nfq_get_physindev_name - get the name of the physical interface the packet was received through</p>
<p><b>Parameters</b></p>
<p><i>nlif_handle</i> pointer to a nlif interface resolving handle
<br/>
<i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>name</i> pointer to the buffer to receive the interface name; not more than IFNAMSIZ bytes will be copied to it.</p>
<p>See <b>nfq_get_indev_name()</b> documentation for nlif_handle usage.</p>

<p><b>Returns</b></p>
<p>-1 in case of error, &gt; 0 if it succeed.</p>
<p>Definition at line <b>1136</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>uint32_t nfq_get_physoutdev (struct nfq_data * nfad)</h3>
<p>nfq_get_physoutdev - get the physical interface that the packet output</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p>The index of the physical device the queued packet will be sent out. If the returned index is 0, the packet is destined for localhost or the physical output interface is not yet known (ie. PREROUTING?).</p>

<p><b>Returns</b></p>
<p>The index of physical interface that the packet output will be routed out.</p>
<p>Definition at line <b>1072</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_get_physoutdev_name (struct nlif_handle * nlif_handle, struct nfq_data * nfad, char * name)</h3>
<p>nfq_get_physoutdev_name - get the name of the interface the packet will be sent to</p>
<p><b>Parameters</b></p>
<p><i>nlif_handle</i> pointer to a nlif interface resolving handle
<br/>
<i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>name</i> pointer to the buffer to receive the interface name; not more than IFNAMSIZ bytes will be copied to it.</p>
<p>See <b>nfq_get_indev_name()</b> documentation for nlif_handle usage.</p>

<p><b>Returns</b></p>
<p>-1 in case of error, &gt; 0 if it succeed.</p>
<p>Definition at line <b>1177</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_get_secctx (struct nfq_data * nfad, unsigned char ** secdata)</h3>
<p>nfq_get_secctx - get the security context for this packet</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>secdata</i> data to write the security context to</p>
<p><b>Warning</b></p>
<p>If the NFQA_CFG_F_GSO flag is not set, then fragmented packets may be pushed into the queue. In this case, only one fragment will have the SECCTX field set. To deal with this issue always set NFQA_CFG_F_GSO.</p>
<p><b>Returns</b></p>
<p>-1 on error, otherwise &gt; 0</p>
<p>Definition at line <b>1298</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>uint32_t nfq_get_skbinfo (struct nfq_data * nfad)</h3>
<p>nfq_get_skbinfo - return the NFQA_SKB_INFO meta information</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function</p>
<p>This can be used to obtain extra information about a packet by testing the returned integer for any of the following bit flags:</p>

<ul> <li>NFQA_SKB_CSUMNOTREADY packet header checksums will be computed by hardware later on, i.e. tcp/ip checksums in the packet must not be validated, application should pretend they are correct.</li> <li>NFQA_SKB_GSO packet is an aggregated super-packet. It exceeds device mtu and will be (re-)split on transmit by hardware.</li> <li>NFQA_SKB_CSUM_NOTVERIFIED packet checksum was not yet verified by the kernel/hardware, for example because this is an incoming packet and the NIC does not perform checksum validation at hardware level.</li>
</ul>
<p><b>Returns</b></p>
<p>the skbinfo value</p>
<p><b>See also</b></p>
<p><b></b><b>nfq_set_queue_flags</b><b></b><b>(3)</b></p>
<p>Definition at line <b>1236</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_get_timestamp (struct nfq_data * nfad, struct timeval * tv)</h3>
<p>nfq_get_timestamp - get the packet timestamp</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>tv</i> structure to fill with timestamp info</p>
<p>Retrieves the received timestamp when the given queued packet.</p>

<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p>
<p>Definition at line <b>1002</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_get_uid (struct nfq_data * nfad, uint32_t * uid)</h3>
<p>nfq_get_uid - get the UID of the user the packet belongs to</p>
<p><b>Parameters</b></p>
<p><i>nfad</i> Netlink packet data handle passed to callback function
<br/>
<i>uid</i> Set to UID on return</p>
<p><b>Warning</b></p>
<p>If the NFQA_CFG_F_GSO flag is not set, then fragmented packets may be pushed into the queue. In this case, only one fragment will have the UID field set. To deal with this issue always set NFQA_CFG_F_GSO.</p>
<p><b>Returns</b></p>
<p>1 if there is a UID available, 0 otherwise.</p>
<p>Definition at line <b>1256</b> of file <b>libnetfilter_queue.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
