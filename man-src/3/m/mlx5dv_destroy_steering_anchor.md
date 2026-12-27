---
title: "mlx5dv_destroy_steering_anchor(3)"
name: "mlx5dv_destroy_steering_anchor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_destroy_steering_anchor/"
description: "mlx5dv_create_steering_anchor – Creates a steering anchor"
---

<p>mlx5dv_create_steering_anchor – Creates a steering anchor</p>
<p>mlx5dv_destroy_steering_anchor - Destroys a steering anchor</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_steering_anchor *
mlx5dv_create_steering_anchor(<b>struct</b> ibv_context *context,
                              <b>struct</b> mlx5dv_steering_anchor_attr *attr);
int mlx5dv_destroy_steering_anchor(<b>struct</b> mlx5dv_steering_anchor *sa);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>A user can take packets into a user-configured sandbox and do packet processing at the end of which a steering pipeline decision is made on what to do with the packet.</p>
<p>A steering anchor allows the user to reinject the packet back into the kernel for additional processing.</p>
<p><b>mlx5dv_create_steering_anchor()</b> Creates an anchor which will allow injecting the packet back into the kernel steering pipeline.</p>
<p><b>mlx5dv_destroy_steering_anchor()</b> Destroys a steering anchor.</p> <h2>ARGUMENTS</h2> <h3>context</h3>
<p>The device context to associate the steering anchor with.</p> <h3>attr</h3>
<p>Anchor attributes specify the priority and flow table type to which the anchor will point.</p>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_steering_anchor_attr {
        <b>enum</b> mlx5dv_flow_table_type ft_type;
        uint16_t priority;
        uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>ft_type</i></dt> 
<dd>The flow table type to which the anchor will point.</dd> 
<dt><i>priority</i></dt> 
<dd>The priority inside <i>ft_type</i> to which the created anchor will point.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Reserved for future extension, must be 0 now.</dd>
</dl> <h3>mlx5dv_steering_anchor</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_steering_anchor {
    uint32_t id;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>id</i></dt> 
<dd>The flow table ID to use as the destination when creating the flow table entry.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>mlx5dv_create_steering_anchor()</b> returns a pointer to a new <i>mlx5dv_steering_anchor</i> on success. On error NULL is returned and errno is set.</p>
<p><b>mlx5dv_destroy_steering_anchor()</b> returns 0 on success and errno value on error.</p> <h2>AUTHORS</h2>
<p>Mark Bloch <a href="mailto:mbloch@nvidia.com">mbloch@nvidia.com</a></p>
