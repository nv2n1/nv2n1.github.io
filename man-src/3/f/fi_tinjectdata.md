---
title: "fi_tinjectdata(3)"
name: "fi_tinjectdata"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fi_tinjectdata/"
description: "fi_tagged – Tagged data transfer operations"
---

<p>fi_tagged – Tagged data transfer operations</p>
<dl> 
<dt>fi_trecv / fi_trecvv / fi_trecvmsg</dt> 
<dd>Post a buffer to receive an incoming message</dd> 
<dt>fi_tsend / fi_tsendv / fi_tsendmsg / fi_tinject / fi_tsenddata</dt> 
<dd>Initiate an operation to send a message</dd>
</dl> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;rdma/fi_tagged.h&gt;
ssize_t fi_trecv(struct fid_ep *ep, void *buf, size_t len, void *desc,
    fi_addr_t src_addr, uint64_t tag, uint64_t ignore, void *context);
ssize_t fi_trecvv(struct fid_ep *ep, const struct iovec *iov, void **desc,
    size_t count, fi_addr_t src_addr, uint64_t tag, uint64_t ignore,
    void *context);
ssize_t fi_trecvmsg(struct fid_ep *ep, const struct fi_msg_tagged *msg,
    uint64_t flags);
ssize_t fi_tsend(struct fid_ep *ep, const void *buf, size_t len,
    void *desc, fi_addr_t dest_addr, uint64_t tag, void *context);
ssize_t fi_tsendv(struct fid_ep *ep, const struct iovec *iov,
    void **desc, size_t count, fi_addr_t dest_addr, uint64_t tag,
    void *context);
ssize_t fi_tsendmsg(struct fid_ep *ep, const struct fi_msg_tagged *msg,
    uint64_t flags);
ssize_t fi_tinject(struct fid_ep *ep, const void *buf, size_t len,
    fi_addr_t dest_addr, uint64_t tag);
ssize_t fi_tsenddata(struct fid_ep *ep, const void *buf, size_t len,
    void *desc, uint64_t data, fi_addr_t dest_addr, uint64_t tag,
    void *context);
ssize_t fi_tinjectdata(struct fid_ep *ep, const void *buf, size_t len,
    uint64_t data, fi_addr_t dest_addr, uint64_t tag);
    </pre> </dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>fid</i></dt> 
<dd>Fabric endpoint on which to initiate tagged communication operation.</dd> 
<dt><i>buf</i></dt> 
<dd>Data buffer to send or receive.</dd> 
<dt><i>len</i></dt> 
<dd>Length of data buffer to send or receive, specified in bytes. Valid transfers are from 0 bytes up to the endpoint’s max_msg_size.</dd> 
<dt><i>iov</i></dt> 
<dd>Vectored data buffer.</dd> 
<dt><i>count</i></dt> 
<dd>Count of vectored data entries.</dd> 
<dt><i>tag</i></dt> 
<dd>Tag associated with the message.</dd> 
<dt><i>ignore</i></dt> 
<dd>Mask of bits to ignore applied to the tag for receive operations.</dd> 
<dt><i>desc</i></dt> 
<dd>Memory descriptor associated with the data buffer. See fi_mr(3).</dd> 
<dt><i>data</i></dt> 
<dd>Remote CQ data to transfer with the sent data.</dd> 
<dt><i>dest_addr</i></dt> 
<dd>Destination address for connectionless transfers. Ignored for connected endpoints.</dd> 
<dt><i>src_addr</i></dt> 
<dd>Applies only to connectionless endpoints configured with the FI_DIRECTED_RECV. For all other endpoint configurations, src_addr is ignored. src_addr defines the source address to receive from. By default, the src_addr is treated as a source endpoint address (i.e. fi_addr_t returned from fi_av_insert / fi_av_insertsvc / fi_av_remove). If the FI_AUTH_KEY flag is specified with fi_trecvmsg, src_addr is treated as a source authorization key (i.e. fi_addr_t returned from fi_av_insert_auth_key). If set to FI_ADDR_UNSPEC, any source address may match.</dd> 
<dt><i>msg</i></dt> 
<dd>Message descriptor for send and receive operations.</dd> 
<dt><i>flags</i></dt> 
<dd>Additional flags to apply for the send or receive operation.</dd> 
<dt><i>context</i></dt> 
<dd>User specified pointer to associate with the operation. This parameter is ignored if the operation will not generate a successful completion, unless an op flag specifies the context parameter be used for required input.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Tagged messages are data transfers which carry a key or tag with the message buffer. The tag is used at the receiving endpoint to match the incoming message with a corresponding receive buffer. Message tags match when the receive buffer tag is the same as the send buffer tag with the ignored bits masked out. This can be stated as:</p>
<dl> 
 
