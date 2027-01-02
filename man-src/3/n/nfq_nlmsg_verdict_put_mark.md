---
title: "nfq_nlmsg_verdict_put_mark(3)"
name: "nfq_nlmsg_verdict_put_mark"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_nlmsg_verdict_put_mark/"
description: "nfq_verd – Verdict helpers"
---

<p>nfq_verd – Verdict helpers</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void nfq_nlmsg_verdict_put (struct nlmsghdr *nlh, int id, int verdict)
void nfq_nlmsg_verdict_put_mark (struct nlmsghdr *nlh, uint32_t mark)
void nfq_nlmsg_verdict_put_pkt (struct nlmsghdr *nlh, const void *pkt, uint32_t plen)</code></pre> <h2>Function Documentation</h2> <h3>void nfq_nlmsg_verdict_put (struct nlmsghdr * nlh, int id, int verdict)</h3>
<p>nfq_nlmsg_verdict_put - Put a verdict into a Netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> Pointer to netlink message
<br/>
<i>id</i> ID assigned to packet by netfilter
<br/>
<i>verdict</i> verdict to return to netfilter (see <b>Verdicts</b> below)</p>
<p><b>Verdicts</b></p>
<p><b>NF_DROP</b> Drop the packet. This is final.
<br/> <b>NF_ACCEPT</b> Accept the packet. Processing of the current base chain and any called chains terminates, but the packet may still be processed by subsequently invoked base chains.
<br/> <b>NF_STOP</b> Like <b>NF_ACCEPT</b>, but skip any further base chains using the current hook.
<br/> <b>NF_REPEAT</b> Like <b>NF_ACCEPT</b>, but re-queue this packet to the current base chain. One way to prevent a re-queueing loop is to also set a packet mark using <b>nfq_nlmsg_verdict_put_mark()</b> and have the program test for this mark in attr[NFQA_MARK]; or have the nefilter rules do this test.
<br/> <b>NF_QUEUE_NR</b>(<i>new_queue</i>) Like <b>NF_ACCEPT</b>, but queue this packet to queue number <i>new_queue</i>. As with the command-line <b>queue</b> <b>num</b> verdict, if no process is listening to that queue then the packet is discarded; but again like with the command-line, one may OR in a flag to bypass <i>new_queue</i> if there is no listener, as in this snippet:</p>
<pre>       nfq_nlmsg_verdict_put(nlh, id, NF_QUEUE_NR(new_queue) |
               NF_VERDICT_FLAG_QUEUE_BYPASS);
</pre> <p>See <b>examples/nf-queue.c</b>, line 46 for an example of how to use this function in context. The calling sequence is <b>main</b> --&gt; <b>mnl_cb_run</b> --&gt; <b>queue_cb</b> --&gt; <b>nfq_send_verdict</b> --&gt; <b>nfq_nlmsg_verdict_put</b> (<b>cb</b> being short for <b>callback</b>).</p>
<p>Definition at line <b>72</b> of file <b>nlmsg.c</b>.</p> <h3>void nfq_nlmsg_verdict_put_mark (struct nlmsghdr * nlh, uint32_t mark)</h3>
<p>nfq_nlmsg_verdict_put_mark - Put a packet mark into a netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> Pointer to netlink message
<br/>
<i>mark</i> Value of mark to put</p>
<p>The mark becomes part of the packet's metadata, and may be tested by the <i>nft primary expression</i> <b>meta mark</b></p>
<p><b>See also</b></p>
<p><b>nft</b>(1)</p>
<p>Definition at line <b>91</b> of file <b>nlmsg.c</b>.</p> <h3>void nfq_nlmsg_verdict_put_pkt (struct nlmsghdr * nlh, const void * pkt, uint32_t plen)</h3>
<p>nfq_nlmsg_verdict_put_pkt - Put replacement packet content into a netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> Pointer to netlink message
<br/>
<i>pkt</i> Pointer to start of modified IP datagram
<br/>
<i>plen</i> Length of modified IP datagram</p>
<p>There is only ever a need to return packet content if it has been modified. Usually one of the nfq_*_mangle_* functions does the modifying.</p>

<p>This code snippet uses nfq_udp_mangle_ipv4. See <b>nf-queue.c</b> for context:</p>

<pre>// main calls queue_cb (line 64) to process an enqueued packet:
        // Extra variables
        uint8_t *payload, *rep_data;
        unsigned int match_offset, match_len, rep_len;
        // The next line was commented-out (with payload void*)
        payload = mnl_attr_get_payload(attr[NFQA_PAYLOAD]);
        // Copy data to a packet buffer (allow 255 bytes for mangling).
        pktb = pktb_alloc(AF_INET, payload, plen, 255);
        // (decide that this packet needs mangling)
        nfq_udp_mangle_ipv4(pktb, match_offset, match_len, rep_data, rep_len);
        // nfq_udp_mangle_ipv4 updates packet length, no need to track locally
        // Eventually nfq_send_verdict (line 39) gets called
        // The received packet may or may not have been modified.
        // Add this code before nfq_nlmsg_verdict_put call:
        if (pktb_mangled(pktb))
                nfq_nlmsg_verdict_put_pkt(nlh, pktb_data(pktb), pktb_len(pktb));
</pre>
<p>Definition at line <b>130</b> of file <b>nlmsg.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
