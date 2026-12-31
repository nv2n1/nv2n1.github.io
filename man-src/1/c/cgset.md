---

title: "cgset(1)"
name: "cgset"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgset/"
description: "cgset – set the parameters of given cgroup(s)"
---

<p>cgset – set the parameters of given cgroup(s)</p>
 <h2>SYNOPSIS</h2>
<pre><code>cgset [-b] [-R] [-r &lt;name=value&gt;] &lt;cgroup_path&gt; ...
cgset [-b] [-R] --copy-from &lt;source_cgroup_path&gt; &lt;cgroup_path&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Set the parameters of input cgroups.</p>

<dl> 
<dt><b>&lt;path&gt;</b></dt> 
<dd>is the name of the cgroup which should be changed. This parameter can be used multiple times.  </dd> 
<dt><b>-b</b></dt> 
<dd>ignores the default systemd delegated hierarchy path and constructs the path of the control groups relative to the cgroup root hierarchy.  </dd> 
<dt><b>-r &lt;name=value&gt;</b></dt> 
<dd>defines the name of the file to set and the value which should be written to that file. This parameter can be used multiple times.  </dd> 
<dt><b>-R</b></dt> 
<dd>recursively sets variable settings passed with -r option to cgroup_path and its descendant cgroups.  </dd> 
<dt><b>--copy-from &lt;source_cgroup_path&gt;</b></dt> 
<dd>defines the name of the cgroup whose parameters will be copied to the input cgroup.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>CGROUP_LOGLEVEL</b></dt> 
<dd>controls verbosity of the tool. Allowed values are <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b> or <b>ERROR</b>.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>cgset -r cpuset.cpus=0-1 student</b></dt> 
<dd>set variable cpus in control group student (controller cpuset) to 0-1  </dd> 
<dt><b>cgset --copy-from group1/ group2/</b></dt> 
<dd>copy all parameters of group group1 to group group2 (for all path where both cgroups are defined)   </dd>
</dl> <h2>SEE ALSO</h2>
<p>cgrules.conf (1), cgcreate (1), cgget (1)</p>
