---
title: "nfq_set_verdict_batch2(3)"
name: "nfq_set_verdict_batch2"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_set_verdict_batch2/"
description: "Queue – Queue handling [DEPRECATED]"
---

<p>Queue – Queue handling [DEPRECATED]</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int nfq_fd (struct nfq_handle *h)
struct nfq_q_handle * nfq_create_queue (struct nfq_handle *h, uint16_t num, nfq_callback *cb, void *data)
int nfq_destroy_queue (struct nfq_q_handle *qh)
int nfq_handle_packet (struct nfq_handle *h, char *buf, int len)
int nfq_set_mode (struct nfq_q_handle *qh, uint8_t mode, uint32_t range)
int nfq_set_queue_flags (struct nfq_q_handle *qh, uint32_t mask, uint32_t flags)
int nfq_set_queue_maxlen (struct nfq_q_handle *qh, uint32_t queuelen)
int nfq_set_verdict (struct nfq_q_handle *qh, uint32_t id, uint32_t verdict, uint32_t data_len, const unsigned char *buf)
int nfq_set_verdict2 (struct nfq_q_handle *qh, uint32_t id, uint32_t verdict, uint32_t mark, uint32_t data_len, const unsigned char *buf)
int nfq_set_verdict_batch (struct nfq_q_handle *qh, uint32_t id, uint32_t verdict)
int nfq_set_verdict_batch2 (struct nfq_q_handle *qh, uint32_t id, uint32_t verdict, uint32_t mark)
int nfq_set_verdict_mark (struct nfq_q_handle *qh, uint32_t id, uint32_t verdict, uint32_t mark, uint32_t data_len, const unsigned char *buf)</code></pre><h2>Detailed Description</h2>
<p>Once libnetfilter_queue library has been initialised (See <b>LibrarySetup</b>), it is possible to bind the program to a specific queue. This can be done by using <b>nfq_create_queue()</b>.</p>

<p>The queue can then be tuned via <b>nfq_set_mode()</b> or <b>nfq_set_queue_maxlen()</b>.</p>

<p>Here's a little code snippet that create queue numbered 0:</p>

