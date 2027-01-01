---
title: "cgxget(1)"
name: "cgxget"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgxget/"
description: "cgxget – print parameter(s) of given group(s)"
---

<p>cgxget – print parameter(s) of given group(s)</p>
 <h2>SYNOPSIS</h2>
<pre><code>cgxget [-1] [-2] [-i] [-n] [-v] [-b] [-r &lt;name&gt;] [-g &lt;controller&gt;] [-a] &lt;path&gt; ...
cgxget [-1] [-2] [-i] [-n] [-v] [-b] [-r &lt;name&gt;] -g &lt;controller&gt;:&lt;path&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Prints the parameter(s) of input cgroup(s). If neither controller nor variable are specified, the values of all possible variables are displayed. When the request's cgroup version differs from the system's cgroup version, <b>cgxget</b> will attempt to translate from one version to the other. If the request version and the system's version are the same, no translation is done and <b>cgxget</b> will behave like <b>cgget</b>. If no version is specified by the user (either [<b>-1</b>] or [<b>-2</b>]), the behavior is undefined.</p>

<dl> 
<dt><b>&lt;path&gt;</b></dt> 
<dd>is the name of the cgroup which should be read. This parameter can be used multiple times.  </dd> 
<dt><b>-1, --v1</b></dt> 
<dd>data in/out of <b>cgxget</b> is in cgroup v1 format. In this mode, the user will provide values in cgroup v1 format and receive values in v1 format. format. If the system is running in cgroup v2 mode, libcgroup will convert the data as necessary  </dd> 
<dt><b>-2, --v2</b></dt> 
<dd>data in/out of <b>cgxget</b> is in cgroup v2 format. In this mode, the user will provide values in cgroup v2 format and receive values in v2 format. If the system is running in cgroup v1 mode, libcgroup will convert the data as necessary  </dd> 
<dt><b>-a, --all</b></dt> 
<dd>print the variables for all controllers which consist in the given cgroup  </dd> 
<dt><b>-b</b></dt> 
<dd>ignores the default systemd delegated hierarchy path and constructs the path of the control groups relative to the cgroup root hierarchy.  </dd> 
<dt><b>-g &lt;controller&gt;</b></dt> 
<dd>defines controllers whose values should be displayed. This option can be used multiple times.  </dd> 
<dt><b>-g &lt;controller&gt;:&lt;path&gt;</b></dt> 
<dd>defines control groups whose values should be displayed. This option can be used multiple times.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>display help and exit  </dd> 
<dt><b>-i, --ignore-unmappable</b></dt> 
<dd>ignore errors for values that cannot be converted from v1 to v2 or vice versa  </dd> 
<dt><b>-n</b></dt> 
<dd>do not print headers, i.e. names of groups.  </dd> 
<dt><b>-r, --variable &lt;name&gt;</b></dt> 
<dd>defines parameter to display. This option can be used multiple times.   </dd> 
<dt><b>-v, --values-only</b></dt> 
<dd>print only values, not parameter names.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>$ cgxget -1 -r cpuset.cpus -r cpuset.mems first second
first:
cpuset.cpus=0-1
cpuset.mems=0
second:
cpuset.cpus=0
cpuset.mems=0
$ cgxget -1 -n -r cpuset.cpus -r cpuset.mems first second
cpuset.cpus=0-1
cpuset.mems=0
cpuset.cpus=0
cpuset.mems=0
$ cgxget -1 -nv -r cpuset.cpus -r cpuset.mems first second
0-1
0
0
0
$ cgxget -1 -n -g cpu /
cpu.rt_period_us=1000000
cpu.rt_runtime_us=950000
cpu.shares=1024
$ cgxget -2 -r cpu.max first
first:
cpu.max: max 100000
</pre>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>CGROUP_LOGLEVEL</b></dt> 
<dd>controls verbosity of the tool. Allowed values are <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b> or <b>ERROR</b>.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Tom Hromatka &lt;tom.hromatka@oracle.com&gt;</p>
 <h2>SEE ALSO</h2>
<p>cgrules.conf (1), cgcreate (1), cgget (1), cgset (1), cgxset (1)</p>
