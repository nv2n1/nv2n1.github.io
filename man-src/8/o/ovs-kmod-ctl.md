---
title: "ovs-kmod-ctl(8)"
name: "ovs-kmod-ctl"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovs-kmod-ctl/"
description: "ovs-kmod-ctl – OVS startup helper script for loading kernel modules"
---

<p>ovs-kmod-ctl – OVS startup helper script for loading kernel modules</p> <h2>SYNOPSIS</h2>
<pre><code>ovs-kmod-ctl insert
  
  ovs-kmod-ctl remove
  
  ovs-kmod-ctl help | -h | --help
  
  ovs-kmod-ctl --version
  
  ovs-kmod-ctl version</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ovs-kmod-ctl</b> program is responsible for inserting and removing Open vSwitch kernel modules. It is not meant to be invoked directly by system administrators but to be called internally by system startup scripts. The script is used as part of an SELinux transition domain.</p>
<p>Each of <b>ovs-kmod-ctl</b>'s commands is described separately below.</p> <h2>The ``insert'' command</h2>
<p>The <b>insert</b> command loads the Open vSwitch kernel modules, if needed. If this fails, and the Linux bridge module is loaded but no bridges exist, it tries to unload the bridge module and tries loading the Open vSwitch kernel module again.</p> <h2>The ``remove'' command</h2>
<p>The <b>remove</b> command unloads the Open vSwitch kernel module (including the bridge compatibility module, if loaded) and any associated vport modules.</p> <h2>EXIT STATUS</h2>
<p><b>ovs-kmod-ctl</b> exits with status 0 on success and nonzero on failure. The <b>insert</b> command is considered to succeed if kernel modules are already loaded; the <b>remove</b> command is considered to succeed if none of the kernel modules are loaded.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect <b>ovs-kmod-ctl</b>:</p>
<dl> 
<dt><b>PATH</b></dt> 
<dd><b>ovs-kmod-ctl</b> does not hardcode the location of any of the programs that it runs. <b>ovs-kmod-ctl</b> will add the <i>sbindir</i> and <i>bindir</i> that were specified at <b>configure</b> time to <b>PATH</b>, if they are not already present.</dd> 
<dt><b>OVS_LOGDIR</b></dt> 
<dd></dd> 
<dt><b>OVS_RUNDIR</b></dt> 
<dd></dd> 
<dt><b>OVS_DBDIR</b></dt> 
<dd></dd> 
<dt><b>OVS_SYSCONFDIR</b></dt> 
<dd></dd> 
<dt><b>OVS_PKGDATADIR</b></dt> 
<dd></dd> 
<dt><b>OVS_BINDIR</b></dt> 
<dd></dd> 
<dt><b>OVS_SBINDIR</b></dt> 
<dd>Setting one of these variables in the environment overrides the respective <b>configure</b> option, both for <b>ovs-kmod-ctl</b> itself and for the other Open vSwitch programs that it runs.</dd>
</dl> <h2>FILES</h2>
<p><b>ovs-kmod-ctl</b> uses the following files:</p>
<dl> 
<dt><b>ovs-lib</b></dt> 
<dd>Shell function library used internally by <b>ovs-kmod-ctl</b>. It must be installed in the same directory as <b>ovs-kmod-ctl</b>.</dd>
</dl> <h2>EXAMPLE</h2>
<p><b>ovs-kmod-ctl</b> isn't intended to be manually executed. However, the following examples demonstrate loading the kernel modules.</p>
<dl> 
<dt><b>ovs-kmod-ctl</b> insert</dt> 
<dd>Attempts to insert the Open vSwitch kernel modules.</dd> 
<dt><b>ovs-kmod-ctl</b> remove</dt> 
<dd>Attempts to remove the Open vSwitch kernel modules.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>README.rst</b>, <b><a href="/docs/linux/man/8-ovs-ctl/">ovs-ctl</a></b>(8)</p>
