---

title: "cgget(1)"
name: "cgget"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgget/"
description: "cgget – print parameter(s) of given group(s)"
---

<p>cgget – print parameter(s) of given group(s)</p>
 <h2>SYNOPSIS</h2>
<pre><code>cgget [-n] [-v] [-m] [-b] [-r &lt;name&gt;] [-g &lt;controller&gt;] [-a] &lt;path&gt; ...
cgget [-n] [-v] [-m] [-b] [-r &lt;name&gt;] -g &lt;controller&gt;:&lt;path&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Prints the parameter(s) of input cgroup(s). If neither controller nor variable are specified, the values of all possible variables are displayed.</p>

<dl> 
<dt><b>&lt;path&gt;</b></dt> 
<dd>is the name of the cgroup which should be read. This parameter can be used multiple times.  </dd> 
<dt><b>-a, --all</b></dt> 
<dd>print the variables for all controllers which consist in the given cgroup  </dd> 
<dt><b>-b</b></dt> 
<dd>ignores the default systemd delegated hierarchy path and constructs the path of the control groups relative to the cgroup root hierarchy.  </dd> 
<dt><b>-c</b></dt> 
<dd>displays the controllers and their versions. This option can be used along with -m option.  </dd> 
<dt><b>-g &lt;controller&gt;</b></dt> 
<dd>defines controllers whose values should be displayed. This option can be used multiple times.  </dd> 
<dt><b>-g &lt;controller&gt;:&lt;path&gt;</b></dt> 
<dd>defines control groups whose values should be displayed. This option can be used multiple times.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>display help and exit  </dd> 
<dt><b>-m</b></dt> 
<dd>displays the current control groups setup mode. The control groups can be set up in one of three modes, legacy (cgroup v1 only), unified (cgroup v2 only) or hybrid (cgroup v1/v2).  </dd> 
<dt><b>-n</b></dt> 
<dd>do not print headers, i.e. names of groups.  </dd> 
<dt><b>-r, --variable &lt;name&gt;</b></dt> 
<dd>defines parameter to display. This option can be used multiple times.   </dd> 
<dt><b>-v, --values-only</b></dt> 
<dd>print only values, not parameter names.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>$ cgget -r cpuset.cpus -r cpuset.mems first second
first:
cpuset.cpus=0-1
cpuset.mems=0
second:
cpuset.cpus=0
cpuset.mems=0
$ cgget -n -r cpuset.cpus -r cpuset.mems first second
cpuset.cpus=0-1
cpuset.mems=0
cpuset.cpus=0
cpuset.mems=0
$ cgget -nv -r cpuset.cpus -r cpuset.mems first second
0-1
0
0
0
$ cgget -n -g cpu /
cpu.rt_period_us=1000000
cpu.rt_runtime_us=950000
cpu.shares=1024
$ cgget -m
Unified Mode (Cgroup v2 only).
</pre>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>CGROUP_LOGLEVEL</b></dt> 
<dd>controls verbosity of the tool. Allowed values are <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b> or <b>ERROR</b>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>cgrules.conf (1), cgcreate (1), cgget (1)</p>
