---
title: "runsv-cg(8)"
name: "runsv-cg"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runsv-cg/"
description: "runsv-cg – manage service-specific cgroups for runit services"
---

<p>runsv-cg – manage service-specific cgroups for runit services</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/runsv-cg create|control|remove|destroy|setup</code></pre><h2>DESCRIPTION</h2>
<p>A small program to manage service-specific cgroups(v2) for <b>runit</b> services. <br/> Except for the <b>setup</b> command, <b>runsv-cg</b> expects to be run from inside a runit service directory supervised by a <b>runsv</b> process, with at least an executable <i>run</i> file and a <i>./cgroup</i> subdirectory. <br/> The <b>setup</b> command is usually run at the end of stage 1, when the sysfs filesystem is already mounted; <b>create</b> and <b>control</b> are run form the <i>&lt;run&gt;</i> file; <b>remove</b> or <b>destroy</b> are run from the finish file.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>create</b></dt> 
<dd>create a new cgroup specific for the current service: <br/> create the <i>/sys/fs/cgroup/runit/&lt;service&gt;</i> directory; then copy cgroup interface files as with the <b>control</b> command and add the current process PID to <i>/sys/fs/cgroup/runit/&lt;service&gt;/cgroup.procs</i>  </dd> 
<dt><b>control</b></dt> 
<dd>control resource settings for a service specific cgroup: <br/> copy cgroup interface files in the <i>&lt;./cgroup&gt;</i> subdirectory to <i>/sys/fs/cgroup/runit/&lt;service&gt;</i>. The cgroup control files are documented at <i>https://www.kernel.org/doc/html/latest/admin-guide/cgroup-v2.html#interface-files</i>  </dd> 
<dt><b>remove</b></dt> 
<dd>remove a service specific cgroup (after the service has stopped): <br/> remove the <i>/sys/fs/cgroup/runit/&lt;service&gt;</i> directory; note that a cgroup can't be removed while a process inside it is still running.  </dd> 
<dt><b>destroy</b></dt> 
<dd>kill any process in the service specific cgroup, then remove the service specific cgroup: <br/> write <i>1</i> to <i>/sys/fs/cgroup/runit/&lt;service&gt;/cgroup.kill</i> , then remove the <i>/sys/fs/cgroup/runit/&lt;service&gt;</i> directory  </dd> 
<dt><b>setup</b></dt> 
<dd>one time system setup for cgroup v2: <br/> mount the root cgroup(v2) under /sys/fs/cgroup and create the <i>&lt;/sys/fs/cgroup/runit&gt;</i> directory; all available controllers found in the root cgroup are enabled for the <i>&lt;runit&gt;</i> child cgroup.   </dd>
</dl> <h2>EXIT CODES</h2>
<p>runsv-cg exits 0 on success on Linux systems; it also immediately exits 0 on non-Linux systems; <br/> it exits 111 when it's not run from inside a proper runit service directory, when a <i>&lt;./cgroup&gt;</i> subdirectory is not found or when the <i>runit</i> child cgroup for runit services is not found; it exits 100 on wrong usage.</p>

 <h2>AUTHOR</h2>
<p>This manpage was written by Lorenzo Puliti &lt;plorenzo@disroot.org&gt; for Debian</p>
 <h2>SEE ALSO</h2>
<p><b>invoke-run(8),</b> <b>runsv</b>(8)</p>
