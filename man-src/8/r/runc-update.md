---
title: "runc-update(8)"
name: "runc-update"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-update/"
description: "runc-update – update running container resource constraints"
---

<p><b>runc-update</b> - update running container resource constraints</p>

 <h2>SYNOPSIS</h2>
<p>runc update [option ...] container-id</p><p>runc update -r resources.json|- container-id</p><h2>DESCRIPTION</h2>
<p>The <b>update</b> command change the resource constraints of a running container instance.</p>

<p>The resources can be set using options, or, if <b>-r</b> is used, parsed from JSON provided as a file or from stdin.</p>

<p>In case <b>-r</b> is used, the JSON format is like this:</p>

<pre>{
	&quot;memory&quot;: {
		&quot;limit&quot;: 0,
			&quot;reservation&quot;: 0,
			&quot;swap&quot;: 0,
			&quot;kernel&quot;: 0,
			&quot;kernelTCP&quot;: 0
	},
		&quot;cpu&quot;: {
			&quot;shares&quot;: 0,
			&quot;quota&quot;: 0,
			&quot;burst&quot;: 0,
			&quot;period&quot;: 0,
			&quot;realtimeRuntime&quot;: 0,
			&quot;realtimePeriod&quot;: 0,
			&quot;cpus&quot;: &quot;&quot;,
			&quot;mems&quot;: &quot;&quot;
		},
		&quot;blockIO&quot;: {
			&quot;blkioWeight&quot;: 0
		}
}
</pre>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--resources</b>|<b>-r</b> <i>resources.json</i></dt> 
<dd>Read the new resource limits from <i>resources.json</i>. Use <b>-</b> to read from stdin. If this option is used, all other options are ignored.  </dd> 
<dt><b>--blkio-weight</b> <i>weight</i></dt> 
<dd>Set a new io weight.  </dd> 
<dt><b>--cpu-period</b> <i>num</i></dt> 
<dd>Set CPU CFS period to be used for hardcapping (in microseconds)  </dd> 
<dt><b>--cpu-quota</b> <i>num</i></dt> 
<dd>Set CPU usage limit within a given period (in microseconds).  </dd> 
<dt><b>--cpu-burst</b> <i>num</i></dt> 
<dd>Set CPU burst limit within a given period (in microseconds).  </dd> 
<dt><b>--cpu-rt-period</b> <i>num</i></dt> 
<dd>Set CPU realtime period to be used for hardcapping (in microseconds).  </dd> 
<dt><b>--cpu-rt-runtime</b> <i>num</i></dt> 
<dd>Set CPU realtime hardcap limit (in usecs). Allowed cpu time in a given period.  </dd> 
<dt><b>--cpu-share</b> <i>num</i></dt> 
<dd>Set CPU shares (relative weight vs. other containers).  </dd> 
<dt><b>--cpuset-cpus</b> <i>list</i></dt> 
<dd>Set CPU(s) to use. The <i>list</i> can contain commas and ranges. For example: <b>0-3,7</b>.  </dd> 
<dt><b>--cpuset-mems</b> <i>list</i></dt> 
<dd>Set memory node(s) to use. The <i>list</i> format is the same as for <b>--cpuset-cpus</b>.  </dd> 
<dt><b>--memory</b> <i>num</i></dt> 
<dd>Set memory limit to <i>num</i> bytes.  </dd> 
<dt><b>--memory-reservation</b> <i>num</i></dt> 
<dd>Set memory reservation, or soft limit, to <i>num</i> bytes.  </dd> 
<dt><b>--memory-swap</b> <i>num</i></dt> 
<dd>Set total memory + swap usage to <i>num</i> bytes. Use <b>-1</b> to unset the limit (i.e. use unlimited swap).  </dd> 
<dt><b>--pids-limit</b> <i>num</i></dt> 
<dd>Set the maximum number of processes allowed in the container. Use <b>-1</b> to unset the limit.  </dd> 
<dt><b>--l3-cache-schema</b> <i>value</i></dt> 
<dd>Set the value for Intel RDT/CAT L3 cache schema.  </dd> 
<dt><b>--mem-bw-schema</b> <i>value</i></dt> 
<dd>Set the Intel RDT/MBA memory bandwidth schema.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>