<dd> <pre>send_tag &amp; ~ignore == recv_tag &amp; ~ignore
or
send_tag | ignore == recv_tag | ignore
    </pre> </dd>
</dl>
<p>In general, message tags are checked against receive buffers in the order in which messages have been posted to the endpoint. See the ordering discussion below for more details.</p>
<p>The send functions – fi_tsend, fi_tsendv, fi_tsendmsg, fi_tinject, and fi_tsenddata – are used to transmit a tagged message from one endpoint to another endpoint. The main difference between send functions are the number and type of parameters that they accept as input. Otherwise, they perform the same general function.</p>
<p>The receive functions – fi_trecv, fi_trecvv, fi_recvmsg – post a data buffer to an endpoint to receive inbound tagged messages. Similar to the send operations, receive operations operate asynchronously. Users should not touch the posted data buffer(s) until the receive operation has completed. Posted receive buffers are matched with inbound send messages based on the tags associated with the send and receive buffers.</p>
<p>An endpoint must be enabled before an application can post send or receive operations to it. For connected endpoints, receive buffers may be posted prior to connect or accept being called on the endpoint. This ensures that buffers are available to receive incoming data immediately after the connection has been established.</p>
<p>Completed message operations are reported to the user through one or more event collectors associated with the endpoint. Users provide context which are associated with each operation, and is returned to the user as part of the event completion. See fi_cq for completion event details.</p> <h3>fi_tsend</h3>
<p>The call fi_tsend transfers the data contained in the user-specified data buffer to a remote endpoint, with message boundaries being maintained. The local endpoint must be connected to a remote endpoint or destination before fi_tsend is called. Unless the endpoint has been configured differently, the data buffer passed into fi_tsend must not be touched by the application until the fi_tsend call completes asynchronously.</p> <h3>fi_tsendv</h3>
<p>The fi_tsendv call adds support for a scatter-gather list to fi_tsend. The fi_sendv transfers the set of data buffers referenced by the iov parameter to a remote endpoint as a single message.</p> <h3>fi_tsendmsg</h3>
<p>The fi_tsendmsg call supports data transfers over both connected and connectionless endpoints, with the ability to control the send operation per call through the use of flags. The fi_tsendmsg function takes a struct fi_msg_tagged as input.</p>
<dl> 
 
<dd> <pre>struct fi_msg_tagged {
    const struct iovec *msg_iov; /* scatter-gather array */
    void               *desc;    /* data descriptor */
    size_t             iov_count;/* # elements in msg_iov */
    fi_addr_t          addr;    /* optional endpoint address */
    uint64_t           tag;      /* tag associated with message */
    uint64_t           ignore;   /* mask applied to tag for receives */
    void               *context; /* user-defined context */
    uint64_t           data;     /* optional immediate data */
};
    </pre> </dd>
