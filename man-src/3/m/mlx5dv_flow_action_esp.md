---
title: "mlx5dv_flow_action_esp(3)"
name: "mlx5dv_flow_action_esp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_flow_action_esp/"
description: "mlx5dv_flow_action_esp – Flow action esp for mlx5 provider"
---

<p>mlx5dv_flow_action_esp – Flow action esp for mlx5 provider</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5/mlx5dv.h&gt;</b>
<b>struct</b> ibv_flow_action *
mlx5dv_create_flow_action_esp(<b>struct</b> ibv_context *ctx,
                  <b>struct</b> ibv_flow_action_esp_attr *esp,
                  <b>struct</b> mlx5dv_flow_action_esp *mlx5_attr);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create an IPSEC ESP flow steering action.</p>
<p>This verb is identical to <i>ibv_create_flow_action_esp</i> verb, but allows mlx5 specific flags.</p> <h2>ARGUMENTS</h2>
<p>Please see <i>ibv_flow_action_esp(3)</i> man page for <i>ctx</i> and <i>esp</i>.</p> <h3><i>mlx5_attr</i> argument</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_flow_action_esp {
    uint64_t comp_mask;  <i>/* Use enum mlx5dv_flow_action_esp_mask */</i>
    uint32_t action_flags; <i>/* Use enum mlx5dv_flow_action_flags */</i>
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>comp_mask</i></dt> 
<dd>Bitmask specifying what fields in the structure are valid (<i>enum</i> <i>mlx5dv_flow_action_esp_mask</i>).</dd> 
<dt><i>action_flags</i></dt> 
<dd>A bitwise OR of the various values described below.</dd>
</dl>
<p><i>MLX5DV_FLOW_ACTION_FLAGS_REQUIRE_METADATA</i>:</p><p>Each received and transmitted packet using offload is expected to carry metadata in the form of a L2 header</p>
<p>with ethernet type 0x8CE4, followed by 6 bytes of data and the original packet ethertype.</p> <h2>NOTE</h2>
<p>The ESN is expected to be placed in the IV field for egress packets.</p>
<p>The 64 bit sequence number is written in big-endian over the 64 bit IV field.</p>
<p>There is no need to call modify to update the ESN window on egress when this DV is used.</p> <h2>SEE ALSO</h2>
<p><i>ibv_flow_action_esp(3)</i>, <i>RFC 4106</i></p>
