---
title: "fi_sockets(7)"
name: "fi_sockets"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fi_sockets/"
description: "fi_sockets – The Sockets Fabric Provider"
---

<p>fi_sockets – The Sockets Fabric Provider</p> <h2>OVERVIEW</h2>
<p>The sockets provider is being deprecated in favor of the tcp, udp, and utility providers. Further work on the sockets provider will be minimal. Most applications should instead use the tcp provider instead.</p>
<p>The sockets provider is a general purpose provider that can be used on any system that supports TCP sockets. The provider is not intended to provide performance improvements over regular TCP sockets, but rather to allow developers to write, test, and debug application code even on platforms that do not have high-performance fabric hardware. The sockets provider supports all libfabric provider requirements and interfaces.</p> <h2>SUPPORTED FEATURES</h2>
<p>The sockets provider supports all the features defined for the libfabric API. Key features include:</p>
<dl> 
<dt><i>Endpoint types</i></dt> 
<dd>The provider supports all endpoint types: <i>FI_EP_MSG</i>, <i>FI_EP_RDM</i>, and <i>FI_EP_DGRAM</i>.</dd> 
<dt><i>Endpoint capabilities</i></dt> 
<dd>The following data transfer interface is supported for a all endpoint types: <i>fi_msg</i>. Additionally, these interfaces are supported for reliable endpoints (<i>FI_EP_MSG</i> and <i>FI_EP_RDM</i>): <i>fi_tagged</i>, <i>fi_atomic</i>, and <i>fi_rma</i>.</dd> 
<dt><i>Modes</i></dt> 
<dd>The sockets provider supports all operational modes including <i>FI_CONTEXT</i> and <i>FI_MSG_PREFIX</i>.</dd> 
<dt><i>Progress</i></dt> 
<dd>Sockets provider supports both <i>FI_PROGRESS_AUTO</i> and <i>FI_PROGRESS_MANUAL</i>, with a default set to auto. When progress is set to auto, a background thread runs to ensure that progress is made for asynchronous requests.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Sockets provider attempts to emulate the entire API set, including all defined options. In order to support development on a wide range of systems, it is implemented over TCP sockets. As a result, the performance numbers are lower compared to other providers implemented over high-speed fabric, and lower than what an application might see implementing to sockets directly.</p>
<p>Does not support FI_ADDR_STR address format.</p> <h2>RUNTIME PARAMETERS</h2>
<p>The sockets provider checks for the following environment variables -</p>
<dl> 
<dt><i>FI_SOCKETS_PE_WAITTIME</i></dt> 
<dd>An integer value that specifies how many milliseconds to spin while waiting for progress in <i>FI_PROGRESS_AUTO</i> mode.</dd> 
<dt><i>FI_SOCKETS_CONN_TIMEOUT</i></dt> 
<dd>An integer value that specifies how many milliseconds to wait for one connection establishment.</dd> 
<dt><i>FI_SOCKETS_MAX_CONN_RETRY</i></dt> 
<dd>An integer value that specifies the number of socket connection retries before reporting as failure.</dd> 
<dt><i>FI_SOCKETS_DEF_CONN_MAP_SZ</i></dt> 
<dd>An integer to specify the default connection map size.</dd> 
<dt><i>FI_SOCKETS_DEF_AV_SZ</i></dt> 
<dd>An integer to specify the default address vector size.</dd> 
<dt><i>FI_SOCKETS_DEF_CQ_SZ</i></dt> 
<dd>An integer to specify the default completion queue size.</dd> 
<dt><i>FI_SOCKETS_DEF_EQ_SZ</i></dt> 
<dd>An integer to specify the default event queue size.</dd> 
<dt><i>FI_SOCKETS_DGRAM_DROP_RATE</i></dt> 
<dd>An integer value to specify the drop rate of dgram frame when endpoint is <i>FI_EP_DGRAM</i>. This is for debugging purpose only.</dd> 
<dt><i>FI_SOCKETS_PE_AFFINITY</i></dt> 
<dd>If specified, progress thread is bound to the indicated range(s) of Linux virtual processor ID(s). This option is currently not supported on OS X. The usage is - id_start[-id_end[:stride]][,].</dd> 
<dt><i>FI_SOCKETS_KEEPALIVE_ENABLE</i></dt> 
<dd>A boolean to enable the keepalive support.</dd> 
<dt><i>FI_SOCKETS_KEEPALIVE_TIME</i></dt> 
<dd>An integer to specify the idle time in seconds before sending the first keepalive probe. Only relevant if <i>FI_SOCKETS_KEEPALIVE_ENABLE</i> is enabled.</dd> 
<dt><i>FI_SOCKETS_KEEPALIVE_INTVL</i></dt> 
<dd>An integer to specify the time in seconds between individual keepalive probes. Only relevant if <i>FI_SOCKETS_KEEPALIVE_ENABLE</i> is enabled.</dd> 
<dt><i>FI_SOCKETS_KEEPALIVE_PROBES</i></dt> 
<dd>An integer to specify the maximum number of keepalive probes sent before dropping the connection. Only relevant if <i>FI_SOCKETS_KEEPALIVE_ENABLE</i> is enabled.</dd> 
<dt><i>FI_SOCKETS_IFACE</i></dt> 
<dd>The prefix or the name of the network interface (default: any)</dd>
</dl> <h2>LARGE SCALE JOBS</h2>
<p>For large scale runs one can use these environment variables to set the default parameters e.g. size of the address vector(AV), completion queue (CQ), connection map etc. that satisfies the requirement of the particular benchmark. The recommended parameters for large scale runs are <i>FI_SOCKETS_MAX_CONN_RETRY</i>, <i>FI_SOCKETS_DEF_CONN_MAP_SZ</i>, <i>FI_SOCKETS_DEF_AV_SZ</i>, <i>FI_SOCKETS_DEF_CQ_SZ</i>, <i>FI_SOCKETS_DEF_EQ_SZ</i>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-fabric/">fabric</a>(7), <a href="/docs/linux/man/7-fi_provider/">fi_provider</a>(7), fi_getinfo(3)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>
