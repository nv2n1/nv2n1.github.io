---

title: "cgexec(1)"
name: "cgexec"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgexec/"
description: "cgexec – run the task in given control groups"
---

<p>cgexec – run the task in given control groups</p>
 <h2>SYNOPSIS</h2>
<pre><code>cgexec [-h] [-b] [-g &lt;controllers&gt;:&lt;path&gt;] [--sticky] command [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cgexec</b> program executes the task <b>command</b> with arguments <b>arguments</b> in the given control groups.</p>

<dl> 
<dt><b>-b</b></dt> 
<dd>ignores the default systemd delegated hierarchy path and constructs the path of the control groups relative to the cgroup root hierarchy.  </dd> 
<dt><b>-g &lt;controllers&gt;:&lt;path&gt;</b></dt> 
<dd>defines the control groups in which the task will be run. <b>controllers</b> is a list of controllers and <b>path</b> is the relative path to control groups in the given controllers list. <p>This flag can be used multiple times to define multiple pairs of lists of controllers and relative paths. Instead of the list of all mounted controllers, the wildcard <b>b&quot;*b&quot;</b> can be used.</p> <p>If this option is not used, <b>cgexec</b> will automatically place the task in the right cgroup based on <b>/etc/cgrules.conf</b>.</p> <p>If <b>/etc/cgrules.conf</b> configuration file is used, there can be used template names. Then the control group name contains a template in destination tag (see <b>cgrules.conf</b> (5)) and if the cgroup does not exist in execution time, it is created, based on <b>/etc/cgconfig.conf</b> specification. If the specifications are not present the group is created with the default kernel values.</p>  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display this help and exit.  </dd> 
<dt><b>-r</b></dt> 
<dd>Replaces systemd scope's idle process with the task <b>command</b>.  </dd> 
<dt><b>--sticky</b></dt> 
<dd>If running the task <b>command</b> with this option, the daemon of service cgred (cgrulesengd process) does not change both the task of the <b>command</b> and the child tasks. Without this option, the daemon does not change the task of the <b>command</b> but it changes the child tasks to the right cgroup based on <b>/etc/cgrules.conf</b> automatically.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>cgexec -g *:test1 ls</b>
</pre>
<p>runs command <b>ls</b> in control group test1 in all mounted controllers.</p>

<pre><b>cgexec -g cpu,memory:test1 ls -l</b>
</pre><p>runs command <b>ls -l</b> in control group test1 in controllers cpu and memory.</p>
<pre><b>cgexec -g cpu,memory:test1 -g swap:test2 ls -l</b>
</pre><p>runs command <b>ls -l</b> in control group test1 in controllers cpu and memory and control group test2 in controller swap.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>CGROUP_LOGLEVEL</b></dt> 
<dd>controls verbosity of the tool. Allowed values are <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b> or <b>ERROR</b>.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/cgrules.conf</b></dt> 
<dd>default libcgroup configuration file  </dd>
</dl> <h2>SEE ALSO</h2>
<p>cgrules.conf (5)</p>
