---
title: "cgconfigparser(8)"
name: "cgconfigparser"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cgconfigparser/"
description: "cgconfigparser – setup control group file system"
---

<p>cgconfigparser – setup control group file system</p>
 <h2>SYNOPSIS</h2>
<pre><code>cgconfigparser [-h] [-l &lt;filename&gt;] [-L &lt;directory&gt;] [...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Displays help.</dd> 
<dt><b>-l, --load=FILE</b></dt> 
<dd>Parses the control groups configuration file Sets up the control group file system defined by the configuration file and mounts mount points defined by the configuration file. The format of the file is described in <b>cgconfig.conf</b>. This option can be used multiple times and can be mixed with <b>-L</b> option.  </dd> 
<dt><b>-L, --load-directory=DIR</b></dt> 
<dd>Finds all files in given directory and parses them in alphabetical order like they were specified by <b>-l</b> option. This option can be used multiple times and can be mixed with <b>-l</b> option.  </dd> 
<dt><b>-a &lt;agid&gt;:&lt;auid&gt;</b></dt> 
<dd>defines the default owner of the rest of the defined control group’s files. These users are allowed to set subsystem parameters and create subgroups. The default value is the same as has the parent cgroup.  </dd> 
<dt><b>-d, --dperm=mode</b></dt> 
<dd>sets the default permissions of a control groups directory. The permissions needs to be specified as octal numbers e.g. <b>-d 775</b>.  </dd> 
<dt><b>-f, --fperm=mode</b></dt> 
<dd>sets the default permissions of the control group files. The permissions needs to be specified as octal numbers e.g. <b>-f 775</b>. The value is not used as given because the current owner's permissions are used as an umask (so 777 will set group and others permissions to the owners permissions).  </dd> 
<dt><b>-s, --tperm=mode</b></dt> 
<dd>sets the default permissions of the control group tasks files. The permissions needs to be specified as octal numbers e.g. <b>-f 775</b>. The value is not used as given because the current owner's permissions are used as an umask (so 777 will set group and others permissions to the owners permissions).  </dd> 
<dt><b>-t &lt;tuid&gt;:&lt;tgid&gt;</b></dt> 
<dd>defines the default owner of tasks file of the defined control group. I.e. this user and members of this group have write access to the file.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>CGROUP_LOGLEVEL</b></dt> 
<dd>controls verbosity of the tool. Allowed values are <b>DEBUG</b>, <b>INFO</b>, <b>WARNING</b> or <b>ERROR</b>.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/cgconfig.conf</b></dt> 
<dd>default libcgroup configuration file</dd> 
<dt><b>/etc/cgconfig.d/</b></dt> 
<dd>default libcgroup configuration files directory  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>cgconfigparser -l /etc/cgconfig.conf</b></dt> 
<dd>setup control group file system based on <b>/etc/cgconfig.conf</b> configuration file   </dd>
</dl> <h2>SEE ALSO</h2>
<p>cgconfig.conf (5)</p>
