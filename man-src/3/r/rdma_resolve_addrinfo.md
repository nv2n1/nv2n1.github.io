---
title: "rdma_resolve_addrinfo(3)"
name: "rdma_resolve_addrinfo"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_resolve_addrinfo/"
description: "RDMA_RESOLVE_ADDRINFO – Resolve RDMA addresses which supports both DNS and IB SA."
---

<p>RDMA_RESOLVE_ADDRINFO - Resolve RDMA addresses which supports both DNS and IB SA.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
int rdma_resolve_addrinfo(struct rdma_cm_id *id, const char *node, const char *service, const struct rdma_addrinfo *hints);</code></pre><h2>ARGUMENTS</h2>
<p>id RDMA identifier.</p>
<p>node Optional, name, dotted-decimal IPv4, or IPv6 hex address to resolve.</p>
<p>service The service name or port number of address.</p>
<p>hints Reference to an rdma_addrinfo structure containing hints about the type of service the caller supports.</p> <h2>DESCRIPTION</h2>
<p>This call submits an asynchronous address resolution request. The behavior is similar to rdma_getaddrinfo(), except that the operation is asynchronous, generating an event on the RDMA CM event channel that is associated with the specified rdma_cm_id when complete. The %node, %service, and %hints parameters are defined similarly to rdma_getaddrinfo().</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success. Success indicates that asynchronous address resolution was initiated. The result of the resolution, whether successful or failed, will be reported as an event on the related event channel.</p>
<p>Returns -1 on error, errno will be set to indicate the failure reason. The address resolution was not started, and no event will be generated on the event channel.</p> <h2>NOTES</h2> <dl> 
<dt><b>This call supports both DNS and IB SA resolution, depends on the hints.ai_flags:</b></dt> 

</dl> <ul> <li>RAI_DNS: Performs address resolution using DNS.</li> <li>RAI_SA: Performs address resolution using the Infiniband SA. The rdma_cm_id associated with the call must be bound to an Infiniband port, or an error will occur. The %node parameter must be null (not supported). %Service should be an IB service name or ID.</li>
</ul>
<p>These 2 flags are mutual-exclusive; If none of them is set then DNS is the default.</p>
<p>The cm event RDMA_CM_EVENT_ADDRINFO_RESOLVED (on success) or RDMA_CM_EVENT_ADDRINFO_ERROR (on failure) is generated.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_getaddrinfo/">rdma_getaddrinfo</a>(3), rdma_query_addrinfo(3)</p> <h2>AUTHOR</h2>
<p>Mark Zhang &lt;&lt;markzhang@nvidia.com&gt;&gt;</p>
