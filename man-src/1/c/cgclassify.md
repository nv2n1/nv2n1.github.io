---

title: "cgclassify(1)"
name: "cgclassify"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cgclassify/"
description: "cgclassify – move running task(s) to given cgroups"
---

<p>cgclassify – move running task(s) to given cgroups</p>
 <h2>SYNOPSIS</h2>
<pre><code>cgclassify [-b] [-g &lt;controllers&gt;:&lt;path&gt;] [--sticky | --cancel-sticky] &lt;pidlist&gt;</code></pre><h2>DESCRIPTION</h2>
<p>this command moves processes defined by the list of processes (<b>pidlist</b>) to the given control groups.</p>
<p>The pids in the pidlist are separated by spaces</p>

<dl> 
<dt><b>-b</b></dt> 
<dd>ignores the default systemd delegated hierarchy path and constructs the path of the control groups relative to the cgroup root hierarchy.  </dd> 
<dt><b>-g &lt;controllers&gt;:&lt;path&gt;</b></dt> 
<dd>defines the control groups where the task will be moved. <b>controllers</b> is a list of controllers and <b>path</b> is the relative path to control groups in the given controllers list. <p>This flag can be used multiple times to define multiple pairs of lists of controllers and relative paths. Instead of the list of all mounted controllers, the wildcard <b>*</b> can be used.</p> <p>If this option is not used then <b>cgclassify</b> will automatically move the task to a control group based on <b>/etc/cgrules.conf</b>.</p>  </dd> 
<dt><b>-r</b></dt> 
<dd>Replaces systemd scope's idle process with the <b>first process</b> of the list of process (<b>pidlist</b>).  </dd> 
<dt><b>--sticky</b></dt> 
<dd>If this option is used, the daemon of service cgred (cgrulesengd process) does not change both the specified <b>pidlist</b> and their children tasks. Without this option, the daemon does not change the specified <b>pidlist</b> but it automatically changes their child tasks to the right cgroup based on <b>/etc/cgrules.conf</b>.  </dd> 
<dt><b>--cancel-sticky</b></dt> 
<dd>If this option is used, the daemon of service cgred (cgrulesengd process) can automatically change both the specified <b>pidlist</b> and their child tasks to the right cgroup based on <b>/etc/cgrules.conf</b>.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>CGROUP_LOGLEVEL</b></dt> 
<dd>controls verbosity of the tool. Allowed values are <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b> or <b>ERROR</b>.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/cgrules.conf</b></dt> 
<dd>default libcgroup configuration file</dd> 
<dt><b>/etc/cgrules.d</b></dt> 
<dd>default libcgroup configuration files directory  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>cgclassify -g cpu:student 1234</b></dt> 
<dd>moves process with pid number 1234 to control group student in cpu hierarchy.  </dd> 
<dt><b>cgclassify 1234</b></dt> 
<dd>moves process with pid number 1234 to control groups based on <b>/etc/cgrules.conf</b> configuration file.  </dd> 
<dt><b>cgclassify --sticky -g cpu:/student 1234</b></dt> 
<dd>moves process with pid number 1234 to control group student in cpu hierarchy. The daemon of service cgred does not change cgroups of pid 1234 and its children (based on <b>/etc/cgrules.conf</b>).  </dd>
</dl> <h2>SEE ALSO</h2>
<p>cgrules.conf (5), cgexec (1)</p>
