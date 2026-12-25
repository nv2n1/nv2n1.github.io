---

title: "ibv_read_counters(3)"
name: "ibv_read_counters"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_read_counters/"
description: "ibv_read_counters – Read counter values"
---

<p><b>ibv_read_counters</b> - Read counter values</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_read_counters(<b>struct</b> ibv_counters *counters,
                      uint64_t *counters_value,
                      uint32_t ncounters,
                      uint32_t flags);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_read_counters</b>() returns the values of the chosen counters into <i>counters_value</i> array of which can accumulate <i>ncounters</i>. The values are filled according to the configuration defined by the user in the <b>ibv_attach_counters_point_xxx</b> functions.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>counters</i></dt> 
<dd>Counters object to read.</dd> 
<dt><i>counters_value</i></dt> 
<dd>Input buffer to hold read result.</dd> 
<dt><i>ncounters</i></dt> 
<dd>Number of counters to fill.</dd> 
<dt><i>flags</i></dt> 
<dd>Use enum ibv_read_counters_flags.</dd>
</dl> <h3><i>flags</i> Argument</h3>
<dl> 
<dt>IBV_READ_COUNTERS_ATTR_PREFER_CACHED</dt> 
<dd>Will prefer reading the values from driver cache, else it will do volatile hardware access which is the default.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_read_counters</b>() returns 0 on success, or the value of errno on failure (which indicates the failure reason)</p> <h2>EXAMPLE</h2>
<p>Example: Statically attach counters to a new flow</p>
<p>This example demonstrates the use of counters which are attached statically with the creation of a new flow. The counters are read from hardware periodically, and finally all resources are released.</p>
<dl> 
 
<dd> <pre><i>/* create counters object and define its counters points        */</i>
<i>/* create simple L2 flow with hardcoded MAC, and a count action */</i>
<i>/* read counters periodically, every 1sec, until loop ends      */</i>
<i>/* assumes user prepared a RAW_PACKET QP as input               */</i>
<i>/* only limited error checking in run time for code simplicity  */</i>
#include <b>&lt;inttypes.h&gt;</b>
#include <b>&lt;infiniband/verbs.h&gt;</b>
<i>/* the below MAC should be replaced by user */</i>
#define FLOW_SPEC_ETH_MAC_VAL {
    .dst_mac = { 0x00, 0x01, 0x02, 0x03, 0x04,0x05},
    .src_mac = { 0x00, 0x00, 0x00, 0x00, 0x00, 0x00},
    .ether_type = 0, .vlan_tag = 0, }
#define FLOW_SPEC_ETH_MAC_MASK {
    .dst_mac = { 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF},
    .src_mac = { 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF},
    .ether_type = 0, .vlan_tag = 0, }
void example_create_flow_with_counters_on_raw_qp(<b>struct</b> ibv_qp *qp) {
    int idx = 0;
    int loop = 10;
    <b>struct</b> ibv_flow *flow = NULL;
    <b>struct</b> ibv_counters *counters = NULL;
    <b>struct</b> ibv_counters_init_attr init_attr = {0};
    <b>struct</b> ibv_counter_attach_attr attach_attr = {0};
    <i>/* create single counters handle */</i>
    counters = ibv_create_counters(qp-&gt;context, &amp;init_attr);
    <i>/* define counters points */</i>
    attach_attr.counter_desc = IBV_COUNTER_PACKETS;
    attach_attr.index = idx++;
    ret = ibv_attach_counters_point_flow(counters, &amp;attach_attr, NULL);
    <b>if</b> (ret == ENOTSUP) {
        fprintf(stderr, &quot;Attaching IBV_COUNTER_PACKETS to flow is not \
supported&quot;);
        exit(1);
    }
    attach_attr.counter_desc = IBV_COUNTER_BYTES;
    attach_attr.index = idx++;
    ibv_attach_counters_point_flow(counters, &amp;attach_attr, NULL);
    <b>if</b> (ret == ENOTSUP) {
        fprintf(stderr, &quot;Attaching IBV_COUNTER_BYTES to flow is not \
supported&quot;);
        exit(1);
    }
    <i>/* define a new flow attr that includes the counters handle */</i>
    <b>struct</b> raw_eth_flow_attr {
        <b>struct</b> ibv_flow_attr              attr;
        <b>struct</b> ibv_flow_spec_eth          spec_eth;
        <b>struct</b> ibv_flow_spec_counter_action spec_count;
    } flow_attr = {
        .attr = {
                .comp_mask  = 0,
                .type       = IBV_FLOW_ATTR_NORMAL,
                .size       = <b>sizeof</b>(flow_attr),
                .priority   = 0,
                .num_of_specs = 2, <i>/* ETH + COUNT */</i>
                .port       = 1,
                .flags      = 0,
            },
        .spec_eth = {
                .type = IBV_EXP_FLOW_SPEC_ETH,
                .size = <b>sizeof</b>(<b>struct</b> ibv_flow_spec_eth),
                .val  = FLOW_SPEC_ETH_MAC_VAL,
                .mask = FLOW_SPEC_ETH_MAC_MASK,
            },
        .spec_count = {
                .type   = IBV_FLOW_SPEC_ACTION_COUNT,
                .size   = <b>sizeof</b>(<b>struct</b> ibv_flow_spec_counter_action),
                .counters = counters, <i>/* attached this counters handle</i>
<i>to the newly created ibv_flow */</i> } };
    <i>/* create the flow */</i>
    flow = ibv_create_flow(qp, &amp;flow_attr.attr);
    <i>/* allocate array for counters value reading */</i>
    uint64_t *counters_value = malloc(<b>sizeof</b>(uint64_t) * idx);
    <i>/* periodical read and print of flow counters */</i>
    <b>while</b> (--loop) {
        sleep(1);
        <i>/* read hardware counters values */</i>
        ibv_read_counters(counters, counters_value, idx,
                  IBV_READ_COUNTERS_ATTR_PREFER_CACHED);
        printf(&quot;PACKETS = %&quot;PRIu64&quot;, BYTES = %&quot;PRIu64 \n&quot;,
            counters_value[0], counters_value[1] );
    }
    <i>/* all done, release all */</i>
    free(counters_value);
    <i>/* destroy flow and detach counters */</i>
    ibv_destroy_flow(flow);
    <i>/* destroy counters handle */</i>
    ibv_destroy_counters(counters);
    <b>return</b>;
}
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ibv_create_counters</b>, <b>ibv_destroy_counters</b>, <b>ibv_attach_counters_point_flow</b>, <b>ibv_create_flow</b></p> <h2>AUTHORS</h2>
<p>Raed Salem <a href="mailto:raeds@mellanox.com">raeds@mellanox.com</a></p>
<p>Alex Rosenbaum <a href="mailto:alexr@mellanox.com">alexr@mellanox.com</a></p>
