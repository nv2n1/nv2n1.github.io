---
title: "fi_efa(7)"
name: "fi_efa"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fi_efa/"
description: "fi_efa – The Amazon Elastic Fabric Adapter (EFA) Provider"
---

<p>fi_efa – The Amazon Elastic Fabric Adapter (EFA) Provider</p> <h2>OVERVIEW</h2>
<p>The EFA provider supports the Elastic Fabric Adapter (EFA) device on Amazon EC2. EFA provides reliable and unreliable datagram send/receive with direct hardware access from userspace (OS bypass).</p> <h2>SUPPORTED FEATURES</h2>
<p>The following features are supported:</p>
<dl> 
<dt><i>Endpoint types</i></dt> 
<dd>The provider supports endpoint type <i>FI_EP_DGRAM</i>, and <i>FI_EP_RDM</i> on a new Scalable (unordered) Reliable Datagram protocol (SRD). SRD provides support for reliable datagrams and more complete error handling than typically seen with other Reliable Datagram (RD) implementations. The EFA provider provides segmentation, reassembly of out-of-order packets to provide send-after-send ordering guarantees to applications via its <i>FI_EP_RDM</i> endpoint.</dd> 
<dt><i>RDM Endpoint capabilities</i></dt> 
<dd>The following data transfer interfaces are supported via the <i>FI_EP_RDM</i> endpoint: <i>FI_MSG</i>, <i>FI_TAGGED</i>, and <i>FI_RMA</i>. <i>FI_SEND</i>, <i>FI_RECV</i>, <i>FI_DIRECTED_RECV</i>, <i>FI_MULTI_RECV</i>, and <i>FI_SOURCE</i> capabilities are supported. The endpoint provides send-after-send guarantees for data operations. The <i>FI_EP_RDM</i> endpoint does not have a maximum message size.</dd> 
<dt><i>DGRAM Endpoint capabilities</i></dt> 
<dd>The DGRAM endpoint only supports <i>FI_MSG</i> capability with a maximum message size of the MTU of the underlying hardware (approximately 8 KiB).</dd> 
<dt><i>Address vectors</i></dt> 
<dd>The provider supports <i>FI_AV_TABLE</i>. <i>FI_AV_MAP</i> was deprecated in Libfabric 2.x. Applications can still use <i>FI_AV_MAP</i> to create an address vector. But the EFA provider implementation will print a warning and switch to <i>FI_AV_TABLE</i>. <i>FI_EVENT</i> is unsupported.</dd> 
<dt><i>Completion events</i></dt> 
<dd>The provider supports <i>FI_CQ_FORMAT_CONTEXT</i>, <i>FI_CQ_FORMAT_MSG</i>, and <i>FI_CQ_FORMAT_DATA</i>. <i>FI_CQ_FORMAT_TAGGED</i> is supported on the RDM endpoint. Wait objects are not currently supported.</dd> 
<dt><i>Modes</i></dt> 
<dd>The provider requires the use of <i>FI_MSG_PREFIX</i> when running over the DGRAM endpoint, and requires <i>FI_MR_LOCAL</i> for all memory registrations on the DGRAM endpoint.</dd> 
<dt><i>Memory registration modes</i></dt> 
<dd>The RDM endpoint does not require memory registration for send and receive operations, i.e. it does not require <i>FI_MR_LOCAL</i>. Applications may specify <i>FI_MR_LOCAL</i> in the MR mode flags in order to use descriptors provided by the application. The <i>FI_EP_DGRAM</i> endpoint only supports <i>FI_MR_LOCAL</i>.</dd> 
<dt><i>Progress</i></dt> 
<dd>RDM and DGRAM endpoints support <i>FI_PROGRESS_MANUAL</i>. EFA erroneously claims the support for <i>FI_PROGRESS_AUTO</i>, despite not properly supporting automatic progress. Unfortunately, some Libfabric consumers also ask for <i>FI_PROGRESS_AUTO</i> when they only require <i>FI_PROGRESS_MANUAL</i>, and fixing this bug would break those applications. This will be fixed in a future version of the EFA provider by adding proper support for <i>FI_PROGRESS_AUTO</i>.</dd> 
<dt><i>Threading</i></dt> 
<dd>The RDM endpoint supports <i>FI_THREAD_SAFE</i>, the DGRAM endpoint supports <i>FI_THREAD_DOMAIN</i>, i.e. the provider is not thread safe when using the DGRAM endpoint.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>The DGRAM endpoint does not support <i>FI_ATOMIC</i> interfaces. For RMA operations, completion events for RMA targets (<i>FI_RMA_EVENT</i>) is not supported. The DGRAM endpoint does not fully protect against resource overruns, so resource management is disabled for this endpoint (<i>FI_RM_DISABLED</i>).</p>
<p>No support for selective completions.</p>
<p>No support for counters for the DGRAM endpoint.</p>
<p>No support for inject.</p> <h3>Zero-copy receive mode</h3>
<dl> 
<dt>•</dt> 
<dd>The receive operation cannot be cancelled via fi_cancel().</dd> 
<dt>•</dt> 
<dd>Zero-copy receive mode can be enabled only if SHM transfer is disabled.</dd> 
<dt>•</dt> 
<dd>Unless the application explicitly disables P2P, e.g. via FI_HMEM_P2P_DISABLED, zero-copy receive can be enabled only if available FI_HMEM devices all have P2P support.</dd>
</dl>
<p>When using FI_HMEM for AWS Neuron or Habana SynapseAI buffers, the provider requires peer to peer transaction support between the EFA and the FI_HMEM device. Therefore, the FI_HMEM_P2P_DISABLED option is not supported by the EFA provider for AWS Neuron or Habana SynapseAI.</p> <h2>PROVIDER SPECIFIC ENDPOINT LEVEL OPTION</h2>
<dl> 
<dt><i>FI_OPT_EFA_RNR_RETRY</i></dt> 
<dd>Defines the number of RNR retry. The application can use it to reset RNR retry counter via the call to fi_setopt. Note that this option must be set before the endpoint is enabled. Otherwise, the call will fail. Also note that this option only applies to RDM endpoint.</dd> 
<dt><i>FI_OPT_EFA_EMULATED_READ, FI_OPT_EFA_EMULATED_WRITE, FI_OPT_EFA_EMULATED_ATOMICS - bool</i></dt> 
<dd>These options only apply to the fi_getopt() call. They are used to query the EFA provider to determine if the endpoint is emulating Read, Write, and Atomic operations (return value is true), or if these operations are assisted by hardware support (return value is false).</dd> 
<dt><i>FI_OPT_EFA_USE_DEVICE_RDMA - bool</i></dt> 
<dd>These option only applies to the fi_setopt() call. Only available if the application selects a libfabric API version &gt;= 1.18. This option allows an application to change libfabric’s behavior with respect to RDMA transfers. Note that there is also an environment variable FI_EFA_USE_DEVICE_RDMA which the user may set as well. If the environment variable and the argument provided with this variable are in conflict, then fi_setopt will return -FI_EINVAL, and the environment variable will be respected. If the hardware does not support RDMA and the argument is true, then fi_setopt will return -FI_EOPNOTSUPP. If the application uses API version &lt; 1.18, the argument is ignored and fi_setopt returns -FI_ENOPROTOOPT. The default behavior for RDMA transfers depends on API version. For API &gt;= 1.18 RDMA is enabled by default on any hardware which supports it. For API&lt;1.18, RDMA is enabled by default only on certain newer hardware revisions.</dd> 
<dt><i>FI_OPT_EFA_SENDRECV_IN_ORDER_ALIGNED_128_BYTES - bool</i></dt> 
<dd>These option only applies to the fi_setopt() call. It is used to force the endpoint to use in-order send/recv operation for each 128 bytes aligned block. Enabling the option will guarantee data inside each 128 bytes aligned block being sent and received in order, it will also guarantee data to be delivered to the receive buffer only once. If endpoint is not able to support this feature, it will return -FI_EOPNOTSUPP for the call to fi_setopt().</dd> 
<dt><i>FI_OPT_EFA_WRITE_IN_ORDER_ALIGNED_128_BYTES - bool</i></dt> 
<dd>These option only applies to the fi_setopt() call.. It is used to set the endpoint to use in-order RDMA write operation for each 128 bytes aligned block. Enabling the option will guarantee data inside each 128 bytes aligned block being written in order, it will also guarantee data to be delivered to the target buffer only once. If endpoint is not able to support this feature, it will return -FI_EOPNOTSUPP for the call to fi_setopt().</dd>
</dl> <h2>PROVIDER SPECIFIC DOMAIN OPS</h2>
<p>The efa provider exports extensions for operations that are not provided by the standard libfabric interface. These extensions are available via the “fi_ext_efa.h” header file.</p> <h3>Domain Operation Extension</h3>
<p>Domain operation extension is obtained by calling fi_open_ops (see <a href="/docs/linux/man/3-fi_domain/">fi_domain</a>(3))</p>
<dl> 
 
