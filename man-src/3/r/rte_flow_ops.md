---
title: "rte_flow_ops(3)"
name: "rte_flow_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_ops/"
description: "rte_flow_ops"
---

<p>rte_flow_ops</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow_driver.h&gt;</code></pre><h3>Data Fields</h3><pre><code>int(* validate )(struct rte_eth_dev *, const struct rte_flow_attr *, const struct rte_flow_item[], const struct rte_flow_action[], struct rte_flow_error *)
struct rte_flow *(* create )(struct rte_eth_dev *, const struct rte_flow_attr *, const struct rte_flow_item[], const struct rte_flow_action[], struct rte_flow_error *)
int(* destroy )(struct rte_eth_dev *, struct rte_flow *, struct rte_flow_error *)
int(* flush )(struct rte_eth_dev *, struct rte_flow_error *)
int(* query )(struct rte_eth_dev *, struct rte_flow *, const struct rte_flow_action *, void *, struct rte_flow_error *)
int(* isolate )(struct rte_eth_dev *, int, struct rte_flow_error *)
int(* dev_dump )(struct rte_eth_dev *dev, struct rte_flow *flow, FILE *file, struct rte_flow_error *error)
int(* get_aged_flows )(struct rte_eth_dev *dev, void **context, uint32_t nb_contexts, struct rte_flow_error *err)
int(* get_q_aged_flows )(struct rte_eth_dev *dev, uint32_t queue_id, void **contexts, uint32_t nb_contexts, struct rte_flow_error *error)
struct rte_flow_action_handle *(* action_handle_create )(struct rte_eth_dev *dev, const struct rte_flow_indir_action_conf *conf, const struct rte_flow_action *action, struct rte_flow_error *error)
int(* action_handle_destroy )(struct rte_eth_dev *dev, struct rte_flow_action_handle *handle, struct rte_flow_error *error)
int(* action_handle_update )(struct rte_eth_dev *dev, struct rte_flow_action_handle *handle, const void *update, struct rte_flow_error *error)
int(* action_handle_query )(struct rte_eth_dev *dev, const struct rte_flow_action_handle *handle, void *data, struct rte_flow_error *error)
int(* action_handle_query_update )(struct rte_eth_dev *dev, struct rte_flow_action_handle *handle, const void *update, void *query, enum rte_flow_query_update_mode qu_mode, struct rte_flow_error *error)
struct rte_flow_action_list_handle *(* action_list_handle_create )(struct rte_eth_dev *dev, const struct rte_flow_indir_action_conf *conf, const struct rte_flow_action actions[], struct rte_flow_error *error)
int(* action_list_handle_destroy )(struct rte_eth_dev *dev, struct rte_flow_action_list_handle *handle, struct rte_flow_error *error)
int(* tunnel_decap_set )(struct rte_eth_dev *dev, struct rte_flow_tunnel *tunnel, struct rte_flow_action **pmd_actions, uint32_t *num_of_actions, struct rte_flow_error *err)
int(* tunnel_match )(struct rte_eth_dev *dev, struct rte_flow_tunnel *tunnel, struct rte_flow_item **pmd_items, uint32_t *num_of_items, struct rte_flow_error *err)
int(* get_restore_info )(struct rte_eth_dev *dev, struct rte_mbuf *m, struct rte_flow_restore_info *info, struct rte_flow_error *err)
int(* tunnel_action_decap_release )(struct rte_eth_dev *dev, struct rte_flow_action *pmd_actions, uint32_t num_of_actions, struct rte_flow_error *err)
int(* tunnel_item_release )(struct rte_eth_dev *dev, struct rte_flow_item *pmd_items, uint32_t num_of_items, struct rte_flow_error *err)
int(* pick_transfer_proxy )(struct rte_eth_dev *dev, uint16_t *proxy_port_id, struct rte_flow_error *error)
int(* info_get )(struct rte_eth_dev *dev, struct rte_flow_port_info *port_info, struct rte_flow_queue_info *queue_info, struct rte_flow_error *err)
int(* configure )(struct rte_eth_dev *dev, const struct rte_flow_port_attr *port_attr, uint16_t nb_queue, const struct rte_flow_queue_attr *queue_attr[], struct rte_flow_error *err)
struct rte_flow_pattern_template *(* pattern_template_create )(struct rte_eth_dev *dev, const struct rte_flow_pattern_template_attr *template_attr, const struct rte_flow_item pattern[], struct rte_flow_error *err)
int(* pattern_template_destroy )(struct rte_eth_dev *dev, struct rte_flow_pattern_template *pattern_template, struct rte_flow_error *err)
struct rte_flow_actions_template *(* actions_template_create )(struct rte_eth_dev *dev, const struct rte_flow_actions_template_attr *template_attr, const struct rte_flow_action actions[], const struct rte_flow_action masks[], struct rte_flow_error *err)
int(* actions_template_destroy )(struct rte_eth_dev *dev, struct rte_flow_actions_template *actions_template, struct rte_flow_error *err)
struct rte_flow_template_table *(* template_table_create )(struct rte_eth_dev *dev, const struct rte_flow_template_table_attr *table_attr, struct rte_flow_pattern_template *pattern_templates[], uint8_t nb_pattern_templates, struct rte_flow_actions_template *actions_templates[], uint8_t nb_actions_templates, struct rte_flow_error *err)
int(* template_table_destroy )(struct rte_eth_dev *dev, struct rte_flow_template_table *template_table, struct rte_flow_error *err)
int(* group_set_miss_actions )(struct rte_eth_dev *dev, uint32_t group_id, const struct rte_flow_group_attr *attr, const struct rte_flow_action actions[], struct rte_flow_error *err)
int(* actions_update )(struct rte_eth_dev *dev, struct rte_flow *flow, const struct rte_flow_action actions[], struct rte_flow_error *error)
int(* action_list_handle_query_update )(struct rte_eth_dev *dev, const struct rte_flow_action_list_handle *handle, const void **update, void **query, enum rte_flow_query_update_mode mode, struct rte_flow_error *error)
int(* flow_calc_table_hash )(struct rte_eth_dev *dev, const struct rte_flow_template_table *table, const struct rte_flow_item pattern[], uint8_t pattern_template_index, uint32_t *hash, struct rte_flow_error *error)
int(* flow_calc_encap_hash )(struct rte_eth_dev *dev, const struct rte_flow_item pattern[], enum rte_flow_encap_hash_field dest_field, uint8_t *hash, struct rte_flow_error *error)
int(* flow_template_table_resize )(struct rte_eth_dev *dev, struct rte_flow_template_table *table, uint32_t nb_rules, struct rte_flow_error *error)
int(* flow_update_resized )(struct rte_eth_dev *dev, uint32_t queue, const struct rte_flow_op_attr *attr, struct rte_flow *rule, void *user_data, struct rte_flow_error *error)
int(* flow_template_table_resize_complete )(struct rte_eth_dev *dev, struct rte_flow_template_table *table, struct rte_flow_error *error)</code></pre><h2>Detailed Description</h2>
<p>Generic flow operations structure implemented and returned by PMDs.</p>

