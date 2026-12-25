---

title: "ibv_destroy_counters(3)"
name: "ibv_destroy_counters"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_destroy_counters/"
description: "ibv_create_counters, ibv_destroy_counters – Create or destroy a counters handle"
---

<p><b>ibv_create_counters</b>, <b>ibv_destroy_counters</b> - Create or destroy a counters handle</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
<b>struct</b> ibv_counters *
ibv_create_counters(<b>struct</b> ibv_context *context,
                    <b>struct</b> ibv_counters_init_attr *init_attr);
int ibv_destroy_counters(<b>struct</b> ibv_counters *counters);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_create_counters</b>() creates a new counters handle for the RDMA device context.</p>
<p>An ibv_counters handle can be attached to a verbs resource (e.g.: QP, WQ, Flow) statically when these are created.</p>
<p>For example attach an ibv_counters statically to a Flow (struct ibv_flow) during creation of a new Flow by calling <b>ibv_create_flow()</b>.</p>
<p>Counters are cleared upon creation and values will be monotonically increasing.</p>
<p><b>ibv_destroy_counters</b>() releases the counters handle, user should detach the counters object before destroying it.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>RDMA device context to create the counters on.</dd> 
<dt><i>init_attr</i></dt> 
<dd>Is an ibv_counters_init_attr struct, as defined in verbs.h.</dd>
</dl> <h3><i>init_attr</i> Argument</h3>
<dl> 
 
<dd> <pre><b>struct</b> ibv_counters_init_attr {
    int comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>comp_mask</i></dt> 
<dd>Bitmask specifying what fields in the structure are valid.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_create_counters</b>() returns a pointer to the allocated ibv_counters object, or NULL if the request fails (and sets errno to indicate the failure reason)</p>
<p><b>ibv_destroy_counters</b>() returns 0 on success, or the value of errno on failure (which indicates the failure reason)</p> <h2>ERRORS</h2>
<dl> 
<dt>EOPNOTSUPP</dt> 
<dd><b>ibv_create_counters</b>() is not currently supported on this device (ENOSYS may sometimes be returned by old versions of libibverbs).</dd> 
<dt>ENOMEM</dt> 
<dd><b>ibv_create_counters</b>() could not create ibv_counters object, not enough memory</dd> 
<dt>EINVAL</dt> 
<dd>invalid parameter supplied <b>ibv_destroy_counters</b>()</dd>
</dl> <h2>EXAMPLE</h2>
<p>An example of use of ibv_counters is shown in <b>ibv_read_counters</b></p> <h2>SEE ALSO</h2>
<p><b>ibv_attach_counters_point_flow</b>, <b>ibv_read_counters</b>, <b>ibv_create_flow</b></p> <h2>AUTHORS</h2>
<p>Raed Salem <a href="mailto:raeds@mellanox.com">raeds@mellanox.com</a></p>
<p>Alex Rosenbaum <a href="mailto:alexr@mellanox.com">alexr@mellanox.com</a></p>
