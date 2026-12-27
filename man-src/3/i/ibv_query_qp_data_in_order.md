---
title: "ibv_query_qp_data_in_order(3)"
name: "ibv_query_qp_data_in_order"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_query_qp_data_in_order/"
description: "ibv_query_qp_data_in_order – check if qp data is guaranteed to be in order."
---

<p>ibv_query_qp_data_in_order – check if qp data is guaranteed to be in order.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_query_qp_data_in_order(<b>struct</b> ibv_qp *qp, <b>enum</b> ibv_wr_opcode op, uint32_t flags);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_query_qp_data_in_order()</b> Checks whether WQE data is guaranteed to be written in-order, and thus reader may poll for data instead of poll for completion. This function indicates data is written in-order within each WQE, but cannot be used to determine ordering between separate WQEs. This function describes ordering at the receiving side of the QP, not the sending side.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>qp</i></dt> 

<dd> <pre>  The local queue pair (QP) to query.
    </pre> </dd></dl>
<dl> 
<dt><i>op</i></dt> 

<dd> <pre>  The operation type to query about. Different operation types may write data in a different order.
    </pre> </dd></dl>
<p>For RDMA read operations: describes ordering of RDMA reads posted on this local QP. For RDMA write operations: describes ordering of remote RDMA writes being done into this local QP. For RDMA send operations: describes ordering of remote RDMA sends being done into this local QP. This function should not be used to determine ordering of other operation types.</p>
<dl> 
<dt><i>flags</i></dt> 
<dd>Flags are used to select a query type. Supported values:</dd>
</dl>
<p>IBV_QUERY_QP_DATA_IN_ORDER_RETURN_CAPS - Query for supported capabilities and return a capabilities vector.</p>
<p>IBV_QUERY_QP_DATA_IN_ORDER_DEVICE_ONLY - Allows querying only the RDMA device side support for data-in-order semantics without enforcing host CPU architecture restrictions. It is the responsibility of the application to ensure data-in-order semantics support for the host CPU or receiver device.</p>
<p>Passing 0 is equivalent to using IBV_QUERY_QP_DATA_IN_ORDER_RETURN_CAPS and checking for IBV_QUERY_QP_DATA_IN_ORDER_WHOLE_MSG support.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_query_qp_data_in_order()</b> Return value is determined by flags. For each capability bit, 1 is returned if the data is guaranteed to be written in-order for selected operation and type, 0 otherwise. If IBV_QUERY_QP_DATA_IN_ORDER_RETURN_CAPS flag is used, return value can consist of following capabilities:</p>
<p>IBV_QUERY_QP_DATA_IN_ORDER_WHOLE_MSG - All data is being written in order.</p>
<p>IBV_QUERY_QP_DATA_IN_ORDER_ALIGNED_128_BYTES - Each 128 bytes aligned block is being written in order.</p>
<p>If flags is 0, the function will return 1 if IBV_QUERY_QP_DATA_IN_ORDER_WHOLE_MSG is supported and 0 otherwise.</p> <h2>NOTES</h2>
<p>Return value is valid only when the data is read by the CPU and relaxed ordering MR is not the target of the transfer.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_query_qp/">ibv_query_qp</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Patrisious Haddad <a href="mailto:phaddad@nvidia.com">phaddad@nvidia.com</a></p>
<p>Yochai Cohen <a href="mailto:yochai@nvidia.com">yochai@nvidia.com</a></p>
