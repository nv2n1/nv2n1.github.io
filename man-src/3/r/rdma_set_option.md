---
title: "rdma_set_option(3)"
name: "rdma_set_option"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_set_option/"
description: "rdma_set_option – Set communication options for an rdma_cm_id."
---

<p>rdma_set_option – Set communication options for an rdma_cm_id.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
int rdma_set_option (struct rdma_cm_id *id, int level, int optname, void *optval, size_t optlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>RDMA identifier.</dd> 
<dt>level</dt> 
<dd>Protocol level of the option to set.</dd> 
<dt>optname</dt> 
<dd>Name of the option, relative to the level, to set.</dd> 
<dt>optval</dt> 
<dd>Reference to the option data. The data is dependent on the level and optname.</dd> 
<dt>optlen</dt> 
<dd>The size of the %optval buffer.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets communication options for an rdma_cm_id. This call is used to override the default system settings.</p>
<dl> 
<dt>optname can be one of</dt> 
 
<dt>RDMA_OPTION_ID_TOS</dt> 
<dd>Specify the quality of service provided by a connection. The expected optlen is size of uint8_t.</dd> 
<dt>RDMA_OPTION_ID_REUSEADDR</dt> 
<dd>Bound the rdma_cm_id to a reuseable address. This will allow other users to bind to that same address. The expected optlen is size of int.</dd> 
<dt>RDMA_OPTION_ID_AFONLY</dt> 
<dd>Set IPV6_V6ONLY socket. The expected optlen is size of int.</dd> 
<dt>RDMA_OPTION_IB_PATH</dt> 
<dd>Set IB path record data. The expected optlen is size of struct ibv_path_data[].</dd> 
<dt>RDMA_OPTION_ID_ACK_TIMEOUT</dt> 
<dd>Set QP ACK timeout. The value calculated according to the formula 4.096 * 2^(ack_timeout) usec.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>Option details may be found in the relevant header files.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_create_id/">rdma_create_id</a>(3)</p>
