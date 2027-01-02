---
title: "namespace.yaml(5)"
name: "namespace-yaml"
section: "5"
letter: "n"
url: "/docs/linux/man/5-namespace-yaml/"
description: "namespace.yaml – Slurm configuration file for the namespace/linux plugin"
---

<p>namespace.yaml – Slurm configuration file for the namespace/linux plugin</p>
 <h2>DESCRIPTION</h2>
<p><b>namespace.yaml</b> is a YAML-formatted configuration file that defines parameters used by Slurm's namespace/linux plugin. Based on these parameters, the plugin will create the appropriate job-specific namespace(s). The namespace/linux plugin can creates a filesystem namespace and will construct a private (or optionally shared) filesystem namespace and mount a list of directories (defaults to /tmp and /dev/shm) inside it, giving the job a private view of these directories. These paths are mounted inside the location specified by 'base_path' in the <b>namespace.yaml</b> file. It also can create new User and PID namespaces for the job.</p>
<p>When the job completes, the namespace is unmounted and all files therein are automatically removed.</p>
<p>To make use of these plugins, 'PrologFlags=Contain' must also be present in your <b>slurm.conf</b> file, as shown:</p>

<pre>NamespaceType=namespace/linux
PrologFlags=Contain</pre>
<p>The file will always be located in the same directory as the <b>slurm.conf</b>.</p>
<p>The file must be located in the same directory as <b>slurm.conf</b>. Any text following a &quot;#&quot; in this file is treated as a comment through the end of that line. Changes to the configuration file take effect upon restart of Slurm daemons.</p>
 <h2>PARAMETERS</h2>
