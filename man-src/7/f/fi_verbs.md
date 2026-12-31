---
title: "fi_verbs(7)"
name: "fi_verbs"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fi_verbs/"
description: "fi_verbs – The Verbs Fabric Provider"
---

<p>fi_verbs – The Verbs Fabric Provider</p> <h2>OVERVIEW</h2>
<p>The verbs provider enables applications using OFI to be run over any verbs hardware (Infiniband, iWarp, etc). It uses the Linux Verbs API for network transport and provides a translation of OFI calls to appropriate verbs API calls. It uses librdmacm for communication management and libibverbs for other control and data transfer operations.</p> <h2>REQUIREMENTS</h2>
<p>To successfully build and install verbs provider as part of libfabric, it needs the following packages: * libibverbs * libibverbs-devel * librdmacm * librdmacm-devel</p>
<p>You may also want to look into any OS specific instructions for enabling RDMA. e.g. RHEL has instructions on their documentation for enabling RDMA.</p>
<p>The IPoIB interface should be configured with a valid IP address. This is a requirement from librdmacm.</p> <h2>SUPPORTED FEATURES</h2>
<p>The verbs provider supports a subset of OFI features.</p> <h3>Endpoint types</h3>
<p>FI_EP_MSG, FI_EP_DGRAM (beta), FI_EP_RDM.</p>
<p>FI_EP_RDM is supported via OFI RxM and RxD utility providers which are layered on top of verbs. To the app, the provider name string would appear as “verbs;ofi_rxm” or “verbs;ofi_rxd”. Please refer the man pages for RxM (fi_rxm.7) and RxD (fi_rxd.7) to know about the capabilities and limitations for the FI_EP_RDM endpoint.</p> <h3>Endpoint capabilities and features</h3> <h3>MSG endpoints</h3>
<p>FI_MSG, FI_RMA, FI_ATOMIC and shared receive contexts.</p> <h3>DGRAM endpoints</h3>
<p>FI_MSG</p> <h3>Modes</h3>
<p>Verbs provider requires applications to support the following modes:</p> <h3>FI_EP_MSG endpoint type</h3>
<dl> 
<dt>•</dt> 
<dd>FI_MR_LOCAL mr mode.</dd> 
<dt>•</dt> 
<dd>FI_RX_CQ_DATA for applications that want to use RMA. Applications must take responsibility of posting receives for any incoming CQ data.</dd>
</dl> <h3>Addressing Formats</h3>
<p>Supported addressing formats include * MSG and RDM (internal - deprecated) EPs support: FI_SOCKADDR, FI_SOCKADDR_IN, FI_SOCKADDR_IN6, FI_SOCKADDR_IB * DGRAM supports: FI_ADDR_IB_UD</p> <h3>Progress</h3>
<p>Verbs provider supports FI_PROGRESS_AUTO: Asynchronous operations make forward progress automatically.</p> <h3>Operation flags</h3>
<p>Verbs provider supports FI_INJECT, FI_COMPLETION, FI_REMOTE_CQ_DATA, FI_TRANSMIT_COMPLETE.</p> <h3>Msg Ordering</h3>
<p>Verbs provider support the following message ordering:</p>
<dl> 
<dt>•</dt> 
<dd>Read after Read</dd> 
<dt>•</dt> 
<dd>Read after Write</dd> 
<dt>•</dt> 
<dd>Read after Send</dd> 
<dt>•</dt> 
<dd>Write after Write</dd> 
<dt>•</dt> 
<dd>Write after Send</dd> 
<dt>•</dt> 
<dd>Send after Write</dd> 
<dt>•</dt> 
<dd>Send after Send</dd>
</dl> <h3>Fork</h3>
<p>Verbs provider does not provide fork safety by default. Fork safety can be requested by setting IBV_FORK_SAFE, or RDMAV_FORK_SAFE. If the system configuration supports the use of huge pages, it is recommended to set RDMAV_HUGEPAGES_SAFE. See <a href="/docs/linux/man/3-ibv_fork_init/">ibv_fork_init</a>(3) for additional details.</p> <h3>Memory Registration Cache</h3>
<p>The verbs provider uses the common memory registration cache functionality that’s part of libfabric utility code. This speeds up memory registration calls from applications by caching registrations of frequently used memory regions. Please refer to fi_mr(3): Memory Registration Cache section for more details.</p> <h2>LIMITATIONS</h2> <h3>Memory Regions</h3>
<p>Only FI_MR_BASIC mode is supported. Adding regions via s/g list is supported only up to a s/g list size of 1. No support for binding memory regions to a counter.</p> <h3>Wait objects</h3>
<p>Only FI_WAIT_FD wait object is supported only for FI_EP_MSG endpoint type. Wait sets are not supported.</p> <h3>Resource Management</h3>
<p>Application has to make sure CQs are not overrun as this cannot be detected by the provider.</p> <h3>Unsupported Features</h3>
<p>The following features are not supported in verbs provider:</p> <h3>Unsupported Capabilities</h3>
<p>FI_NAMED_RX_CTX, FI_DIRECTED_RECV, FI_TRIGGER, FI_RMA_EVENT</p> <h3>Other unsupported features</h3>
<p>Scalable endpoints, FABRIC_DIRECT</p> <h3>Unsupported features specific to MSG endpoints</h3>
<dl> 
<dt>•</dt> 
<dd>Counters, FI_SOURCE, FI_TAGGED, FI_PEEK, FI_CLAIM, fi_cancel, fi_ep_alias, shared TX context, cq_readfrom operations.</dd> 
<dt>•</dt> 
<dd>Completion flags are not reported if a request posted to an endpoint completes in error.</dd>
</dl> <h3>Fork</h3>
<p>The support for fork in the provider has the following limitations:</p>
<dl> 
<dt>•</dt> 
<dd>Fabric resources like endpoint, CQ, EQ, etc. should not be used in the forked process.</dd> 
<dt>•</dt> 
<dd>The memory registered using fi_mr_reg has to be page aligned since ibv_reg_mr marks the entire page that a memory region belongs to as not to be re-mapped when the process is forked (MADV_DONTFORK).</dd>
</dl> <h3>XRC Transport</h3>
<p>The XRC transport is intended to be used when layered with the RXM provider and requires the use of shared receive contexts. See fi_rxm(7). To enable XRC, the following environment variables must usually be set: FI_VERBS_PREFER_XRC and FI_OFI_RXM_USE_SRX.</p> <h2>RUNTIME PARAMETERS</h2>
<p>The verbs provider checks for the following environment variables.</p> <h3>Common variables:</h3>
<dl> 
<dt><i>FI_VERBS_TX_SIZE</i></dt> 
<dd>Default maximum tx context size (default: 384)</dd> 
<dt><i>FI_VERBS_RX_SIZE</i></dt> 
<dd>Default maximum rx context size (default: 384)</dd> 
<dt><i>FI_VERBS_TX_IOV_LIMIT</i></dt> 
<dd>Default maximum tx iov_limit (default: 4). Note: RDM (internal - deprecated) EP type supports only 1</dd> 
<dt><i>FI_VERBS_RX_IOV_LIMIT</i></dt> 
<dd>Default maximum rx iov_limit (default: 4). Note: RDM (internal - deprecated) EP type supports only 1</dd> 
<dt><i>FI_VERBS_INLINE_SIZE</i></dt> 
<dd>Maximum inline size for the verbs device. Actual inline size returned may be different depending on device capability. This value will be returned by fi_info as the inject size for the application to use. Set to 0 for the maximum device inline size to be used. (default: 256).</dd> 
<dt><i>FI_VERBS_MIN_RNR_TIMER</i></dt> 
<dd>Set min_rnr_timer QP attribute (0 - 31) (default: 12)</dd> 
<dt><i>FI_VERBS_CQREAD_BUNCH_SIZE</i></dt> 
<dd>The number of entries to be read from the verbs completion queue at a time (default: 8).</dd> 
<dt><i>FI_VERBS_PREFER_XRC</i></dt> 
<dd>Prioritize XRC transport fi_info before RC transport fi_info (default: 0, RC fi_info will be before XRC fi_info)</dd> 
<dt><i>FI_VERBS_GID_IDX</i></dt> 
<dd>The GID index to use (default: 0)</dd> 
<dt><i>FI_VERBS_DEVICE_NAME</i></dt> 
<dd>Specify a specific verbs device to use by name</dd> 
<dt><i>FI_VERBS_USE_DMABUF</i></dt> 
<dd>If supported, try to use ibv_reg_dmabuf_mr first to register dmabuf-based buffers. Set it to “no” to always use ibv_reg_mr which can be helpful for testing the functionality of the dmabuf_peer_mem hooking provider and the corresponding kernel driver. (default: yes)</dd>
</dl> <h3>Variables specific to MSG endpoints</h3>
<dl> 
<dt><i>FI_VERBS_IFACE</i></dt> 
<dd>The prefix or the full name of the network interface associated with the verbs device (default: ib)</dd>
</dl> <h3>Variables specific to DGRAM endpoints</h3>
<dl> 
<dt><i>FI_VERBS_DGRAM_USE_NAME_SERVER</i></dt> 
<dd>The option that enables/disables OFI Name Server thread. The NS thread is used to resolve IP-addresses to provider specific addresses (default: 1, if “OMPI_COMM_WORLD_RANK” and “PMI_RANK” environment variables aren’t defined)</dd> 
<dt><i>FI_VERBS_NAME_SERVER_PORT</i></dt> 
<dd>The port on which Name Server thread listens incoming connections and requests (default: 5678)</dd>
</dl> <h3>Environment variables notes</h3>
<p>The fi_info utility would give the up-to-date information on environment variables: fi_info -p verbs -e</p> <h2>Troubleshooting / Known issues</h2> <h3>fi_getinfo returns -FI_ENODATA</h3>
<dl> 
<dt>•</dt> 
<dd>Set FI_LOG_LEVEL=info or FI_LOG_LEVEL=debug (if debug build of libfabric is available) and check if there any errors because of incorrect input parameters to fi_getinfo.</dd> 
<dt>•</dt> 
<dd>Check if “fi_info -p verbs” is successful. If that fails the following checklist may help in ensuring that the RDMA verbs stack is functional:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>If libfabric was compiled, check if verbs provider was built. Building verbs provider would be skipped if its dependencies (listed in requirements) aren’t available on the system.</dd> 
<dt>•</dt> 
<dd>Verify verbs device is functional:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Does ibv_rc_pingpong (available in libibverbs) test work?</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Does ibv_devinfo (available in libibverbs) show the device with PORT_ACTIVE status?</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Check if Subnet Manager (SM) is running on the switch or on one of the nodes in the cluster.</dd> 
<dt>•</dt> 
<dd>Is the cable connected?</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Verify librdmacm is functional:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Does ucmatose test (available in librdmacm) work?</dd> 
<dt>•</dt> 
<dd>Is the IPoIB interface (e.g. ib0) up and configured with a valid IP address?</dd>
</dl> <h3>Other issues</h3>
<p>When running an app over verbs provider with Valgrind, there may be reports of memory leak in functions from dependent libraries (e.g. libibverbs, librdmacm). These leaks are safe to ignore.</p>
<p>The provider protects CQ overruns that may happen because more TX operations were posted to endpoints than CQ size. On the receive side, it isn’t expected to overrun the CQ. In case it happens the application developer should take care not to post excess receives without draining the CQ. CQ overruns can make the MSG endpoints unusable.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-fabric/">fabric</a>(7), <a href="/docs/linux/man/7-fi_provider/">fi_provider</a>(7),</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>
