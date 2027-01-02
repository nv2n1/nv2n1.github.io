---
title: "oci.conf(5)"
name: "oci-conf"
section: "5"
letter: "o"
url: "/docs/linux/man/5-oci-conf/"
description: "oci.conf – Slurm configuration file for containers."
---

<p>oci.conf – Slurm configuration file for containers.</p>
 <h2>DESCRIPTION</h2>
<p>Slurm supports calling OCI compliant runtimes. <b>oci.conf</b> is an ASCII file which defines parameters used by OCI runtime interface. The file will always be located in the same directory as the <b>slurm.conf</b>.</p>

<p>Parameter names are case insensitive. Any text following a &quot;#&quot; in the configuration file is treated as a comment through the end of that line. Changes to the configuration file take effect upon restart of Slurm daemons.</p>
 <h2>PARAMETERS</h2>
<p>The following oci.conf parameters are defined to control the behavior of the <b>--container</b> argument of <b>salloc</b>, <b>srun</b>, and <b>sbatch</b></p>

<dl> 
<dt><b>ContainerPath</b></dt> 
<dd>Specifies an override path pattern for placing the per-step spool directory. If this option is set, the resulting per-task OCI container bundle path will be created as a subdirectory of this path. Refer to the <b>OCI Pattern</b> section for details on pattern substitution. <p>By default, an uniquely generated subdirectory for each step is created under <b>SlurmdSpoolDir</b>.</p> </dd>
</dl>
<dl> 
<dt><b>CreateEnvFile=(null|newline|disabled)</b></dt> 
<dd>Create environment file for container. File will have one environment variable per line if value is &quot;newline&quot;. File will have each environment variable terminated by a NUL (aka '\0') if value is &quot;null&quot;. If value is &quot;disabled&quot;, then the environment file will not be created. <p>Value of &quot;true&quot; is treated as &quot;null&quot; for backwards compatibility. Value of &quot;false&quot; is treated as &quot;disabled&quot; for backwards compatibility.</p> <p>Note: When CreateEnvFile=newline, any environment variables with a newline will be dropped before writing to the environment file.</p> <p>Default is &quot;disabled&quot;.</p> </dd>
</dl>
<dl> 
<dt><b>DebugFlags</b></dt> 
<dd>Override debug flags during container operations. See <b>debugflags</b> in <b>slurm.conf</b>. <p>Default: (disabled)</p> </dd>
</dl>
<dl> 
<dt><b>DisableCleanup</b></dt> 
<dd>Disable removal of the generated files handed to OCI runtime. <p>Default: false</p> </dd>
</dl>
<dl> 
<dt><b>DisableHooks</b></dt> 
<dd>Comma separated list of hook types to disable. <p>Default: allow all hooks.</p> </dd>
</dl>
<dl> 
<dt><b>EnvExclude</b></dt> 
<dd>Extended regular expression to filter environment before. This allows for excluding variables to avoid unwanted environment variables inside of containers. <p>Example: <b>EnvExclude</b>=&quot;^(SLURM_CONF|SLURM_CONF_SERVER)=&quot;</p> <p>Default does not exclude any environment variables.</p> </dd>
</dl>
<dl> 
<dt><b>MountSpoolDir</b></dt> 
<dd>Override pattern for path inside of container to mount <b>ContainerPath</b>. See the section <b>OCI Pattern</b> for details on pattern replacement. <p>Default: see <b>ContainerPath</b></p> </dd>
</dl>
<dl> 
<dt><b>RunTimeEnvExclude</b></dt> 
<dd>Extended regular expression to filter environment before calling any <b>RunTime*</b> commands. This allows for excluding variables to avoid unwanted inheritance inside of the OCI runtimes. <p>Example: <b>RunTimeEnvExclude</b>=&quot;^(SLURM_CONF|SLURM_CONF_SERVER)=&quot;</p> <p>Default is not exclude any environment variables.</p> </dd>
</dl>
<dl> 
<dt><b>FileDebug</b></dt> 
<dd>Override default file logging level during container operations. See <b>SlurmdDebug</b> in <b>slurm.conf</b>. <p>Default: (disabled)</p> </dd>
</dl>
<dl> 
<dt><b>IgnoreFileConfigJson=(true|false)</b></dt> 
<dd>Ignore the existence of config.json in OCI bundle path and disable loading config.json if it is present. <p>Default is false.</p> </dd>
</dl>
<dl> 
<dt><b>RunTimeCreate</b></dt> 
<dd>Pattern for OCI runtime create operation. See the section <b>OCI Pattern</b> for details on pattern replacement. <p>Default: (disabled)</p> </dd>
</dl>
<dl> 
<dt><b>RunTimeDelete</b></dt> 
<dd>Pattern for OCI runtime delete operation. See the section <b>OCI Pattern</b> for details on pattern replacement. <p>Default: (disabled)</p> </dd>
</dl>
<dl> 
<dt><b>RunTimeKill</b></dt> 
<dd>Pattern for OCI runtime kill operation. See the section <b>OCI Pattern</b> for details on pattern replacement. <p>Default: (disabled)</p> </dd>
</dl>
<dl> 
<dt><b>RunTimeQuery</b></dt> 
<dd>Pattern for OCI runtime query operation (also known as state). See the section <b>OCI Pattern</b> for details on pattern replacement. <p>Default: (disabled)</p> </dd>
</dl>
<dl> 
<dt><b>RunTimeRun</b></dt> 
<dd>Pattern for OCI runtime run operation. This is not provided in the OCI runtime specification (&lt;=v1.0) but is provided by multiple OCI runtimes to simplify execution of containers. If provided, it will be used in the place of create and start operations. It avoids the need to poll state of the container resulting in less monitoring overhead. See the section <b>OCI Pattern</b> for details on pattern replacement. <p>Default: (disabled)</p> </dd>
</dl>
<dl> 
<dt><b>RunTimeStart</b></dt> 
<dd>Pattern for OCI runtime start operation. See the section <b>OCI Pattern</b> for details on pattern replacement. <p>Default: (disabled)</p> </dd>
</dl>
<dl> 
<dt><b>SrunPath</b></dt> 
<dd>Absolute path to srun executable. <p>Default: (search PATH)</p> </dd>
</dl>
<dl> 
<dt><b>SrunArgs</b></dt> 
<dd>Additional arguments to pass to srun. Add one <b>SrunArgs</b> entry per argument. <p>Default: (disabled)</p> </dd>
</dl>
<dl> 
<dt><b>StdIODebug</b></dt> 
<dd>Override default STDIO logging level during container operations. See <b>SlurmdDebug</b> in <b>slurm.conf</b>. <p>Default: (disabled)</p> </dd>
</dl>
<dl> 
<dt><b>SyslogDebug</b></dt> 
<dd>Override default syslog logging level during container operations. See <b>SlurmdSyslogDebug</b> in <b>slurm.conf</b>. <p>Default: (disabled)</p> </dd>
</dl> <h2>NOTES</h2>
<p>OCI container support is disabled if oci.conf does not exist. If disabled, any user passing <b>--container</b> will be doing so in a purely advisor manner.</p>
 <h2>OCI Pattern</h2>