<p>namespace.yaml contains the following attributes:</p>
<dl> 
<dt><b>defaults</b></dt> 
<dd>Default namespace configuration. If specified this contains the fields described in options.</dd>
</dl>
<dl> 
<dt><b>disable_bpf_token</b></dt> 
<dd>If specified this disables the use of bpf tokens in the namespace plugin. Use of this option when ConstrainDevices is set in the cgroup.conf file will result in devices only being constrained at the job level, individual steps won't actually be constrained if requesting fewer devices than the job does. This will also permit ConstrainDevices to work on kernels where bpf tokens are not available.</dd>
</dl>
<dl> 
<dt><b>node_confs</b></dt> 
<dd>List of node namespace configurations. The list element attributes are described below.</dd>
</dl> <h3>node_confs list element definitions</h3>
<p>Each node_confs element contains the following attributes:</p>
<dl> 
<dt><b>nodes</b></dt> 
<dd>List of node names the options will be applied to.</dd>
</dl>
<dl> 
<dt><b>options</b></dt> 
<dd>Namespace configuration options. Specified options will override those set by <b>defaults</b>.</dd>
</dl> <h3>options definitions</h3>
<p><b>options</b> contains the following attributes:</p>
<dl> 
<dt><b>auto_base_path</b></dt> 
<dd>This determines if plugin should create the BasePath directory or not. Set it to 'true' if directory is not pre-created before slurm startup. If set to true, the directory is created with permission 0755. Directory is not deleted during slurm shutdown. If set to 'false' or not specified, plugin would expect directory to exist. This option can be used on a global or per-line basis. When <b>dir_confs</b> is set, any per-directory <b>base_path</b> entries in <b>dir_confs</b> are also created. This parameter is optional.</dd>
</dl>
<dl> 
<dt><b>base_path</b></dt> 
<dd>Specify the <i>PATH</i> that the namespace plugin should use as a base to mount the private directories. This path must be readable and writable by the plugin. The plugin constructs a directory for each job inside this path, which is then used for mounting. The <b>base_path</b> gets mounted as 'private' during slurmd start and remains mounted until shutdown. The first &quot;%h&quot; within the name is replaced with the hostname on which the <b>slurmd</b> is running. The first &quot;%n&quot; within the name is replaced with the Slurm node name on which the <b>slurmd</b> is running. Set <i>PATH</i> to 'none' to disable the namespace/linux plugin on node subsets when there is a global setting in <b>defaults</b>. <p><b>NOTE</b>: The <b>base_path</b> must be unique to each node. If base_path is on a shared filesystem, you can use &quot;%h&quot; or &quot;%n&quot; to create node-unique directories.</p> <p><b>NOTE</b>: The <b>base_path</b> parameter cannot be set to any of the paths specified by <b>dirs</b>. Using these directories will cause conflicts when trying to mount and unmount the private directories for the job.</p> </dd>
</dl>
<dl> 
<dt><b>clone_ns_script</b></dt> 
<dd>Specify fully qualified pathname of an optional initialization script. This script is run after the namespace construction of a job. This script will be provided the SLURM_NS environment variable containing the path to the namespace that can be used by the nsenter command. This variable will allow the script to join the newly created namespace and do further setup work. This parameter is optional.</dd>
</dl>
<dl> 
<dt><b>clone_ns_script_wait</b></dt> 
<dd>The number of seconds to wait for the <b>clone_ns_script</b> to complete before considering the script failed. The default value is 10 seconds.</dd>
</dl>
<dl> 
<dt><b>clone_ns_epilog</b></dt> 
<dd>Specify fully qualified pathname of an optional epilog script. This script runs just before the namespace is torn down. This script will be provided the SLURM_NS environment variable containing the path to the namespace that can be used by the nsenter command. This variable will allow the script to join the soon to be removed namespace and do any cleanup work. This parameter is optional.</dd>
</dl>
<dl> 
<dt><b>clone_ns_epilog_wait</b></dt> 
<dd>The number of seconds to wait for the <b>clone_ns_epilog</b> to complete before considering the script failed. The default value is 10 seconds.</dd>
</dl>
<dl> 
<dt><b>clone_ns_flags</b></dt> 
<dd>This contains a list of string flag values. This parameter defines what additional namespaces should be created for the job. Valid values are &quot;CLONE_NEWPID&quot; and &quot;CLONE_NEWUSER&quot; to create new PID and USER namespaces respectively. &quot;CLONE_NEWNS&quot; will also be accepted, but is always on. <b>NOTE</b>: When CLONE_NEWUSER is specified, bpf token support is also required if using ConstrainDevices in <b>cgroup.conf</b>.</dd>
</dl>
<dl> 
<dt><b>dirs</b></dt> 
<dd>A comma-separated list of directories to create private mount points for. This parameter is optional and if not specified it defaults to &quot;/tmp,/dev/shm&quot;. Mutually exclusive with <b>dir_confs</b>. If both are set, <b>dir_confs</b> will take precedence. <p><b>NOTE</b>: /dev/shm has special handling, and instead of a bind mount is always a fresh tmpfs filesystem.</p> <p><b>NOTE</b>: When CLONE_NEWPID is specified, a unique /proc filesystem for the container will be mounted automatically.</p> </dd>
</dl>
<dl> 
<dt><b>dir_confs</b></dt> 
<dd>A structured list of per-directory mount configurations. Each entry specifies a path, optional per-directory backing storage, and optional mount options. When set, supersedes <b>dirs</b>. The list element attributes are described in <b>dir_confs list element definitions</b> below. This parameter is optional.</dd>
</dl>
<dl> 
<dt><b>init_script</b></dt> 
<dd>Specify fully qualified pathname of an optional initialization script. This script is run before the namespace construction of a job. It can be used to make the job join additional namespaces prior to the construction of /tmp namespace or it can be used for any site-specific setup. This parameter is optional.</dd>
</dl>
<dl> 
<dt><b>shared</b></dt> 
<dd>Specifying Shared=true will propagate new mounts between the job specific filesystem namespace and the root filesystem namespace, enable using autofs on the node. This parameter is optional.</dd>
</dl>
<dl> 
<dt><b>user_ns_script</b></dt> 
<dd>Specifies the location of a script that will perform the user namespace setup. This script runs first when setting up the namespace. The environment variable &quot;SLURM_NS_PID&quot; is provided to allow constructing the path to the various map files that this script could write to. If not specified, every user and group will be mapped.</dd>
</dl> <h3>dir_confs list element definitions</h3>
<p>Each <b>dir_confs</b> element contains the following attributes:</p>
<dl> 
<dt><b>path</b></dt> 
<dd>The target directory to mount privately, e.g. &quot;/tmp&quot;. The following substitutions are supported: <b>%j</b> (job ID), <b>%S</b> (SLUID), and <b>%u</b> (username). This parameter is required.</dd>
</dl>
<dl> 
<dt><b>base_path</b></dt> 
<dd>Optional per-directory backing storage root. Overrides the global <b>base_path</b> for this mount. A job-specific subdirectory will be created here to back the private mount. Ignored when <b>tmpfs</b> is set. This parameter is optional.</dd>
</dl>
<dl> 
<dt><b>options</b></dt> 
<dd>Comma-separated list of <b>mount</b> options. Support is included to pass the following options to the <b>mount</b> command:</dd>
</dl> <dl> 
<dt><b>noatime</b></dt> 
<dd>Do not update inode access times on this filesystem.</dd> 
<dt><b>nodev</b></dt> 
<dd>Do not interpret character or block special devices on the filesystem.</dd> 
<dt><b>nodiratime</b></dt> 
<dd>Do not update directory inode access times on this filesystem.</dd> 
<dt><b>noexec</b></dt> 
<dd>Do not permit direct execution of any binaries on the mounted filesystem.</dd> 
<dt><b>nosuid</b></dt> 
<dd>Do not honor set-user-ID and set-group-ID bits or file capabilities when executing programs from this filesystem.</dd> 
<dt><b>relatime</b></dt> 
<dd>Update inode access times relative to modify or change time.</dd> 
<dt><b>ro</b></dt> 
<dd>Mount the filesystem read-only.</dd>
<dd>For tmpfs mounts, additional data options such as <b>size=4g</b> and <b>mode=1777</b> may also be specified and are passed directly to the kernel. Options not recognized as flags are treated as tmpfs mount data and silently ignored on bind mounts. This parameter is optional. <p><b>NOTE</b>: tmpfs mounts always have <b>nosuid</b> and <b>nodev</b> applied regardless of this setting.</p> </dd></dl>
<dl> 
<dt><b>tmpfs</b></dt> 
<dd>If set to true, mounts a fresh tmpfs at this path instead of creating a bind mount backed by the <b>base_path</b>. This parameter is optional.</dd>
</dl> <h2>NOTES</h2>
<p>If any parameters in namespace.yaml are changed while slurm is running, then slurmd on the respective nodes will need to be restarted for changes to take effect (scontrol reconfigure is not sufficient). Additionally this can be disruptive to jobs already running on the node. So care must be taken to make sure no jobs are running if any changes to namespace.yaml are deployed.</p>
<p>Restarting slurmd is safe and non-disruptive to running jobs, as long as namespace.yaml is not changed between restarts in which case above point applies.</p>
 <h2>EXAMPLE</h2>