<pre>        printf(&quot;binding this socket to queue '0'\n&quot;);
        qh = nfq_create_queue(h,  0, &amp;cb, NULL);
        if (!qh) {
                fprintf(stderr, &quot;error during nfq_create_queue()\n&quot;);
                exit(1);
        }
        printf(&quot;setting copy_packet mode\n&quot;);
        if (nfq_set_mode(qh, NFQNL_COPY_PACKET, 0xffff) &lt; 0) {
                fprintf(stderr, &quot;can't set packet_copy mode\n&quot;);
                exit(1);
        }
</pre>
<p>Next step is the handling of incoming packets which can be done via a loop:</p>

<pre>        fd = nfq_fd(h);
        while ((rv = recv(fd, buf, sizeof(buf), 0)) &gt;= 0) {
                printf(&quot;pkt received\n&quot;);
                nfq_handle_packet(h, buf, rv);
        }</pre>
<p> <br/> When the decision on a packet has been choosed, the verdict has to be given by calling <b>nfq_set_verdict()</b> or <b>nfq_set_verdict2()</b>. The verdict determines the destiny of the packet as follows:</p>

<ul> <li>NF_DROP discarded the packet</li> <li>NF_ACCEPT the packet passes, continue iterations</li> <li>NF_QUEUE inject the packet into a different queue (the target queue number is in the high 16 bits of the verdict)</li> <li>NF_REPEAT iterate the same cycle once more</li> <li>NF_STOP accept, but don't continue iterations</li>
</ul>
<p>The verdict NF_STOLEN must not be used, as it has special meaning in the kernel. When using NF_REPEAT, one way to prevent re-queueing of the same packet is to also set an nfmark using nfq_set_verdict2, and set up the nefilter rules to only queue a packet when the mark is not (yet) set.</p>

<p>Data and information about the packet can be fetch by using message parsing functions (See <b>Parsing</b>).</p> <h2>Function Documentation</h2> <h3>struct nfq_q_handle * nfq_create_queue (struct nfq_handle * h, uint16_t num, nfq_callback * cb, void * data)</h3>
<p>nfq_create_queue - create a new queue handle and return it.</p>

<p><b>Parameters</b></p>
<p><i>h</i> Netfilter queue connection handle obtained via call to <b>nfq_open()</b>
<br/>
<i>num</i> the number of the queue to bind to
<br/>
<i>cb</i> callback function to call for each queued packet
<br/>
<i>data</i> custom data to pass to the callback function</p>
<p><b>Returns</b></p>
<p>a nfq_q_handle pointing to the newly created queue</p>
<p>Creates a new queue handle, and returns it. The new queue is identified by <b>num</b>, and the callback specified by <b>cb</b> will be called for each enqueued packet. The <b>data</b> argument will be passed unchanged to the callback. If a queue entry with id <b>num</b> already exists, this function will return failure and the existing entry is unchanged.</p>

<p>The nfq_callback type is defined in libnetfilter_queue.h as:</p>

<pre>typedef int nfq_callback(struct nfq_q_handle *qh,
                         struct nfgenmsg *nfmsg,
                         struct nfq_data *nfad, void *data);
</pre>
<p>Parameters:</p>
<ul> <li>qh The queue handle returned by nfq_create_queue</li> <li>nfmsg message objetc that contains the packet</li> <li>nfad Netlink packet data handle</li> <li>data the value passed to the data parameter of nfq_create_queue</li>
</ul>
<p>The callback should return &lt; 0 to stop processing.</p>
<p>Definition at line <b>538</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_destroy_queue (struct nfq_q_handle * qh)</h3>
<p>nfq_destroy_queue - destroy a queue handle</p>
<p><b>Parameters</b></p>
<p><i>qh</i> queue handle that we want to destroy created via nfq_create_queue</p>
<p>Removes the binding for the specified queue handle. This call also unbind from the nfqueue handler, so you don't have to call nfq_unbind_pf.</p>
<p>Definition at line <b>585</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_fd (struct nfq_handle * h)</h3>
<p>nfq_fd - get the file descriptor associated with the nfqueue handler</p>
<p><b>Parameters</b></p>
<p><i>h</i> Netfilter queue connection handle obtained via call to <b>nfq_open()</b></p>
<p><b>Returns</b></p>
<p>a file descriptor for the netlink connection associated with the given queue connection handle. The file descriptor can then be used for receiving the queued packets for processing.</p>
<p>This function returns a file descriptor that can be used for communication over the netlink connection associated with the given queue connection handle.</p>
<p>Definition at line <b>308</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_handle_packet (struct nfq_handle * h, char * buf, int len)</h3>
<p>nfq_handle_packet - handle a packet received from the nfqueue subsystem</p>
<p><b>Parameters</b></p>
<p><i>h</i> Netfilter queue connection handle obtained via call to <b>nfq_open()</b>
<br/>
<i>buf</i> data to pass to the callback
<br/>
<i>len</i> length of packet data in buffer</p>
<p>Triggers an associated callback for the given packet received from the queue. Packets can be read from the queue using <b>nfq_fd()</b> and recv(). See example code for <b>nfq_fd()</b>.</p>

<p><b>Returns</b></p>
<p>0 on success, non-zero on failure.</p>
<p>Definition at line <b>609</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_set_mode (struct nfq_q_handle * qh, uint8_t mode, uint32_t range)</h3>
<p>nfq_set_mode - set the amount of packet data that nfqueue copies to userspace</p>
<p><b>Parameters</b></p>
<p><i>qh</i> Netfilter queue handle obtained by call to <b>nfq_create_queue()</b>.
<br/>
<i>mode</i> the part of the packet that we are interested in
<br/>
<i>range</i> size of the packet that we want to get</p>
<p>Sets the amount of data to be copied to userspace for each packet queued to the given queue.</p>

<ul> <li>NFQNL_COPY_NONE - noop, do not use it</li> <li>NFQNL_COPY_META - copy only packet metadata</li> <li>NFQNL_COPY_PACKET - copy entire packet</li>
</ul>
<p><b>Returns</b></p>
<p>-1 on error; &gt;=0 otherwise.</p>
<p>Definition at line <b>630</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_set_queue_flags (struct nfq_q_handle * qh, uint32_t mask, uint32_t flags)</h3>
<p>nfq_set_queue_flags - set flags (options) for the kernel queue</p>
<p><b>Parameters</b></p>
<p><i>qh</i> Netfilter queue handle obtained by call to <b>nfq_create_queue()</b>.
<br/>
<i>mask</i> specifies which flag bits to modify
<br/>
<i>flags</i> bitmask of flags</p>
<p>Existing flags, that you may want to combine, are:</p>

<ul> <li>NFQA_CFG_F_FAIL_OPEN (requires Linux kernel &gt;= 3.6): the kernel will accept the packets if the kernel queue gets full. If this flag is not set, the default action in this case is to drop packets.</li> <li>NFQA_CFG_F_CONNTRACK (requires Linux kernel &gt;= 3.6): the kernel will include the Connection Tracking system information.</li> <li>NFQA_CFG_F_GSO (requires Linux kernel &gt;= 3.10): the kernel will not normalize offload packets, i.e. your application will need to be able to handle packets larger than the mtu.  </li>
</ul>
<p>Normalization is expensive, so this flag should always be set. Because attributes in netlink messages are limited to 65531 bytes, you also need to check the NFQA_CAP_LEN attribute, it contains the original size of the captured packet on the kernel side. If it is set and differs from the payload length, the packet was truncated. This also happens when limiting capture size with the NFQNL_COPY_PACKET setting, or when e.g. a local user sends a very large packet.</p>

<p>If your application validates checksums (e.g., tcp checksum), then you must also check if the NFQA_SKB_INFO attribute is present. If it is, you need to test the NFQA_SKB_CSUMNOTREADY bit:</p>

<pre>        if (attr[NFQA_SKB_INFO]) {
                uint32_t info = ntohl(mnl_attr_get_u32(attr[NFQA_SKB_INFO]));
                if (info &amp; NFQA_SKB_CSUMNOTREADY)
                        validate_checksums = false;
        }
</pre>
<p> <br/> if this bit is set, the layer 3/4 checksums of the packet appear incorrect, but are not (because they will be corrected later by the kernel). Please see example/nf-queue.c in the libnetfilter_queue source for more details.</p>
<dl> 
<dt> •</dt> 
<dd>NFQA_CFG_F_UID_GID: the kernel will dump UID and GID of the socket to which each packet belongs.</dd>
</dl>
<p>Here's a little code snippet to show how to use this API:</p>

<pre>        uint32_t flags = NFQA_CFG_F_FAIL_OPEN;
        uint32_t mask = NFQA_CFG_F_FAIL_OPEN;
        printf(&quot;Enabling fail-open on this q\n&quot;);
        err = nfq_set_queue_flags(qh, mask, flags);
        printf(&quot;Disabling fail-open on this q\n&quot;);
        flags &amp;= ~NFQA_CFG_F_FAIL_OPEN;
        err = nfq_set_queue_flags(qh, mask, flags);
</pre>
<dl> 
<dt>•</dt> 
<dd>NFQA_CFG_F_SECCTX: the kernel will dump security context of the socket to which each packet belongs.</dd>
</dl>
<p><b>Warning</b></p>
<p>When fragmentation occurs and NFQA_CFG_F_GSO is NOT set then the kernel dumps UID/GID and security context fields only for one fragment. To deal with this limitation always set NFQA_CFG_F_GSO.</p>
<p><b>Returns</b></p>
<p>-1 on error with errno set appropriately; =0 otherwise.</p>
<p>Definition at line <b>719</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_set_queue_maxlen (struct nfq_q_handle * qh, uint32_t queuelen)</h3>
<p>nfq_set_queue_maxlen - Set kernel queue maximum length parameter</p>
<p><b>Parameters</b></p>
<p><i>qh</i> Netfilter queue handle obtained by call to <b>nfq_create_queue()</b>.
<br/>
<i>queuelen</i> the length of the queue</p>
<p>Sets the size of the queue in kernel. This fixes the maximum number of packets the kernel will store before internally before dropping upcoming packets.</p>

<p><b>Returns</b></p>
<p>-1 on error; &gt;=0 otherwise.</p>
<p>Definition at line <b>752</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_set_verdict (struct nfq_q_handle * qh, uint32_t id, uint32_t verdict, uint32_t data_len, const unsigned char * buf)</h3>
<p>nfq_set_verdict - issue a verdict on a packet</p>
<p><b>Parameters</b></p>
<p><i>qh</i> Netfilter queue handle obtained by call to <b>nfq_create_queue()</b>.
<br/>
<i>id</i> ID assigned to packet by netfilter.
<br/>
<i>verdict</i> verdict to return to netfilter (NF_ACCEPT, NF_DROP)
<br/>
<i>data_len</i> number of bytes of data pointed to by <b>buf</b>
<br/>
<i>buf</i> the buffer that contains the packet data</p>
<p>Can be obtained by:</p>

<pre>        int id;
        struct nfqnl_msg_packet_hdr *ph = nfq_get_msg_packet_hdr(tb);
        if (ph)
                id = ntohl(ph-&gt;packet_id);
</pre>
<p>Notifies netfilter of the userspace verdict for the given packet. Every queued packet <i>must</i> have a verdict specified by userspace, either by calling this function, the <b>nfq_set_verdict2()</b> function, or the _batch versions of these functions.</p>

<p><b>Returns</b></p>
<p>-1 on error; &gt;= 0 otherwise.</p>
<p>Definition at line <b>856</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_set_verdict2 (struct nfq_q_handle * qh, uint32_t id, uint32_t verdict, uint32_t mark, uint32_t data_len, const unsigned char * buf)</h3>
<p>nfq_set_verdict2 - like nfq_set_verdict, but you can set the mark.</p>
<p><b>Parameters</b></p>
<p><i>qh</i> Netfilter queue handle obtained by call to <b>nfq_create_queue()</b>.
<br/>
<i>id</i> ID assigned to packet by netfilter.
<br/>
<i>verdict</i> verdict to return to netfilter (NF_ACCEPT, NF_DROP)
<br/>
<i>mark</i> mark to put on packet
<br/>
<i>data_len</i> number of bytes of data pointed to by <b>buf</b>
<br/>
<i>buf</i> the buffer that contains the packet data</p>
<p>Definition at line <b>874</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_set_verdict_batch (struct nfq_q_handle * qh, uint32_t id, uint32_t verdict)</h3>
<p>nfq_set_verdict_batch - issue verdicts on several packets at once</p>
<p><b>Parameters</b></p>
<p><i>qh</i> Netfilter queue handle obtained by call to <b>nfq_create_queue()</b>.
<br/>
<i>id</i> maximum ID of the packets that the verdict should be applied to.
<br/>
<i>verdict</i> verdict to return to netfilter (NF_ACCEPT, NF_DROP)</p>
<p>Unlike nfq_set_verdict, the verdict is applied to all queued packets whose packet id is smaller or equal to <b>id</b>.</p>

<p>batch support was added in Linux 3.1. These functions will fail silently on older kernels.</p>
<p>Definition at line <b>895</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_set_verdict_batch2 (struct nfq_q_handle * qh, uint32_t id, uint32_t verdict, uint32_t mark)</h3>
<p>nfq_set_verdict_batch2 - like nfq_set_verdict_batch, but you can set a mark.</p>
<p><b>Parameters</b></p>
<p><i>qh</i> Netfilter queue handle obtained by call to <b>nfq_create_queue()</b>.
<br/>
<i>id</i> maximum ID of the packets that the verdict should be applied to.
<br/>
<i>verdict</i> verdict to return to netfilter (NF_ACCEPT, NF_DROP)
<br/>
<i>mark</i> mark to put on packet</p>
<p>Definition at line <b>910</b> of file <b>libnetfilter_queue.c</b>.</p> <h3>int nfq_set_verdict_mark (struct nfq_q_handle * qh, uint32_t id, uint32_t verdict, uint32_t mark, uint32_t data_len, const unsigned char * buf)</h3>
<p>nfq_set_verdict_mark - like nfq_set_verdict, but you can set the mark.</p>
<p><b>Parameters</b></p>
<p><i>qh</i> Netfilter queue handle obtained by call to <b>nfq_create_queue()</b>.
<br/>
<i>id</i> ID assigned to packet by netfilter.
<br/>
<i>verdict</i> verdict to return to netfilter (NF_ACCEPT, NF_DROP)
<br/>
<i>mark</i> the mark to put on the packet, in network byte order.
<br/>
<i>data_len</i> number of bytes of data pointed to by <b>buf</b>
<br/>
<i>buf</i> the buffer that contains the packet data</p>
<p><b>Returns</b></p>
<p>-1 on error; &gt;= 0 otherwise.</p>
<p>This function is deprecated since it is broken, its use is highly discouraged. Please, use nfq_set_verdict2 instead.</p>
<p>Definition at line <b>932</b> of file <b>libnetfilter_queue.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
