---
title: "mlx5dv_ts_to_ns(3)"
name: "mlx5dv_ts_to_ns"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_ts_to_ns/"
description: "mlx5dv_ts_to_ns – Convert device timestamp from HCA core clock units to the corresponding nanosecond counts"
---

<p>mlx5dv_ts_to_ns – Convert device timestamp from HCA core clock units to the corresponding nanosecond counts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/mlx5dv.h&gt;
uint64_t mlx5dv_ts_to_ns(struct mlx5dv_clock_info *clock_info,
			      uint64_t device_timestamp);</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-mlx5dv_ts_to_ns/">mlx5dv_ts_to_ns</a>(3)</b> Converts a host byte order <i>device_timestamp</i> from HCA core clock units into the corresponding nanosecond wallclock time.</p>
<p><b>struct mlx5dv_clock_info</b> can be retrieved using <b><a href="/docs/linux/man/3-mlx5dv_get_clock_info/">mlx5dv_get_clock_info</a>(3)</b>.</p>
<p>The greater the difference between the device reporting a timestamp and the last mlx5dv_clock_info update, the greater the inaccuracy of the clock time conversion.</p>
 <h2>RETURN VALUE</h2>
<p>Timestamp in nanoseconds</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-mlx5dv/">mlx5dv</a></b>(7), <b><a href="/docs/linux/man/3-mlx5dv_get_clock_info/">mlx5dv_get_clock_info</a></b>(3), <b><a href="/docs/linux/man/3-mlx5dv_query_device/">mlx5dv_query_device</a></b>(3)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Feras Daoud &lt;ferasda@mellanox.com&gt;</dt> 

</dl>
