---

title: "cgdelete(1)"
name: "cgdelete"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgdelete/"
description: "cgdelete – remove control group(s)"
---

<p>cgdelete – remove control group(s)</p>
 <h2>SYNOPSIS</h2>
<pre><code>cgdelete [-h] [-r] [-b] [[-g] &lt;controllers&gt;:&lt;path&gt;] ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cgdelete</b> program removes all specified control groups.</p>

<dl> 
<dt><b>-b</b></dt> 
<dd>ignores the default systemd delegated hierarchy path and constructs the path of the control groups relative to the cgroup root hierarchy.  </dd> 
<dt><b>[-g] &lt;controllers&gt;:&lt;path&gt;</b></dt> 
<dd>Defines the control group to delete. Multiple control groups may be specified. <b>-g</b> is optional.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display this help and exit.  </dd> 
<dt><b>-r, --recursive</b></dt> 
<dd>Recursively remove all subgroups.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>CGROUP_LOGLEVEL</b></dt> 
<dd>controls verbosity of the tool. Allowed values are <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b> or <b>ERROR</b>.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>cgdelete -g cpu,devices:/test</b></dt> 
<dd>remove control group test from hierarchies containing cpu and device controllers   </dd>
</dl> <h2>SEE ALSO</h2>
<p>cgcreate (1), lscgroup (1)</p>