<pre>---
defaults:
  auto_base_path: true
  base_path: &quot;/var/nvme/storage_0&quot;
  clone_ns_flags:
    - &quot;CLONE_NEWPID&quot;
    - &quot;CLONE_NEWUSER&quot;
    - &quot;CLONE_NEWNS&quot;
  clone_ns_epilog: &quot;/path/to/epilog_script&quot;
  clone_ns_epilog_wait: 10
  clone_ns_script: &quot;/path/to/ns_script&quot;
  init_script: &quot;/path/to/init_script&quot;
  shared: true
node_confs:
  - nodes:
    - &quot;n1&quot;
    - &quot;n[2-4,6]&quot;
    options:
      auto_base_path: true
      base_path: &quot;/var/nvme/storage_1&quot;
      clone_ns_script_wait: 20
      dir_confs:
        - path: &quot;/tmp&quot;
          options: &quot;noexec,nosuid,size=8g&quot;
          tmpfs: true
        - path: &quot;/scratch&quot;
          base_path: &quot;/var/nvme/storage_1&quot;
          options: &quot;noexec,nosuid&quot;
      shared: false
      user_ns_script: &quot;/path/to/user_script&quot;
  - nodes:
    - &quot;n[7-10]&quot;
    options:
      auto_base_path: true
      base_path: &quot;/var/nvme/storage_2&quot;
      init_script: &quot;/etc/slurm/init.sh&quot;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2025 SchedMD LLC.</p>

<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5)</p>
