---
title: "cgxset(1)"
name: "cgxset"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgxset/"
description: "cgxset – set the parameters of given cgroup(s)"
---

<p>cgxset – set the parameters of given cgroup(s)</p>
 <h2>SYNOPSIS</h2>
<pre><code>cgxset [-1] [-2] [-i] [-b] [-R] [-r &lt;name=value&gt;] &lt;cgroup_path&gt; ...
cgxset [-b] [-R] --copy-from &lt;source_cgroup_path&gt; &lt;cgroup_path&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Set the parameters of input cgroups. When the request's cgroup version differs from the system's cgroup version, <b>cgxset</b> will attempt to translate from one version to the other. If the request version and the system's version are the same, no translation is done and <b>cgxset</b> will behave like <b>cgset</b>. If no version is specified by the user (either [<b>-1</b>] or [<b>-2</b>]) and the [<b>-r</b>] flag is specified, the behavior is undefined. <b>--copy-from</b> does not require the cgroup version to be specified.</p>

<dl> 
<dt><b>&lt;path&gt;</b></dt> 
<dd>is the name of the cgroup which should be changed. This parameter can be used multiple times.  </dd> 
<dt><b>-1, --v1</b></dt> 
<dd>data in/out of <b>cgxset</b> is in cgroup v1 format. In this mode, the user will provide values in cgroup v1 format and receive values in v1 format. format. If the system is running in cgroup v2 mode, libcgroup will convert the data as necessary  </dd> 
<dt><b>-2, --v2</b></dt> 
<dd>data in/out of <b>cgxset</b> is in cgroup v2 format. In this mode, the user will provide values in cgroup v2 format and receive values in v2 format. If the system is running in cgroup v1 mode, libcgroup will convert the data as necessary  </dd> 
<dt><b>-b</b></dt> 
<dd>ignores the default systemd delegated hierarchy path and constructs the path of the control groups relative to the cgroup root hierarchy.  </dd> 
<dt><b>-i, --ignore-unmappable</b></dt> 
<dd>ignore errors for values that cannot be converted from v1 to v2 or vice versa  </dd> 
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
<dt><b>cgxset -1 -r cpuset.cpus=0-1 student</b></dt> 
<dd>set variable cpus in control group student (controller cpuset) to 0-1  </dd> 
<dt><b>cgxset -2 -r cpu.weight=42 first</b></dt> 
<dd>set variable weight in control group first (controller cpu) to 42  </dd> 
<dt><b>cgxset --copy-from group1/ group2/</b></dt> 
<dd>copy all parameters of group group1 to group group2 (for all path where both cgroups are defined)   </dd>
</dl> <h2>SEE ALSO</h2>
<p>cgrules.conf (1), cgcreate (1), cgget (1), cgset (1), cgxget (1)</p>
