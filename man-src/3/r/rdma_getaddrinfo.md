---
title: "rdma_getaddrinfo(3)"
name: "rdma_getaddrinfo"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_getaddrinfo/"
description: "rdma_getaddrinfo – Provides transport independent address translation."
---

<p>rdma_getaddrinfo – Provides transport independent address translation.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
int rdma_getaddrinfo (const char *node, const char *service, const struct rdma_addrinfo *hints, struct rdma_addrinfo **res);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>node</dt> 
<dd>Optional, name, dotted-decimal IPv4, or IPv6 hex address to resolve.</dd> 
<dt>service</dt> 
<dd>Service name or port number of address.</dd> 
<dt>hints</dt> 
<dd>Reference to an rdma_addrinfo structure containing hints about the type of service the caller supports.</dd> 
<dt>res</dt> 
<dd>A pointer to a linked list of rdma_addrinfo structures containing response information.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Resolves the destination node and service address and returns information needed to establish communication. Provides the RDMA functional equivalent to getaddrinfo.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error (errno will be set to indicate the failure reason), or one of the following nonzero error codes:</p>
<dl> 
<dt>EAI_ADDRFAMILY</dt> 
<dd>The specified network host does not have any network addresses in the requested address family.</dd> 
<dt>EAI_AGAIN</dt> 
<dd>The name server returned a temporary failure indication. Try again later.</dd> 
<dt>EAI_BADFLAGS</dt> 
<dd>hints.ai_flags contains invalid flags.</dd> 
<dt>EAI_FAIL</dt> 
<dd>The name server returned a permanent failure indication.</dd> 
<dt>EAI_FAMILY</dt> 
<dd>The requested address family is not supported.</dd> 
<dt>EAI_MEMORY</dt> 
<dd>Out of memory.</dd> 
<dt>EAI_NODATA</dt> 
<dd>The specified network host exists, but does not have any network addresses defined.</dd> 
<dt>EAI_NONAME</dt> 
<dd>The node or service is not known; or both node and service are NULL.</dd> 
<dt>EAI_SERVICE</dt> 
<dd>The requested service is not available for the requested QP type. It may be available through another QP type.</dd> 
<dt>EAI_QPTYPE</dt> 
<dd>The requested socket type is not supported. This could occur, for example, if hints.ai_qptype and hints.ai_port_space are inconsistent (e.g., IBV_QPT_UD and RDMA_PS_TCP, respectively).</dd> 
<dt>EAI_SYSTEM</dt> 
<dd>Other system error, check errno for details. The gai_strerror() function translates these error codes to a human readable string, suitable for error reporting.</dd>
</dl> <h2>NOTES</h2>
<p>Either node, service, or hints must be provided. If hints are provided, the operation will be controlled by hints.ai_flags. If RAI_PASSIVE is specified, the call will resolve address information for use on the passive side of a connection. If node is provided, rdma_getaddrinfo will attempt to resolve the RDMA address, route, and connection data to the given node. The hints parameter, if provided, may be used to control the resulting output as indicated below. If node is not given, rdma_getaddrinfo will attempt to resolve the RDMA addressing information based on the hints.ai_src_addr, hints.ai_dst_addr, or hints.ai_route.</p> <h2>rdma_addrinfo</h2>
<dl> 
<dt>ai_flags</dt> 
<dd>Hint flags that control the operation. Supported flags are:</dd> 
<dt>RAI_PASSIVE</dt> 
<dd>Indicates that the results will be used on the passive/listening side of a connection.</dd> 
<dt>RAI_NUMERICHOST</dt> 
<dd>If specified, then the node parameter, if provided, must be a numerical network address. This flag suppresses any lengthy address resolution.</dd> 
<dt>RAI_NOROUTE</dt> 
<dd>If set, this flag suppresses any lengthy route resolution.</dd> 
<dt>RAI_FAMILY</dt> 
<dd>If set, the ai_family setting should be used as an input hint for interpretting the node parameter.</dd> 
<dt>RAI_DNS</dt> 
<dd>Indicates that address resolution should use DNS to map the node and service names to addresses. Flag is mutually exclusive with RAI_SA. DNS resolution is the default option.</dd> 
<dt>RAI_SA</dt> 
<dd>Indicates that address resolution should query the Infiniband SA to map node and service names to addresses. Flag is mutually exclusive with RAI_DNS. SA resolution only applies to Infiniband ports. Non-Infiniband ports will be skipped.</dd> 
<dt>ai_family</dt> 
<dd>Address family for the source and destination address. Supported families are: AF_INET, AF_INET6, and AF_IB.</dd> 
<dt>ai_qp_type</dt> 
<dd>Indicates the type of RDMA QP used for communication. Supported types are: IBV_QPT_UD (unreliable datagram) and IBV_QPT_RC (reliable connected).</dd> 
<dt>ai_port_space</dt> 
<dd>RDMA port space in use. Supported values are: RDMA_PS_UDP, RDMA_PS_TCP, and RDMA_PS_IB.</dd> 
<dt>ai_src_len</dt> 
<dd>The length of the source address referenced by ai_src_addr. This will be 0 if an appropriate source address could not be discovered for a given destination.</dd> 
<dt>ai_dst_len</dt> 
<dd>The length of the destination address referenced by ai_dst_addr. This will be 0 if the RAI_PASSIVE flag was specified as part of the hints.</dd> 
<dt>ai_src_addr</dt> 
<dd>If provided, the address for the local RDMA device.</dd> 
<dt>ai_dst_addr</dt> 
<dd>If provided, the address for the destination RDMA device.</dd> 
<dt>ai_src_canonname</dt> 
<dd>The canonical for the source.</dd> 
<dt>ai_dst_canonname</dt> 
<dd>The canonical for the destination.</dd> 
<dt>ai_route_len</dt> 
<dd>Size of the routing information buffer referenced by ai_route. This will be 0 if the underlying transport does not require routing data, or none could be resolved.</dd> 
<dt>ai_route</dt> 
<dd>Routing information for RDMA transports that require routing data as part of connection establishment. The format of the routing data depends on the underlying transport. If Infiniband transports are used, ai_route will reference an array of struct ibv_path_data on output, if routing data is available. Routing paths may be restricted by setting desired routing data fields on input to rdma_getaddrinfo. For Infiniband, hints.ai_route may reference an array of struct ibv_path_record or struct ibv_path_data on input.</dd> 
<dt>ai_connect_len</dt> 
<dd>Size of connection information referenced by ai_connect. This will be 0 if the underlying transport does not require additional connection information.</dd> 
<dt>ai_connect</dt> 
<dd>Data exchanged as part of the connection establishment process. If provided, ai_connect data must be transferred as private data, with any user supplied private data following it.</dd> 
<dt>ai_next</dt> 
<dd>Pointer to the next rdma_addrinfo structure in the list. Will be NULL if no more structures exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_create_id/">rdma_create_id</a>(3), <a href="/docs/linux/man/3-rdma_resolve_route/">rdma_resolve_route</a>(3), <a href="/docs/linux/man/3-rdma_connect/">rdma_connect</a>(3), <a href="/docs/linux/man/3-rdma_create_qp/">rdma_create_qp</a>(3), <a href="/docs/linux/man/3-rdma_bind_addr/">rdma_bind_addr</a>(3), <a href="/docs/linux/man/3-rdma_create_ep/">rdma_create_ep</a>(3), rdma_freeaddrinfo(3), rdma_resolve_addrinfo(3),rdma_query_addrinfo(3)</p>