<p>All of the OCI patterns will replace the following characters:</p>
<p><b>Replacements</b>:</p>

<dl> 
<dt><b>%%</b></dt> 
<dd>Replace as &quot;%&quot;.</dd>
</dl>
<dl> 
<dt><b>%@</b></dt> 
<dd>Replace as the command and arguments. Each argument will be enclosed with single quotes and escaped.</dd>
</dl>
<dl> 
<dt><b>%b</b></dt> 
<dd>Replace as OCI Bundle Path.</dd>
</dl>
<dl> 
<dt><b>%e</b></dt> 
<dd>Replace as path to file containing environment if <b>CreateEnvFile=true</b>.</dd>
</dl>
<dl> 
<dt><b>%j</b></dt> 
<dd>Replace as numeric job id.</dd>
</dl>
<dl> 
<dt><b>%m</b></dt> 
<dd>Replace with the per-step spool directory path of the container as patterned by <b>ContainerPath</b>. If <b>ContainerPath</b> is not set, this is replaced with a uniquely generated subdirectory under <b>SlurmdSpoolDir</b> as defined in <b>slurm.conf</b>(5), or defaults to &quot;/var/spool/slurmd&quot;.</dd>
</dl>
<dl> 
<dt><b>%n</b></dt> 
<dd>Replace as nodename.</dd>
</dl>
<dl> 
<dt><b>%p</b></dt> 
<dd>Replace as PID of first processes forked off. Only for use in <b>RunTimeKill</b> or <b>RunTimeDelete</b>.</dd>
</dl>
<dl> 
<dt><b>%r</b></dt> 
<dd>Replace as original path to rootfs.</dd>
</dl>
<dl> 
<dt><b>%s</b></dt> 
<dd>Replace as numeric step id.</dd>
</dl>
<dl> 
<dt><b>%t</b></dt> 
<dd>Replace as numeric step task id.</dd>
</dl>
<dl> 
<dt><b>%u</b></dt> 
<dd>Replace as user name.</dd>
</dl>
<dl> 
<dt><b>%U</b></dt> 
<dd>Replace as numeric user id.</dd>
</dl>
<dl> 
<dt><b>%Z</b></dt> 
<dd>Replace as the job's working directory (the value of <b>--chdir</b>).</dd>
</dl> <h2>COPYING</h2>
<p>Copyright (C) 2021 SchedMD LLC.</p>

<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5)</p>
