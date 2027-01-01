---
title: "fi_rxm(7)"
name: "fi_rxm"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fi_rxm/"
description: "fi_rxm – The RxM (RDM over MSG) Utility Provider"
---

<p>fi_rxm – The RxM (RDM over MSG) Utility Provider</p> <h2>OVERVIEW</h2>
<p>The RxM provider (ofi_rxm) is an utility provider that supports FI_EP_RDM type endpoint emulated over FI_EP_MSG type endpoint(s) of an underlying core provider. FI_EP_RDM endpoints have a reliable datagram interface and RxM emulates this by hiding the connection management of underlying FI_EP_MSG endpoints from the user. Additionally, RxM can hide memory registration requirement from a core provider like verbs if the apps don’t support it.</p> <h2>REQUIREMENTS</h2> <h3>Requirements for core provider</h3>
<p>RxM provider requires the core provider to support the following features:</p>
<dl> 
<dt>•</dt> 
<dd>MSG endpoints (FI_EP_MSG)</dd> 
<dt>•</dt> 
<dd>RMA read/write (FI_RMA) - Used for implementing rendezvous protocol for large messages.</dd> 
<dt>•</dt> 
<dd>FI_OPT_CM_DATA_SIZE of at least 24 bytes.</dd>
</dl> <h3>Requirements for applications</h3>
<p>Since RxM emulates RDM endpoints by hiding connection management and connections are established only on-demand (when app tries to send data), the first several data transfer calls would return EAGAIN. Applications should be aware of this and retry until the operation succeeds.</p>
<p>If an application has chosen manual progress for data progress, it should also read the CQ so that the connection establishment progresses. Not doing so would result in a stall. See also the ERRORS section in <a href="/docs/linux/man/3-fi_msg/">fi_msg</a>(3).</p> <h2>SUPPORTED FEATURES</h2>
<p>The RxM provider currently supports <i>FI_MSG</i>, <i>FI_TAGGED</i>, <i>FI_RMA</i> and <i>FI_ATOMIC</i> capabilities.</p>
<dl> 
<dt><i>Endpoint types</i></dt> 
<dd>The provider supports only <i>FI_EP_RDM</i>.</dd> 
<dt><i>Endpoint capabilities</i></dt> 
<dd>The following data transfer interface is supported: <i>FI_MSG</i>, <i>FI_TAGGED</i>, <i>FI_RMA</i>, <i>FI_ATOMIC</i>.</dd> 
<dt><i>Progress</i></dt> 
<dd>The RxM provider supports both <i>FI_PROGRESS_MANUAL</i> and <i>FI_PROGRESS_AUTO</i>. Manual progress in general has better connection scale-up and lower CPU utilization since there’s no separate auto-progress thread.</dd> 
<dt><i>Addressing Formats</i></dt> 
<dd>FI_SOCKADDR, FI_SOCKADDR_IN</dd> 
<dt><i>Memory Region</i></dt> 
<dd>FI_MR_VIRT_ADDR, FI_MR_ALLOCATED, FI_MR_PROV_KEY MR mode bits would be required from the app in case the core provider requires it.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>When using RxM provider, some limitations from the underlying MSG provider could also show up. Please refer to the corresponding MSG provider man pages to find about those limitations.</p> <h3>Unsupported features</h3>
<p>RxM provider does not support the following features:</p>
<dl> 
<dt>•</dt> 
<dd>op_flags: FI_FENCE.</dd> 
<dt>•</dt> 
<dd>Scalable endpoints</dd> 
<dt>•</dt> 
<dd>Shared contexts</dd> 
<dt>•</dt> 
<dd>FABRIC_DIRECT</dd> 
<dt>•</dt> 
<dd>FI_MR_SCALABLE</dd> 
<dt>•</dt> 
<dd>Authorization keys</dd> 
<dt>•</dt> 
<dd>Application error data buffers</dd> 
<dt>•</dt> 
<dd>Multicast</dd> 
<dt>•</dt> 
<dd>FI_SYNC_ERR</dd> 
<dt>•</dt> 
<dd>Reporting unknown source addr data as part of completions</dd> 
<dt>•</dt> 
<dd>Triggered operations</dd>
</dl> <h3>Progress limitations</h3>
<p>When sending large messages, an app doing an sread or waiting on the CQ file descriptor may not get a completion when reading the CQ after being woken up from the wait. The app has to do sread or wait on the file descriptor again. This is needed because RxM uses a rendezvous protocol for large message sends. An app would get woken up from waiting on CQ fd when rendezvous protocol request completes but it would have to wait again to get an ACK from the receiver indicating completion of large message transfer by remote RMA read.</p> <h3>FI_ATOMIC limitations</h3>
<p>The FI_ATOMIC capability will only be listed in the fi_info if the fi_info hints parameter specifies FI_ATOMIC. If FI_ATOMIC is requested, message order FI_ORDER_RAR, FI_ORDER_RAW, FI_ORDER_WAR, FI_ORDER_WAW, FI_ORDER_SAR, and FI_ORDER_SAW can not be supported.</p> <h3>Miscellaneous limitations</h3>
<dl> 
<dt>•</dt> 
<dd>RxM protocol peers should have same endian-ness otherwise connections won’t successfully complete. This enables better performance at run-time as byte order translations are avoided.</dd>
</dl> <h2>RUNTIME PARAMETERS</h2>
<p>The ofi_rxm provider checks for the following environment variables.</p>
<dl> 
<dt><i>FI_OFI_RXM_BUFFER_SIZE</i></dt> 
<dd>Defines the transmit buffer size / inject size. Messages of size less than or equal to this would be transmitted via an eager protocol and messages greater in size would be transmitted via a rendezvous or SAR (Segmentation And Reassembly) protocol. Transmit data would be copied up to this size (default: ~16k).</dd> 
<dt><i>FI_OFI_RXM_COMP_PER_PROGRESS</i></dt> 
<dd>Defines the maximum number of MSG provider CQ entries (default: 1) that would be read per progress (RxM CQ read).</dd> 
<dt><i>FI_OFI_RXM_ENABLE_DYN_RBUF</i></dt> 
<dd>Enables support for dynamic receive buffering, if available by the message endpoint provider. This feature allows direct placement of received message data into application buffers, bypassing RxM bounce buffers. This feature targets providers that provide internal network buffering, such as the tcp provider. (default: false)</dd> 
<dt><i>FI_OFI_RXM_SAR_LIMIT</i></dt> 
<dd>Set this environment variable to control the RxM SAR (Segmentation And Reassembly) protocol. Messages of size greater than this (default: 128 Kb) would be transmitted via rendezvous protocol.</dd> 
<dt><i>FI_OFI_RXM_USE_SRX</i></dt> 
<dd>Set this to 1 to use shared receive context from MSG provider, or 0 to disable using shared receive context. Shared receive contexts reduce overall memory usage, but may increase in message latency. If not set, verbs will not use shared receive contexts by default, but the tcp provider will.</dd> 
<dt><i>FI_OFI_RXM_TX_SIZE</i></dt> 
<dd>Defines default TX context size (default: 1024)</dd> 
<dt><i>FI_OFI_RXM_RX_SIZE</i></dt> 
<dd>Defines default RX context size (default: 1024)</dd> 
<dt><i>FI_OFI_RXM_MSG_TX_SIZE</i></dt> 
<dd>Defines FI_EP_MSG TX size that would be requested (default: 128).</dd> 
<dt><i>FI_OFI_RXM_MSG_RX_SIZE</i></dt> 
<dd>Defines FI_EP_MSG RX size that would be requested (default: 128).</dd> 
<dt><i>FI_UNIVERSE_SIZE</i></dt> 
<dd>Defines the expected number of ranks / peers an endpoint would communicate with (default: 256).</dd> 
<dt><i>FI_OFI_RXM_CM_PROGRESS_INTERVAL</i></dt> 
<dd>Defines the duration of time in microseconds between calls to RxM CM progression functions when using manual progress. Higher values may provide less noise for calls to fi_cq read functions, but may increase connection setup time (default: 10000)</dd> 
<dt><i>FI_OFI_RXM_CQ_EQ_FAIRNESS</i></dt> 
<dd>Defines the maximum number of message provider CQ entries that can be consecutively read across progress calls without checking to see if the CM progress interval has been reached (default: 128)</dd> 
<dt><i>FI_OFI_RXM_DETECT_HMEM_IFACE</i></dt> 
<dd>Set this to 1 to allow automatic detection of HMEM iface of user buffers when such information is not supplied. This feature allows such buffers be copied or registered (e.g. in Rendezvous) internally by RxM. Note that no extra memory registration is performed with this option. (default: false)</dd>
</dl> <h2>Tuning</h2> <h3>Bandwidth</h3>
<p>To optimize for bandwidth, ensure you use higher values than default for FI_OFI_RXM_TX_SIZE, FI_OFI_RXM_RX_SIZE, FI_OFI_RXM_MSG_TX_SIZE, FI_OFI_RXM_MSG_RX_SIZE subject to memory limits of the system and the tx and rx sizes supported by the MSG provider.</p>
<p>FI_OFI_RXM_SAR_LIMIT is another knob that can be experimented with to optimze for bandwidth.</p> <h3>Memory</h3>
<p>To conserve memory, ensure FI_UNIVERSE_SIZE set to what is required. Similarly check that FI_OFI_RXM_TX_SIZE, FI_OFI_RXM_RX_SIZE, FI_OFI_RXM_MSG_TX_SIZE and FI_OFI_RXM_MSG_RX_SIZE env variables are set to only required values.</p> <h2>NOTES</h2>
<p>The data transfer API may return -FI_EAGAIN during on-demand connection setup of the core provider FI_MSG_EP. See <a href="/docs/linux/man/3-fi_msg/">fi_msg</a>(3) for a detailed description of handling FI_EAGAIN.</p> <h2>Troubleshooting / Known issues</h2>
<p>If an RxM endpoint is expected to communicate with more peers than the default value of FI_UNIVERSE_SIZE (256) CQ overruns can happen. To avoid this set a higher value for FI_UNIVERSE_SIZE. CQ overrun can make a MSG endpoint unusable.</p>
<p>At higher # of ranks, there may be connection errors due to a node running out of memory. The workaround is to use shared receive contexts for the MSG provider (FI_OFI_RXM_USE_SRX=1) or reduce eager message size (FI_OFI_RXM_BUFFER_SIZE) and MSG provider TX/RX queue sizes (FI_OFI_RXM_MSG_TX_SIZE / FI_OFI_RXM_MSG_RX_SIZE).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-fabric/">fabric</a>(7), <a href="/docs/linux/man/7-fi_provider/">fi_provider</a>(7), <a href="/docs/linux/man/3-fi_getinfo/">fi_getinfo</a>(3)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>
