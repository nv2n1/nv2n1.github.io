---
title: "mlx5dv_get_clock_info(3)"
name: "mlx5dv_get_clock_info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_get_clock_info/"
description: "mlx5dv_get_clock_info – Get device clock information"
---

<p>mlx5dv_get_clock_info – Get device clock information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/mlx5dv.h&gt;
int mlx5dv_get_clock_info(struct ibv_context *ctx_in,
                          struct mlx5dv_clock_info *clock_info);</code></pre><h2>DESCRIPTION</h2>
<p>Get the updated core <i>clock_info</i> from the device driver. This information will be used later to translate the completion timestamp from HCA core clock to nanoseconds. The values of the clock are updated from the driver's PTP clock, therefore, without a running PTP client on the machine, the wall clock conversion will not be accurate.</p>
<p>Pass the latest <b>struct mlx5dv_clock_info</b> to <b><a href="/docs/linux/man/3-mlx5dv_ts_to_ns/">mlx5dv_ts_to_ns</a>(3)</b> in order to translate the completion timestamp from HCA core clock to nanoseconds.</p>
<p>If the clock_info becomes too old then time conversion will return wrong conversion results. The user must ensure that <b><a href="/docs/linux/man/3-mlx5dv_get_clock_info/">mlx5dv_get_clock_info</a>(3)</b> is called at least once every <b>max_clock_info_update_nsec</b> as returned by the <b><a href="/docs/linux/man/3-mlx5dv_query_device/">mlx5dv_query_device</a>(3)</b> function.</p>
 <h2>RETURN VALUE</h2>
<p>0 on success or the value of errno on failure (which indicates the failure reason).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-mlx5dv/">mlx5dv</a></b>(7), <b><a href="/docs/linux/man/3-mlx5dv_ts_to_ns/">mlx5dv_ts_to_ns</a></b>(3)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Feras Daoud &lt;ferasda@mellanox.com&gt;</dt> 

</dl>
