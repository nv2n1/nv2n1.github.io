---

title: "lscgroup(1)"
name: "lscgroup"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lscgroup/"
description: "lscgroup – list all cgroups"
---

<p>lscgroup – list all cgroups</p>
 <h2>SYNOPSIS</h2>
<pre><code>lscgroup [[-g] &lt;controllers&gt;:&lt;path&gt;] [...]
lscgroup [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>List all/chosen cgroups.</p>

<dl> 
<dt><b>&lt;controllers&gt;:&lt;path&gt;</b></dt> 
<dd>defines the control groups whose subgroups will be shown. If this parameter is not used, the command will list all existing cgroups.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>CGROUP_LOGLEVEL</b></dt> 
<dd>controls verbosity of the tool. Allowed values are <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b> or <b>ERROR</b>.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>lscgroup -g cpu:/</b></dt> 
<dd>list all cgroups which are in hierarchy containing cpu controller  </dd> 
<dt><b>lscgroup -g cpu:/student</b></dt> 
<dd>list all cgroups which are in hierarchy containing cpu controller in subgroup student  </dd> 
<dt><b>lscgroup</b></dt> 
<dd>list all cgroups which in all hierarchies  </dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>lscgroup is currently supported on cgroups v1 only.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>lssubsys (1), cgcreate (1), cgdelete (1), cgconfig.conf (5)</p>
