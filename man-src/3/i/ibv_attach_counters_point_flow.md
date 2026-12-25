---

title: "ibv_attach_counters_point_flow(3)"
name: "ibv_attach_counters_point_flow"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_attach_counters_point_flow/"
description: "ibv_attach_counters_point_flow – attach individual counter definition to a flow object"
---

<p><b>ibv_attach_counters_point_flow</b> - attach individual counter definition to a flow object</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_attach_counters_point_flow(<b>struct</b> ibv_counters *counters,
                                   <b>struct</b> ibv_counter_attach_attr *counter_attach_attr,
                                   <b>struct</b> ibv_flow *flow);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Attach counters point are a family of APIs to attach individual counter description definition to a verb object at a specific index location.</p>
<p>Counters object will start collecting values after it is bound to the verb object resource.</p>
<p>A static attach can be created when NULL is provided instead of the reference to the verbs object (e.g.: in case of flow providing NULL instead of <i>flow</i>). In this case, this counters object will only start collecting values after it is bound to the verbs resource, for flow this is when referencing the counters handle when creating a flow with <b>ibv_create_flow</b>().</p>
<p>Once an ibv_counters is bound statically to a verbs resource, no additional attach is allowed till the counter object is not bound to any verb object.</p>
<p>The argument counter_desc specifies which counter value should be collected. It is defined in verbs.h as one of the enum ibv_counter_description options.</p>
<p>Supported capabilities of specific counter_desc values per verbs object can be tested by checking the return value for success or ENOTSUP errno.</p>
<p>Attaching a counters handle to multiple objects of the same type will accumulate the values into a single index. e.g.: creating several ibv_flow(s) with the same ibv_counters handle will collect the values from all relevant flows into the relevant index location when reading the values from <b>ibv_read_counters</b>(), setting the index more than once with different or same counter_desc will aggregate the values from all relevant counters into the relevant index location.</p>
<p>The runtime values of counters can be read from the hardware by calling <b>ibv_read_counters</b>().</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>counters</i></dt> 
<dd>Existing counters to attach new counter point on.</dd> 
<dt><i>counter_attach_attr</i></dt> 
<dd>An ibv_counter_attach_attr struct, as defined in verbs.h.</dd> 
<dt><i>flow</i></dt> 
<dd>Existing flow to attach a new counters point on (in static mode it must be NULL).</dd>
</dl> <h3><i>counter_attach_attr</i> Argument</h3>
<dl> 
 
<dd> <pre><b>struct</b> ibv_counter_attach_attr {
    <b>enum</b> ibv_counter_description counter_desc;
    uint32_t index;
    uint32_t comp_mask;
};
    </pre> </dd>
</dl> <h3><i>counter_desc</i> Argument</h3>
<dl> 
 
<dd> <pre><b>enum</b> ibv_counter_description {
    IBV_COUNTER_PACKETS,
    IBV_COUNTER_BYTES,
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>index</i></dt> 
<dd>Desired location of the specific counter at the counters object.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Bitmask specifying what fields in the structure are valid.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_attach_counters_point_flow</b>() returns 0 on success, or the value of errno on failure (which indicates the failure reason)</p> <h2>ERRORS</h2>
<dl> 
<dt>EINVAL</dt> 
<dd>invalid argument(s) passed</dd> 
<dt>ENOTSUP</dt> 
<dd><i>counter_desc</i> is not supported on the requested object</dd> 
<dt>EBUSY</dt> 
<dd>the counter object is already bound to a flow, additional attach calls is not allowed (valid for static attach only)</dd> 
<dt>ENOMEM</dt> 
<dd>not enough memory</dd>
</dl> <h2>NOTES</h2>
<p>Counter values in each index location are cleared upon creation when calling <b>ibv_create_counters</b>(). Attaching counters points will only increase these values accordingly.</p> <h2>EXAMPLE</h2>
<p>An example of use of <b>ibv_attach_counters_point_flow</b>() is shown in <b>ibv_read_counters</b></p> <h2>SEE ALSO</h2>
<p><b>ibv_create_counters</b>, <b>ibv_destroy_counters</b>, <b>ibv_read_counters</b>, <b>ibv_create_flow</b></p> <h2>AUTHORS</h2>
<p>Raed Salem <a href="mailto:raeds@mellanox.com">raeds@mellanox.com</a></p>
<p>Alex Rosenbaum <a href="mailto:alexr@mellanox.com">alexr@mellanox.com</a></p>