<dd> <pre>int fi_open_ops(struct fid *domain, const char *name, uint64_t flags,
    void **ops, void *context);
    </pre> </dd>
</dl>
<p>and requesting FI_EFA_DOMAIN_OPS in name. fi_open_ops returns ops as the pointer to the function table fi_efa_ops_domain defined as follows:</p>
<dl> 
 
<dd> <pre>struct fi_efa_ops_domain {
    int (*query_mr)(struct fid_mr *mr, struct fi_efa_mr_attr *mr_attr);
};
    </pre> </dd>
</dl>
<p>It contains the following operations</p> <h3>query_mr</h3>
<p>This op query an existing memory registration as input, and outputs the efa specific mr attribute which is defined as follows</p>
<dl> 
 
<dd> <pre>struct fi_efa_mr_attr {
    uint16_t ic_id_validity;
    uint16_t recv_ic_id;
    uint16_t rdma_read_ic_id;
    uint16_t rdma_recv_ic_id;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>ic_id_validity</i></dt> 
<dd>Validity mask of interconnect id fields. Currently the following bits are supported in the mask:</dd>
</dl> <p>FI_EFA_MR_ATTR_RECV_IC_ID: recv_ic_id has a valid value.</p>
<p>FI_EFA_MR_ATTR_RDMA_READ_IC_ID: rdma_read_ic_id has a valid value.</p>
<p>FI_EFA_MR_ATTR_RDMA_RECV_IC_ID: rdma_recv_ic_id has a valid value.</p> <dl> 
<dt><i>recv_ic_id</i></dt> 
<dd>Physical interconnect used by the device to reach the MR for receive operation. It is only valid when ic_id_validity has the FI_EFA_MR_ATTR_RECV_IC_ID bit.</dd> 
<dt><i>rdma_read_ic_id</i></dt> 
<dd>Physical interconnect used by the device to reach the MR for RDMA read operation. It is only valid when ic_id_validity has the FI_EFA_MR_ATTR_RDMA_READ_IC_ID bit.</dd> 
<dt><i>rdma_recv_ic_id</i></dt> 
<dd>Physical interconnect used by the device to reach the MR for RDMA write receive. It is only valid when ic_id_validity has the FI_EFA_MR_ATTR_RDMA_RECV_IC_ID bit.</dd>
</dl> <h3>Return value</h3>
<p><b>query_mr()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>Traffic Class (tclass) in EFA</h2>
<p>To prioritize the messages from a given endpoint, user can specify fi_info-&gt;tx_attr-&gt;tclass = FI_TC_LOW_LATENCY in the fi_endpoint() call to set the service level in rdma-core. All other tclass values will be ignored.</p> <h2>RUNTIME PARAMETERS</h2>
<dl> 
<dt><i>FI_EFA_IFACE</i></dt> 
<dd>A comma-delimited list of EFA device, i.e. NIC, names that should be visible to the application. This paramater can be used to include/exclude NICs to enforce process affinity based on the hardware topology. The default value is “all” which allows all available NICs to be discovered.</dd> 
<dt><i>FI_EFA_TX_SIZE</i></dt> 
<dd>Maximum number of transmit operations before the provider returns -FI_EAGAIN. For only the RDM endpoint, this parameter will cause transmit operations to be queued when this value is set higher than the default and the transmit queue is full.</dd> 
<dt><i>FI_EFA_RX_SIZE</i></dt> 
<dd>Maximum number of receive operations before the provider returns -FI_EAGAIN.</dd>
</dl> <h2>RUNTIME PARAMETERS SPECIFIC TO RDM ENDPOINT</h2>
<p>These OFI runtime parameters apply only to the RDM endpoint.</p>
<dl> 
<dt><i>FI_EFA_RX_WINDOW_SIZE</i></dt> 
<dd>Maximum number of MTU-sized messages that can be in flight from any single endpoint as part of long message data transfer.</dd> 
<dt><i>FI_EFA_TX_QUEUE_SIZE</i></dt> 
<dd>Depth of transmit queue opened with the NIC. This may not be set to a value greater than what the NIC supports.</dd> 
<dt><i>FI_EFA_RECVWIN_SIZE</i></dt> 
<dd>Size of out of order reorder buffer (in messages). Messages received out of this window will result in an error.</dd> 
<dt><i>FI_EFA_CQ_SIZE</i></dt> 
<dd>Size of any cq created, in number of entries.</dd> 
<dt><i>FI_EFA_MR_CACHE_ENABLE</i></dt> 
<dd>Enables using the mr cache and in-line registration instead of a bounce buffer for iov’s larger than max_memcpy_size. Defaults to true. When disabled, only uses a bounce buffer</dd> 
<dt><i>FI_EFA_MR_MAX_CACHED_COUNT</i></dt> 
<dd>Sets the maximum number of memory registrations that can be cached at any time.</dd> 
<dt><i>FI_EFA_MR_MAX_CACHED_SIZE</i></dt> 
<dd>Sets the maximum amount of memory that cached memory registrations can hold onto at any time.</dd> 
<dt><i>FI_EFA_MAX_MEMCPY_SIZE</i></dt> 
<dd>Threshold size switch between using memory copy into a pre-registered bounce buffer and memory registration on the user buffer.</dd> 
<dt><i>FI_EFA_MTU_SIZE</i></dt> 
<dd>Overrides the default MTU size of the device.</dd> 
<dt><i>FI_EFA_RX_COPY_UNEXP</i></dt> 
<dd>Enables the use of a separate pool of bounce-buffers to copy unexpected messages out of the pre-posted receive buffers.</dd> 
<dt><i>FI_EFA_RX_COPY_OOO</i></dt> 
<dd>Enables the use of a separate pool of bounce-buffers to copy out-of-order RTS packets out of the pre-posted receive buffers.</dd> 
<dt><i>FI_EFA_MAX_TIMEOUT</i></dt> 
<dd>Maximum timeout (us) for backoff to a peer after a receiver not ready error.</dd> 
<dt><i>FI_EFA_TIMEOUT_INTERVAL</i></dt> 
<dd>Time interval (us) for the base timeout to use for exponential backoff to a peer after a receiver not ready error.</dd> 
<dt><i>FI_EFA_ENABLE_SHM_TRANSFER</i></dt> 
<dd>Enable SHM provider to provide the communication across all intra-node processes. SHM transfer will be disabled in the case where ptrace protection is turned on. You can turn it off to enable shm transfer.</dd>
</dl>
<p>FI_EFA_ENABLE_SHM_TRANSFER is parsed during the fi_domain call and is related to the FI_OPT_SHARED_MEMORY_PERMITTED endpoint option. If FI_EFA_ENABLE_SHM_TRANSFER is set to true, the FI_OPT_SHARED_MEMORY_PERMITTED endpoint option overrides FI_EFA_ENABLE_SHM_TRANSFER. If FI_EFA_ENABLE_SHM_TRANSFER is set to false, but the FI_OPT_SHARED_MEMORY_PERMITTED is set to true, the FI_OPT_SHARED_MEMORY_PERMITTED setopt call will fail with -FI_EINVAL.</p>
<dl> 
<dt><i>FI_EFA_SHM_AV_SIZE</i></dt> 
<dd>Defines the maximum number of entries in SHM provider’s address vector.</dd> 
<dt><i>FI_EFA_SHM_MAX_MEDIUM_SIZE</i></dt> 
<dd>Defines the switch point between small/medium message and large message. The message larger than this switch point will be transferred with large message protocol. NOTE: This parameter is now deprecated.</dd> 
<dt><i>FI_EFA_INTER_MAX_MEDIUM_MESSAGE_SIZE</i></dt> 
<dd>The maximum size for inter EFA messages to be sent by using medium message protocol. Messages which can fit in one packet will be sent as eager message. Messages whose sizes are smaller than this value will be sent using medium message protocol. Other messages will be sent using CTS based long message protocol.</dd> 
<dt><i>FI_EFA_FORK_SAFE</i></dt> 
<dd>Enable fork() support. This may have a small performance impact and should only be set when required. Applications that require to register regions backed by huge pages and also require fork support are not supported.</dd> 
<dt><i>FI_EFA_RUNT_SIZE</i></dt> 
<dd>The maximum number of bytes that will be eagerly sent by inflight messages uses runting read message protocol (Default 307200).</dd> 
<dt><i>FI_EFA_INTER_MIN_READ_MESSAGE_SIZE</i></dt> 
<dd>The minimum message size in bytes for inter EFA read message protocol. If instance support RDMA read, messages whose size is larger than this value will be sent by read message protocol. (Default 1048576).</dd> 
<dt><i>FI_EFA_INTER_MIN_READ_WRITE_SIZE</i></dt> 
<dd>The mimimum message size for emulated inter EFA write to use read write protocol. If firmware support RDMA read, and FI_EFA_USE_DEVICE_RDMA is 1, write requests whose size is larger than this value will use the read write protocol (Default 65536). If the firmware supports RDMA write, device RDMA write will always be used.</dd> 
<dt><i>FI_EFA_USE_DEVICE_RDMA</i></dt> 
<dd>Specify whether to require or ignore RDMA features of the EFA device. - When set to 1/true/yes/on, all RDMA features of the EFA device are used. But if EFA device does not support RDMA and FI_EFA_USE_DEVICE_RDMA is set to 1/true/yes/on, user’s application is aborted and a warning message is printed. - When set to 0/false/no/off, libfabric will emulate all fi_rma operations instead of offloading them to the EFA network device. Libfabric will not use device RDMA to implement send/receive operations. - If not set, RDMA operations will occur when available based on RDMA device ID/version.</dd> 
<dt><i>FI_EFA_USE_HUGE_PAGE</i></dt> 
<dd>Specify Whether EFA provider can use huge page memory for internal buffer. Using huge page memory has a small performance advantage, but can cause system to run out of huge page memory. By default, EFA provider will use huge page unless FI_EFA_FORK_SAFE is set to 1/on/true.</dd> 
<dt><i>FI_EFA_USE_ZCPY_RX</i></dt> 
<dd>Enables the use of application’s receive buffers in place of bounce-buffers when feasible. (Default: 1). Setting this environment variable to 0 can disable this feature. Explicitly setting this variable to 1 does not guarantee this feature due to other requirements. See https://github.com/ofiwg/libfabric/blob/main/prov/efa/docs/efa_rdm_protocol_v4.md for details.</dd> 
<dt><i>FI_EFA_USE_UNSOLICITED_WRITE_RECV</i></dt> 
<dd>Use device’s unsolicited write recv functionality when it’s available. (Default: 1). Setting this environment variable to 0 can disable this feature.</dd> 
<dt><i>FI_EFA_INTERNAL_RX_REFILL_THRESHOLD</i></dt> 
<dd>The threshold that EFA provider will refill the internal rx pkt pool. (Default: 8). When the number of internal rx pkts to post is lower than this threshold, the refill will be skipped.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-fabric/">fabric</a>(7), <a href="/docs/linux/man/7-fi_provider/">fi_provider</a>(7), <a href="/docs/linux/man/3-fi_getinfo/">fi_getinfo</a>(3)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>