</dl> <h3>fi_tinject</h3>
<p>The tagged inject call is an optimized version of fi_tsend. It provides similar completion semantics as fi_inject fi_msg(3).</p> <h3>fi_tsenddata</h3>
<p>The tagged send data call is similar to fi_tsend, but allows for the sending of remote CQ data (see FI_REMOTE_CQ_DATA flag) as part of the transfer.</p> <h3>fi_tinjectdata</h3>
<p>The tagged inject data call is similar to fi_tinject, but allows for the sending of remote CQ data (see FI_REMOTE_CQ_DATA flag) as part of the transfer.</p> <h3>fi_trecv</h3>
<p>The fi_trecv call posts a data buffer to the receive queue of the corresponding endpoint. Posted receives are searched in the order in which they were posted in order to match sends. Message boundaries are maintained. The order in which the receives complete is dependent on the endpoint type and protocol.</p> <h3>fi_trecvv</h3>
<p>The fi_trecvv call adds support for a scatter-gather list to fi_trecv. The fi_trecvv posts the set of data buffers referenced by the iov parameter to a receive incoming data.</p> <h3>fi_trecvmsg</h3>
<p>The fi_trecvmsg call supports posting buffers over both connected and connectionless endpoints, with the ability to control the receive operation per call through the use of flags. The fi_trecvmsg function takes a struct fi_msg_tagged as input.</p> <h2>FLAGS</h2>
<p>The fi_trecvmsg and fi_tsendmsg calls allow the user to specify flags which can change the default message handling of the endpoint. Flags specified with fi_trecvmsg / fi_tsendmsg override most flags previously configured with the endpoint, except where noted (see fi_endpoint). The following list of flags are usable with fi_trecvmsg and/or fi_tsendmsg.</p>
<dl> 
<dt><i>FI_REMOTE_CQ_DATA</i></dt> 
<dd>Applies to fi_tsendmsg. Indicates that remote CQ data is available and should be sent as part of the request. See fi_getinfo for additional details on FI_REMOTE_CQ_DATA. This flag is implicitly set for fi_tsenddata and fi_tinjectdata.</dd> 
<dt><i>FI_COMPLETION</i></dt> 
<dd>Indicates that a completion entry should be generated for the specified operation. The endpoint must be bound to a completion queue with FI_SELECTIVE_COMPLETION that corresponds to the specified operation, or this flag is ignored.</dd> 
<dt><i>FI_MORE</i></dt> 
<dd>Indicates that the user has additional requests that will immediately be posted after the current call returns. Use of this flag may improve performance by enabling the provider to optimize its access to the fabric hardware.</dd> 
<dt><i>FI_INJECT</i></dt> 
<dd>Applies to fi_tsendmsg. Indicates that the outbound data buffer should be returned to user immediately after the send call returns, even if the operation is handled asynchronously. This may require that the underlying provider implementation copy the data into a local buffer and transfer out of that buffer. This flag can only be used with messages smaller than inject_size.</dd> 
<dt><i>FI_MULTI_RECV</i></dt> 
<dd>Applies to posted tagged receive operations when the FI_TAGGED_MULTI_RECV capability is enabled. This flag allows the user to post a single tagged receive buffer that will receive multiple incoming messages. Received messages will be packed into the receive buffer until the buffer has been consumed. Use of this flag may cause a single posted receive operation to generate multiple events as messages are placed into the buffer. The placement of received data into the buffer may be subjected to provider specific alignment restrictions.</dd>
</dl>
<p>The buffer will be released by the provider when the available buffer space falls below the specified minimum (see FI_OPT_MIN_MULTI_RECV). Note that an entry to the associated receive completion queue will always be generated when the buffer has been consumed, even if other receive completions have been suppressed (i.e. the Rx context has been configured for FI_SELECTIVE_COMPLETION). See the FI_MULTI_RECV completion flag fi_cq(3).</p>
<dl> 
<dt><i>FI_INJECT_COMPLETE</i></dt> 
<dd>Applies to fi_tsendmsg. Indicates that a completion should be generated when the source buffer(s) may be reused.</dd> 
<dt><i>FI_TRANSMIT_COMPLETE</i></dt> 
<dd>Applies to fi_tsendmsg. Indicates that a completion should not be generated until the operation has been successfully transmitted and is no longer being tracked by the provider.</dd> 
<dt><i>FI_MATCH_COMPLETE</i></dt> 
<dd>Applies to fi_tsendmsg. Indicates that a completion should be generated only after the message has either been matched with a tagged buffer or was discarded by the target application.</dd> 
<dt><i>FI_FENCE</i></dt> 
<dd>Applies to transmits. Indicates that the requested operation, also known as the fenced operation, and any operation posted after the fenced operation will be deferred until all previous operations targeting the same peer endpoint have completed. Operations posted after the fencing will see and/or replace the results of any operations initiated prior to the fenced operation.</dd>
</dl>
<p>The ordering of operations starting at the posting of the fenced operation (inclusive) to the posting of a subsequent fenced operation (exclusive) is controlled by the endpoint’s ordering semantics.</p>
<dl> 
<dt><i>FI_AUTH_KEY</i></dt> 
<dd>Only valid with domains configured with FI_AV_AUTH_KEY and connectionless endpoints configured with FI_DIRECTED_RECV or FI_TAGGED_DIRECTED_RECV. When used with fi_trecvmsg, this flag denotes that the src_addr is an authorization key fi_addr_t instead of an endpoint fi_addr_t.</dd>
</dl>
<p>The following flags may be used with fi_trecvmsg.</p>
<dl> 
<dt><i>FI_PEEK</i></dt> 
<dd>The peek flag may be used to see if a specified message has arrived. A peek request is often useful on endpoints that have provider allocated buffering enabled. Unlike standard receive operations, a receive operation with the FI_PEEK flag set does not remain queued with the provider after the peek completes successfully. The peek operation operates asynchronously, and the results of the peek operation are available in the completion queue associated with the endpoint. If no message is found matching the tags specified in the peek request, then a completion queue error entry with err field set to FI_ENOMSG will be available.</dd>
</dl>
<p>If a peek request locates a matching message, the operation will complete successfully. The returned completion data will indicate the meta-data associated with the message, such as the message length, completion flags, available CQ data, tag, and source address. The data available is subject to the completion entry format (e.g. struct fi_cq_tagged_entry).</p>
<dl> 
<dt><i>FI_CLAIM</i></dt> 
<dd>If this flag is used in conjunction with FI_PEEK, it indicates if the peek request completes successfully – indicating that a matching message was located – the message is claimed by caller. Claimed messages can only be retrieved using a subsequent, paired receive operation with the FI_CLAIM flag set. A receive operation with the FI_CLAIM flag set, but FI_PEEK not set is used to retrieve a previously claimed message.</dd>
</dl>
<p>In order to use the FI_CLAIM flag, an application must supply a struct fi_context structure as the context for the receive operation. The same fi_context structure used for an FI_PEEK + FI_CLAIM operation must be used by the paired FI_CLAIM request.</p>
<dl> 
<dt><i>FI_DISCARD</i></dt> 
<dd>This flag may be used in conjunction with either FI_PEEK or FI_CLAIM. If this flag is used in conjunction with FI_PEEK, it indicates if the peek request completes successfully – indicating that a matching message was located – the message is discarded by the provider, as the data is not needed by the application. This flag may also be used in conjunction with FI_CLAIM in order to discard a message previously claimed using an FI_PEEK + FI_CLAIM request.</dd>
</dl>
<p>If this flag is set, the input buffer(s) and length parameters are ignored.</p> <h2>RETURN VALUE</h2>
<p>The tagged send and receive calls return 0 on success. On error, a negative value corresponding to fabric <i>errno </i> is returned. Fabric errno values are defined in fi_errno.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>-FI_EAGAIN</i></dt> 
<dd>See fi_msg(3) for a detailed description of handling FI_EAGAIN.</dd> 
<dt><i>-FI_EINVAL</i></dt> 
<dd>Indicates that an invalid argument was supplied by the user.</dd> 
<dt><i>-FI_EOTHER</i></dt> 
<dd>Indicates that an unspecified error occurred.</dd>
</dl> <h2>SEE ALSO</h2>
<p>fi_getinfo(3), fi_endpoint(3), fi_domain(3), fi_cq(3)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>
