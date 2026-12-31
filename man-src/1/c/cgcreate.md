---

title: "cgcreate(1)"
name: "cgcreate"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgcreate/"
description: "cgcreate – create new cgroup(s)"
---

<p>cgcreate – create new cgroup(s)</p>
 <h2>SYNOPSIS</h2>
<pre><code>cgcreate [-h] [-b] [-c] [-t &lt;tuid&gt;:&lt;tgid&gt;] [-a &lt;agid&gt;:&lt;auid&gt;] [-f mode] [-d mode] [-s mode] -g &lt;controllers&gt;:&lt;path&gt; [-g ...]</code></pre><h2>DESCRIPTION</h2>
<p>The command creates new cgroup(s) defined by the options <b>-g</b>.</p>

<dl> 
<dt><b>-a &lt;agid&gt;:&lt;auid&gt;</b></dt> 
<dd>defines the name of the user and the group which own the rest of the defined control group’s files. These users are allowed to set subsystem parameters and create subgroups. The default value is the same as has the parent cgroup.  </dd> 
<dt><b>-b</b></dt> 
<dd>ignores the default systemd delegated hierarchy path and constructs the path of the control groups relative to the cgroup root hierarchy.  </dd> 
<dt><b>-c, --scope</b></dt> 
<dd>creates a new systemd scope. The cgroup name provided after the <b>-g</b> flag must be of the form <b>&lt;slice-name&gt;.slice/&lt;scope-name&gt;.scope</b>. If the slice does not exist, systemd will create it. Libcgroup will place an idle process in the scope's cgroup.procs file unless the <b>-p</b> flag is provided.  </dd> 
<dt><b>-d, --dperm=mode</b></dt> 
<dd>sets the permissions of a control groups directory. The permissions needs to be specified as octal numbers e.g. <b>-d 775</b>.  </dd> 
<dt><b>-f, --fperm=mode</b></dt> 
<dd>sets the permissions of the control groups parameters. The permissions needs to be specified as octal numbers e.g. <b>-f 775</b>. The value is not used as given because the current owner's permissions are used as an umask (so 777 will set group and others permissions to the owners permissions).  </dd> 
<dt><b>-g &lt;controllers&gt;:&lt;path&gt;</b></dt> 
<dd>defines control groups to be added. <b>controllers</b> is a list of controllers. Character &quot;*&quot; can be used as a shortcut for &quot;all mounted controllers&quot;. <b>path</b> is the relative path to control groups in the given controllers list. This option can be specified multiple times.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>display this help and exit  </dd> 
<dt><b>-p, --pid=pid</b></dt> 
<dd>moves the provided <b>pid</b> into the <b>&lt;slice-name&gt;.slice/&lt;scope-name&gt;.scope</b>. Must be used in conjunction with <b>-c</b>.  </dd> 
<dt><b>-s, --tperm=mode</b></dt> 
<dd>sets the permissions of the control group tasks file. The permissions needs to be specified as octal numbers e.g. <b>-s 775</b>. The value is not used as given because the current owner's permissions are used as an umask (so 777 will set group and others permissions to the owners permissions).  </dd> 
<dt><b>-S, --setdefault</b></dt> 
<dd>sets the scope specified via the <b>-c</b> option as the default libcgroup scope. This default scope is used by libcgroup tools to build up the cgroup path. See the <b>-b</b> option.  </dd> 
<dt><b>-t &lt;tuid&gt;:&lt;tgid&gt;</b></dt> 
<dd>defines the name of the user and the group, which owns tasks file of the defined control group. I.e. this user and members of this group have write access to the file. The default value is the same as has the parent cgroup.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>CGROUP_LOGLEVEL</b></dt> 
<dd>controls verbosity of the tool. Allowed values are <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b> or <b>ERROR</b>.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>cgcreate -g *:student devices:teacher</b></dt> 
<dd>create control group student in all mounted hierarchies and create control group teacher in hierarchy containing controller devices.     </dd>
</dl> <h2>SEE ALSO</h2>
<p>cgrules.conf (5) cgexec (1) cgclassify (1)</p>
