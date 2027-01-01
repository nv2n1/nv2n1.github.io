---
title: "gfarmbb(1)"
name: "gfarmbb"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfarmbb/"
description: "gfarmbb – start and stop Gfarm/BB (Gfarm for node-local burst buffer)"
---

<p>gfarmbb – start and stop Gfarm/BB (Gfarm for node-local burst buffer)</p> <h2>SYNOPSIS</h2>
<pre><code>gfarmbb [options] mode</code></pre><h2>DESCRIPTION</h2>
<p>Gfarm/BB is an on-demand user-level file system for node-local storages on compute nodes. <b>gfarmbb</b> starts a Gfarm/BB and stops it. The <i>mode</i> should be start, stop or status. When the mode is start, it displays the environment variable that should be eval'ed to use Gfarm commands as follows;</p>
<p>% eval `gfarmbb start`</p>
<p>Basically, specify the same option for start, stop and status.</p> <h2>OPTIONS</h2>
<p><b>-mpi</b> <i>mpirun_cmd</i></p>
<p>sets up Gfarm/BB using MPI instead of gfarm-prun. <i>mpirun_cmd</i> is a command line to execute MPI that is used to configure and execute gfsd on each node. MPI command should execute 1 process per node. This option should be used with the -conf option. When using this option, the -e option and the -h option are ignored.</p>
<p><b>-e</b></p>
<p>excludes Gfmd node from file system nodes. Gfmd is executed on the node where gfarmbb is executed. With this option, gfsd is not executed on that node. This option expects there are N + 1 node allocations, and gfarmbb is executed on the last host in the hostfile. This option is available only for gfarmbb start.</p>
<p><b>-h</b> <i>hostfile</i></p>
<p>specifies a <i>hostfile</i> that contains a list of hostnames of compute nodes.</p>
<p><b>-scr</b> <i>scratch_dir</i></p>
<p>specifies a scratch directory on each compute node for Gfarm/BB. If it does not exist, it is created. This directory will be removed by gfarmbb stop. Default is /tmp/gfarmbb-scratch.</p>
<p><b>-conf</b> <i>conf_dir</i></p>
<p>specifies a scratch directory that can be shared among compute nodes to store temporal configuration files. If it does not exist, it is created. This directory will be removed by gfarmbb stop.</p>
<p><b>-l</b></p>
<p>enables access to Gfarm/BB from login nodes. With this option, the Gfarm/BB configuration file $HOME/.gfarm2rc-$ID is created in the home directory. ID consists of the hostname of the master compute node and the process ID. To access to Gfarm/BB, specify it by GFARM_CONFIG_FILE environment variable.</p>
<p><b>-L</b> <i>log_dir</i></p>
<p>specifies a log directory. If it does not exist, it is created. Log file names of gfmd and gfsd are gfmd-$ID.log and gfsd-$ID.log, respectively. Default directory is scratch_dir/log. This option is available only for gfarmbb start.</p>
<p><b>-m</b> <i>mount_point</i></p>
<p>When this option is specified, a Gfarm/BB is mounted at the specified mount point on each compute node. mount.gfarm2fs is required. This option is available only for gfarmbb start.</p>
<p><b>-p</b> <i>period</i></p>
<p>specifies the period of a shared secret key in seconds for Gfarm/BB. This period should be longer than the job execution duration. Default is 86400 seconds (1 day). This option is available only for gfarmbb start.</p>
<p><b>-c</b></p>
<p>generates C-shell commands. This option is available only for gfarmbb start.</p>
<p><b>-s</b></p>
<p>generates Bourne shell commands. This option is available only for gfarmbb start. This is default.</p>
