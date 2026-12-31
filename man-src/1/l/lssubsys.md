---

title: "lssubsys(1)"
name: "lssubsys"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lssubsys/"
description: "lssubsys – list hierarchies containing given subsystem"
---

<p>lssubsys – list hierarchies containing given subsystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>lssubsys [-m|--mount-points] [-M|--all-mount-points] [controller] [...]
lssubsys [-m|--mount-points] [-M|--all-mount-points] [-i|--hierarchies] [-a|--all]
lssubsys [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p><b>lssubsys</b> list the hierarchies containing the given subsystem(s). If no subsystem is defined, it displays all mounted hierarchies.</p>

<dl> 
<dt><b>controller</b></dt> 
<dd>defines the subsystem whose hierarchy is shown. If this parameter is not used, the command will list all mounted subsystems.  </dd> 
<dt><b>-m, --mount-points</b></dt> 
<dd>Display mount points. Only the first mount points of shown hierarchies are displayed.  </dd> 
<dt><b>-M, --all-mount-points</b></dt> 
<dd>Display mount points. All mount points of shown hierarchies are displayed, each on separate line.  </dd> 
<dt><b>-a, --all</b></dt> 
<dd>Display all subsystems (including unmounted ones).  </dd> 
<dt><b>-i, --hierarchies</b></dt> 
<dd>Display the attached hierarchy number if the subsystem is in a hierarchy. If the option <b>-m</b> is also used, the hierarchy number is shown only for unmounted hierarchies.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display help and exit.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>The command <b>lssubsys -am</b> lists all subsystems which are present in the system, mounted ones will be shown with their mount point:</p> <pre>$ lssubsys -am
ns
cpuset
cpu,devices
cpuacct /cgroup/cpuacct
memory /cgroup/memory
freezer /cgroup/freezer
net_cls /cgroup/net_cls</pre> <p>The command <b>lssubsys -ami</b> lists all subsystems which are present in the system, mounted subsystems are listed with their mount points, unmounted ones which are in a hierarchy are listed with their hierarchy number:</p> <pre>$ lssubsys -ami
ns
cpuset 5
cpu,devices 6
cpuacct /cgroup/cpuacct
memory /cgroup/memory
freezer /cgroup/freezer
net_cls /cgroup/net_cls</pre>
 <h2>NOTES</h2>
<dl> 
<dt>lssubsys is currently supported on cgroups v1 only.</dt> 

</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>CGROUP_LOGLEVEL</b></dt> 
<dd>controls verbosity of the tool. Allowed values are <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b> or <b>ERROR</b>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>lscgroup (1), cgcreate (1), cgdelete (1), cgconfig.conf (5)</p>