<p>These callback functions are not supposed to be used by applications directly, which must rely on the API defined in <b>rte_flow.h</b>.</p>

<p>Public-facing wrapper functions perform a few consistency checks so that unimplemented (i.e. NULL) callbacks simply return -ENOTSUP. These callbacks otherwise only differ by their first argument (with port ID already resolved to a pointer to struct rte_eth_dev).</p>
<p>Definition at line <b>39</b> of file <b>rte_flow_driver.h</b>.</p> <h2>Field Documentation</h2> <h3>int(* validate) (struct rte_eth_dev *, const struct <b>rte_flow_attr</b> *, const struct <b>rte_flow_item</b>[], const struct <b>rte_flow_action</b>[], struct <b>rte_flow_error</b> *)</h3>
<p>See <b>rte_flow_validate()</b>.</p>
<p>Definition at line <b>41</b> of file <b>rte_flow_driver.h</b>.</p> <h3>struct rte_flow *(* create) (struct rte_eth_dev *, const struct <b>rte_flow_attr</b> *, const struct <b>rte_flow_item</b>[], const struct <b>rte_flow_action</b>[], struct <b>rte_flow_error</b> *)</h3>
<p>See <b>rte_flow_create()</b>.</p>
<p>Definition at line <b>41</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* destroy) (struct rte_eth_dev *, struct rte_flow *, struct <b>rte_flow_error</b> *)</h3>
<p>See <b>rte_flow_destroy()</b>.</p>
<p>Definition at line <b>55</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* flush) (struct rte_eth_dev *, struct <b>rte_flow_error</b> *)</h3>
<p>See <b>rte_flow_flush()</b>.</p>
<p>Definition at line <b>60</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* query) (struct rte_eth_dev *, struct rte_flow *, const struct <b>rte_flow_action</b> *, void *, struct <b>rte_flow_error</b> *)</h3>
<p>See <b>rte_flow_query()</b>.</p>
<p>Definition at line <b>64</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* isolate) (struct rte_eth_dev *, int, struct <b>rte_flow_error</b> *)</h3>
<p>See <b>rte_flow_isolate()</b>.</p>
<p>Definition at line <b>71</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* dev_dump) (struct rte_eth_dev *dev, struct rte_flow *flow, FILE *file, struct <b>rte_flow_error</b> *error)</h3>
<p>See <b>rte_flow_dev_dump()</b>.</p>
<p>Definition at line <b>76</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* get_aged_flows) (struct rte_eth_dev *dev, void **context, uint32_t nb_contexts, struct <b>rte_flow_error</b> *err)</h3>
<p>See <b>rte_flow_get_aged_flows()</b></p>
<p>Definition at line <b>82</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* get_q_aged_flows) (struct rte_eth_dev *dev, uint32_t queue_id, void **contexts, uint32_t nb_contexts, struct <b>rte_flow_error</b> *error)</h3>
<p>See <b>rte_flow_get_q_aged_flows()</b></p>
<p>Definition at line <b>88</b> of file <b>rte_flow_driver.h</b>.</p> <h3>struct rte_flow_action_handle *(* action_handle_create) (struct rte_eth_dev *dev, const struct <b>rte_flow_indir_action_conf</b> *conf, const struct <b>rte_flow_action</b> *action, struct <b>rte_flow_error</b> *error)</h3>
<p>See <b>rte_flow_action_handle_create()</b></p>
<p>Definition at line <b>88</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* action_handle_destroy) (struct rte_eth_dev *dev, struct rte_flow_action_handle *handle, struct <b>rte_flow_error</b> *error)</h3>
<p>See <b>rte_flow_action_handle_destroy()</b></p>
<p>Definition at line <b>101</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* action_handle_update) (struct rte_eth_dev *dev, struct rte_flow_action_handle *handle, const void *update, struct <b>rte_flow_error</b> *error)</h3>
<p>See <b>rte_flow_action_handle_update()</b></p>
<p>Definition at line <b>106</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* action_handle_query) (struct rte_eth_dev *dev, const struct rte_flow_action_handle *handle, void *data, struct <b>rte_flow_error</b> *error)</h3>
<p>See <b>rte_flow_action_handle_query()</b></p>
<p>Definition at line <b>112</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* action_handle_query_update) (struct rte_eth_dev *dev, struct rte_flow_action_handle *handle, const void *update, void *<b>query</b>, enum <b>rte_flow_query_update_mode</b> qu_mode, struct <b>rte_flow_error</b> *error)</h3>
<p>See <b>rte_flow_action_handle_query_update()</b></p>
<p>Definition at line <b>118</b> of file <b>rte_flow_driver.h</b>.</p> <h3>struct rte_flow_action_list_handle *(* action_list_handle_create) (struct rte_eth_dev *dev, const struct <b>rte_flow_indir_action_conf</b> *conf, const struct <b>rte_flow_action</b> actions[], struct <b>rte_flow_error</b> *error)</h3>
<p><b>See also</b></p>
<p><b>rte_flow_action_list_handle_create()</b></p>
<p>Definition at line <b>118</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* action_list_handle_destroy) (struct rte_eth_dev *dev, struct rte_flow_action_list_handle *handle, struct <b>rte_flow_error</b> *error)</h3>
<p><b>See also</b></p>
<p><b>rte_flow_action_list_handle_destroy()</b></p>
<p>Definition at line <b>131</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* tunnel_decap_set) (struct rte_eth_dev *dev, struct rte_flow_tunnel *tunnel, struct <b>rte_flow_action</b> **pmd_actions, uint32_t *num_of_actions, struct <b>rte_flow_error</b> *err)</h3>
<p>See <b>rte_flow_tunnel_decap_set()</b></p>
<p>Definition at line <b>136</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* tunnel_match) (struct rte_eth_dev *dev, struct rte_flow_tunnel *tunnel, struct <b>rte_flow_item</b> **pmd_items, uint32_t *num_of_items, struct <b>rte_flow_error</b> *err)</h3>
<p>See <b>rte_flow_tunnel_match()</b></p>
<p>Definition at line <b>143</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* get_restore_info) (struct rte_eth_dev *dev, struct <b>rte_mbuf</b> *m, struct <b>rte_flow_restore_info</b> *info, struct <b>rte_flow_error</b> *err)</h3>
<p>See rte_flow_get_rte_flow_restore_info()</p>
<p>Definition at line <b>150</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* tunnel_action_decap_release) (struct rte_eth_dev *dev, struct <b>rte_flow_action</b> *pmd_actions, uint32_t num_of_actions, struct <b>rte_flow_error</b> *err)</h3>
<p>See rte_flow_action_tunnel_decap_release()</p>
<p>Definition at line <b>156</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* tunnel_item_release) (struct rte_eth_dev *dev, struct <b>rte_flow_item</b> *pmd_items, uint32_t num_of_items, struct <b>rte_flow_error</b> *err)</h3>
<p>See rte_flow_item_release()</p>
<p>Definition at line <b>162</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* pick_transfer_proxy) (struct rte_eth_dev *dev, uint16_t *proxy_port_id, struct <b>rte_flow_error</b> *error)</h3>
<p>See <b>rte_flow_pick_transfer_proxy()</b></p>
<p>Definition at line <b>168</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* info_get) (struct rte_eth_dev *dev, struct <b>rte_flow_port_info</b> *port_info, struct <b>rte_flow_queue_info</b> *queue_info, struct <b>rte_flow_error</b> *err)</h3>
<p>See <b>rte_flow_info_get()</b></p>
<p>Definition at line <b>181</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* configure) (struct rte_eth_dev *dev, const struct <b>rte_flow_port_attr</b> *port_attr, uint16_t nb_queue, const struct <b>rte_flow_queue_attr</b> *queue_attr[], struct <b>rte_flow_error</b> *err)</h3>
<p>See <b>rte_flow_configure()</b></p>
<p>Definition at line <b>187</b> of file <b>rte_flow_driver.h</b>.</p> <h3>struct rte_flow_pattern_template *(* pattern_template_create) (struct rte_eth_dev *dev, const struct <b>rte_flow_pattern_template_attr</b> *template_attr, const struct <b>rte_flow_item</b> pattern[], struct <b>rte_flow_error</b> *err)</h3>
<p>See <b>rte_flow_pattern_template_create()</b></p>
<p>Definition at line <b>187</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* pattern_template_destroy) (struct rte_eth_dev *dev, struct rte_flow_pattern_template *pattern_template, struct <b>rte_flow_error</b> *err)</h3>
<p>See <b>rte_flow_pattern_template_destroy()</b></p>
<p>Definition at line <b>200</b> of file <b>rte_flow_driver.h</b>.</p> <h3>struct rte_flow_actions_template *(* actions_template_create) (struct rte_eth_dev *dev, const struct <b>rte_flow_actions_template_attr</b> *template_attr, const struct <b>rte_flow_action</b> actions[], const struct <b>rte_flow_action</b> masks[], struct <b>rte_flow_error</b> *err)</h3>
<p>See <b>rte_flow_actions_template_create()</b></p>
<p>Definition at line <b>200</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* actions_template_destroy) (struct rte_eth_dev *dev, struct rte_flow_actions_template *actions_template, struct <b>rte_flow_error</b> *err)</h3>
<p>See <b>rte_flow_actions_template_destroy()</b></p>
<p>Definition at line <b>212</b> of file <b>rte_flow_driver.h</b>.</p> <h3>struct rte_flow_template_table *(* template_table_create) (struct rte_eth_dev *dev, const struct <b>rte_flow_template_table_attr</b> *table_attr, struct rte_flow_pattern_template *pattern_templates[], uint8_t nb_pattern_templates, struct rte_flow_actions_template *actions_templates[], uint8_t nb_actions_templates, struct <b>rte_flow_error</b> *err)</h3>
<p>See <b>rte_flow_template_table_create()</b></p>
<p>Definition at line <b>212</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* template_table_destroy) (struct rte_eth_dev *dev, struct rte_flow_template_table *template_table, struct <b>rte_flow_error</b> *err)</h3>
<p>See <b>rte_flow_template_table_destroy()</b></p>
<p>Definition at line <b>226</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* group_set_miss_actions) (struct rte_eth_dev *dev, uint32_t group_id, const struct rte_flow_group_attr *attr, const struct <b>rte_flow_action</b> actions[], struct <b>rte_flow_error</b> *err)</h3>
<p>See <b>rte_flow_group_set_miss_actions()</b></p>
<p>Definition at line <b>231</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* actions_update) (struct rte_eth_dev *dev, struct rte_flow *flow, const struct <b>rte_flow_action</b> actions[], struct <b>rte_flow_error</b> *error)</h3>
<p>See <b>rte_flow_actions_update()</b>.</p>
<p>Definition at line <b>238</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* action_list_handle_query_update) (struct rte_eth_dev *dev, const struct rte_flow_action_list_handle *handle, const void **update, void **<b>query</b>, enum <b>rte_flow_query_update_mode</b> mode, struct <b>rte_flow_error</b> *error)</h3>
<p><b>See also</b></p>
<p><b>rte_flow_action_list_handle_query_update()</b></p>
<p>Definition at line <b>244</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* flow_calc_table_hash) (struct rte_eth_dev *dev, const struct rte_flow_template_table *table, const struct <b>rte_flow_item</b> pattern[], uint8_t pattern_template_index, uint32_t *hash, struct <b>rte_flow_error</b> *error)</h3>
<p><b>See also</b></p>
<p><b>rte_flow_calc_table_hash()</b></p>
<p>Definition at line <b>251</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* flow_calc_encap_hash) (struct rte_eth_dev *dev, const struct <b>rte_flow_item</b> pattern[], enum <b>rte_flow_encap_hash_field</b> dest_field, uint8_t *hash, struct <b>rte_flow_error</b> *error)</h3>
<p><b>See also</b></p>
<p><b>rte_flow_calc_encap_hash()</b></p>
<p>Definition at line <b>256</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* flow_template_table_resize) (struct rte_eth_dev *dev, struct rte_flow_template_table *table, uint32_t nb_rules, struct <b>rte_flow_error</b> *error)</h3>
<p><b>See also</b></p>
<p><b>rte_flow_template_table_resize()</b></p>
<p>Definition at line <b>261</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* flow_update_resized) (struct rte_eth_dev *dev, uint32_t queue, const struct <b>rte_flow_op_attr</b> *attr, struct rte_flow *rule, void *user_data, struct <b>rte_flow_error</b> *error)</h3>
<p><b>See also</b></p>
<p><b>rte_flow_async_update_resized()</b></p>
<p>Definition at line <b>266</b> of file <b>rte_flow_driver.h</b>.</p> <h3>int(* flow_template_table_resize_complete) (struct rte_eth_dev *dev, struct rte_flow_template_table *table, struct <b>rte_flow_error</b> *error)</h3>
<p><b>See also</b></p>
<p><b>rte_flow_template_table_resize_complete()</b></p>
<p>Definition at line <b>271</b> of file <b>rte_flow_driver.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
