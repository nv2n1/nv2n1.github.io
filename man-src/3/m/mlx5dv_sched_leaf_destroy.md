---
title: "mlx5dv_sched_leaf_destroy(3)"
name: "mlx5dv_sched_leaf_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_sched_leaf_destroy/"
description: "mlx5dv_sched_node_create – Creates a scheduling node element"
---

<p>mlx5dv_sched_node_create – Creates a scheduling node element</p>
<p>mlx5dv_sched_leaf_create - Creates a scheduling leaf element</p>
<p>mlx5dv_sched_node_modify - Modifies a node scheduling element</p>
<p>mlx5dv_sched_leaf_modify - Modifies a leaf scheduling element</p>
<p>mlx5dv_sched_node_destroy - Destroys a node scheduling element</p>
<p>mlx5dv_sched_leaf_destroy - Destroys a leaf scheduling element</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_sched_node *mlx5dv_sched_node_create(<b>struct</b> ibv_context *context,
                           <b>struct</b> mlx5dv_sched_attr *sched_attr);
<b>struct</b> mlx5dv_sched_leaf *mlx5dv_sched_leaf_create(<b>struct</b> ibv_context *context,
                           <b>struct</b> mlx5dv_sched_attr *sched_attr);
int mlx5dv_sched_node_modify(<b>struct</b> mlx5dv_sched_node *node,
                 <b>struct</b> mlx5dv_sched_attr *sched_attr);
int mlx5dv_sched_leaf_modify(<b>struct</b> mlx5dv_sched_leaf *leaf,
                 <b>struct</b> mlx5dv_sched_attr *sched_attr);
int mlx5dv_sched_node_destroy(<b>struct</b> mlx5dv_sched_node *node);
int mlx5dv_sched_leaf_destroy(<b>struct</b> mlx5dv_sched_leaf *leaf);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The transmit scheduling element (SE) is scheduling the transmission for of all nodes connected it. By configuring the SE, QoS policies may be enforced between the competing entities (e.g. SQ, QP).</p>
<p>In each scheduling cycle, the SE schedules all ready-to-transmit entities. The SE assures that weight for each entity is met. If entity has reached its maximum allowed bandwidth within the scheduling cycle, it won’t be scheduled till end of the scheduling cycle. The unused transmission bandwidth will be distributed among the remaining entities assuring the weight setting.</p>
<p>The SEs are connected in a tree structure. The entity is connected to a leaf. One or more leaves can be connected to a SE node. One or more SE nodes can be connected to a SE node, until reaching the SE root. For each input on each node, user can assign the maximum bandwidth and the scheduling weight.</p>
<p>The SE APIs (mlx5dv_sched_*) allows access by verbs application to set the hierarchical SE tree to the device. The ibv_qp shall be connected to a leaf.</p> <h2>ARGUMENTS</h2>
<p>Please see <i><a href="/docs/linux/man/3-ibv_create_qp_ex/">ibv_create_qp_ex</a>(3)</i> man page for <i>context</i>.</p> <h3>mlx5dv_sched_attr</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_sched_attr {
    <b>struct</b> mlx5dv_sched_node *parent;
    uint32_t flags;
    uint32_t bw_share;
    uint32_t max_avg_bw;
    uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>parent</i></dt> 
<dd>A node handler to the parent scheduling element which this scheduling element will be connected to. The root scheduling element doesn’t have a parent.</dd> 
<dt><i>flags</i></dt> 
<dd>Specifying what attributes in the structure are valid:</dd>
</dl>
<p>MLX5DV_SCHED_ELEM_ATTR_FLAGS_BW_SHARE for <i>bw_share</i> MLX5DV_SCHED_ELEM_ATTR_FLAGS_MAX_AVG_BW for <i>max_avg_bw</i></p>
<dl> 
<dt><i>bw_share</i></dt> 
<dd>The relative bandwidth share allocated for this element. This field has no units. The bandwidth is shared between all elements connected to the same parent element, relatively to their bw_share. Value of 0, indicates a device default Weight. This field must be 0 for the root TSAR.</dd> 
<dt><i>max_avg_bw</i></dt> 
<dd>The maximal transmission rate allowed for the element, averaged over time. Value is given in units of 1 Mbit/sec. Value 0x0 indicates the rate is unlimited. This field must be 0 for the root TSAR.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Reserved for future extension, must be 0 now.</dd> 
<dt><i>node/leaf</i></dt> 

<dd> <pre> For modify, destroy: the scheduling element to work on.
    </pre> </dd></dl>
<dl> 
<dt><i>sched_attr</i></dt> 

<dd> <pre> For create, modify: the attribute of the scheduling element to work on.
    </pre> </dd></dl> <h2>NOTES</h2>
<p>For example if an application wants to create 2 QoS QP groups:</p>
<dl> 
 
<dd> <pre>g1: 70% bandwidth share of this application
g2: 30% bandwidth share of this application, with maximum average bandwidth limited to 4<b>Gbps</b>
    </pre> </dd>
</dl>
<p>Pseudo code:</p>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_sched_node *root;
<b>struct</b> mlx5dv_sched_leaf *leaf_g1, *leaf_g2;
<b>struct</b> mlx5dv_sched_attr;
<b>struct</b> ibv_qp *qp1, qp2;
<i>/* Create root node */</i>
attr.comp_mask = 0;
attr.parent = NULL;
attr.flags = 0;
root = mlx5dv_sched_node_create(context, attr);
<i>/* Create group1 */</i>
attr.comp_mask = 0;
attr.parent = root;
attr.bw_share = 7;
attr.flags = MLX5DV_SCHED_ELEM_ATTR_FLAGS_BW_SHARE;
leaf_g1 = mlx5dv_sched_leaf_create(context, attr);
<i>/* Create group2 */</i>
attr.comp_mask = 0;
attr.parent = root;
attr.bw_share = 3;
attr.max_avg_bw = 4096;
attr.flags = MLX5DV_SCHED_ELEM_ATTR_FLAGS_BW_SHARE | MLX5DV_SCHED_ELEM_ATTR_FLAGS_MAX_AVG_BW;
leaf_g2 = mlx5dv_sched_leaf_create(context, attr);
foreach (qp1 in group1)
    mlx5dv_modify_qp_sched_elem(qp1, leaf_g1, NULL);
foreach (qp2 in group2)
    mlx5dv_modify_qp_sched_elem(qp2, leaf_g2, NULL);
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon success *mlx5dv_sched_node[/leaf]_create()* will return a new <i>struct mlx5dv_sched_node[/leaf]</i>, on error NULL will be returned and errno will be set.</p>
<p>Upon success modify and destroy, 0 is returned or the value of errno on a failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_create_qp_ex/">ibv_create_qp_ex</a></b>(3), <b>mlx5dv_modify_qp_sched_elem</b>(3)</p> <h2>AUTHOR</h2>
<p>Mark Zhang <a href="mailto:markzhang@nvidia.com">markzhang@nvidia.com</a></p>
<p>Ariel Almog <a href="mailto:ariela@nvidia.com">ariela@nvidia.com</a></p>
